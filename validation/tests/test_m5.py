"""Self-checks of the offline M5 chain on REAL D2-LR records (tools/make_validation_fixtures.py).

No PSIM output exists yet, so the engine's own series stand in as a "PSIM" export: the chain
must then pass every check exactly, and the matrix pencil on the engine's M4b ring-down must
recover the M4a eigenvalue.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pytest
from m5 import compare, layer2, mpencil, psim, sheet

FIX = Path(__file__).parent / "fixtures"


def rec(name: str) -> dict:
    return json.loads((FIX / f"d2-lr_{name}.runrecord.json").read_text(encoding="utf-8"))


def write_csv(path: Path, cols: dict[str, np.ndarray]) -> None:
    names = ["Time"] + [n for n in cols if n != "time"]
    rows = np.column_stack([cols["time"]] + [cols[n] for n in names[1:]])
    path.write_text(
        ",".join(names) + "\n" + "\n".join(",".join(f"{x:.17g}" for x in r) for r in rows)
    )


def test_fake_and_failed_records_are_refused() -> None:
    r = rec("m1")
    with pytest.raises(sheet.RefusedRecordError):
        sheet.input_sheet(r | {"engine_kind": "FAKE"})
    with pytest.raises(sheet.RefusedRecordError):
        sheet.input_sheet(r | {"result": r["result"] | {"status_code": "NO_CONVERGENCE"}})


def test_sheet_converts_units_doc13_section3() -> None:
    s = sheet.input_sheet(rec("m1"), with_layer2=True)
    inv1 = s["inverters"][0]
    assert inv1["mp_rad_s_per_w"] == pytest.approx(4.18879e-5, rel=1e-5)  # Doc 13 §3 D2 INV1
    assert inv1["nq_v_per_var"] == pytest.approx(3.38712e-4, rel=1e-5)
    assert inv1["v_star_phase_v"] == pytest.approx(254.03, abs=0.01)
    lr1 = next(ln for ln in s["lines"] if ln["id"] == "LR1")
    assert (lr1["r_ohm"], lr1["l_h"]) == pytest.approx((1.43e-3, 0.30e-3), rel=1e-9)
    assert s["initial_state"]["line_current_a"]["LR1"] == pytest.approx(23.301, abs=1e-3)  # R-1
    assert "inverter = " not in sheet.psim_params(
        s
    ) and "mp_rad_s_per_w_INV1 = " in sheet.psim_params(s)


def test_sheet_from_m4b_uses_its_m1_point() -> None:
    a, b = sheet.input_sheet(rec("m1")), sheet.input_sheet(rec("sm01_m4b"))
    assert a["initial_state"] == b["initial_state"]
    assert b["parameters"]["disturbance"]["magnitude"] == 0.815


def test_layer2_scaling_keeps_pu_and_needs_double_update() -> None:
    src = layer2.POGAKU
    d = layer2.scaled(10e3, 380.0, 50.0)  # the source unit maps onto itself
    assert d["lf_h"] == pytest.approx(src["lf_h"]) and d["kpc"] == pytest.approx(src["kpc"])
    d = layer2.scaled(50e3, 440.0, 50.0)
    f_res = 1 / (2 * math.pi * math.sqrt(d["lf_h"] * d["cf_f"]))
    assert f_res == pytest.approx(1 / (2 * math.pi * math.sqrt(1.35e-3 * 50e-6)))
    pm = layer2.current_loop_margin(d["lf_h"], d["rf_ohm"], d["kpc"], d["kic"], d["td_s"])
    assert 30 < pm < 40  # Holmes 2009 asks 40 deg; recorded as a finding in Doc 13 §7
    single = layer2.current_loop_margin(d["lf_h"], d["rf_ohm"], d["kpc"], d["kic"], 1.5 / 8e3)
    assert single < 0  # 1.5 carrier-period delay: unstable current loop
    # V_dc keeps sine-triangle PWM linear at the limit: bridge peak (L_f drop in phase) < V_dc/2
    z = math.hypot(d["rf_ohm"], 2 * math.pi * 50 * d["lf_h"])
    v_peak = math.sqrt(2) * (440 / math.sqrt(3) + d["i_limit_a_rms"] * z)
    assert v_peak / (d["v_dc"] / 2) < 0.8


def test_policy_is_hash_locked() -> None:
    p = compare.load_policy()
    assert p["policy_version"] == 2 and len(p["sha256"]) == 64
    assert compare.load_policy(1)["policy_version"] == 1  # v1 kept locked as history
    assert {"S", "loss", "loading", "share"} <= set(p["steady"]) and "extreme" in p


def test_steady_chain_passes_on_identical_data(tmp_path: Path) -> None:
    policy = compare.load_policy()
    eng = psim.engine_series(rec("sm01_m4b")["result"]["payload"])
    first = {k: v[eng["time"] < 1.0] for k, v in eng.items()}  # pre-step: the M1 point
    write_csv(tmp_path / "ss.csv", first)
    rows = compare.steady(
        psim.m1_values(rec("m1")["result"]["payload"]),
        psim.add_derived(psim.read_psim(tmp_path / "ss.csv"), rec("m1")["snapshot"]),
        policy,
        layer=1,
    )
    assert {r["verdict"] for r in rows} <= {"PASS", "REPORTED"}, rows
    # f_sys; f, P, Q, S, loading, share per inverter; V, A per bus; I, loss per line; total loss
    assert len(rows) == 1 + 2 * 6 + 5 * 2 + 4 * 2 + 1


def test_aid_effect_d121() -> None:
    policy, snap = compare.load_policy(), rec("m1")["snapshot"]
    eng = psim.engine_series(rec("sm01_m4b")["result"]["payload"])
    a = psim.add_derived({k: v[eng["time"] < 1.0] for k, v in eng.items()}, snap)
    names = list(psim.m1_values(rec("m1")["result"]["payload"]))
    rows = compare.aid_effect(a, a, names, policy, layer=1)
    assert {r["verdict"] for r in rows} <= {"PASS", "REPORTED"}
    b = psim.add_derived(a | {"Q_INV1": a["Q_INV1"] + 200.0}, snap)  # > 20 VAR + 1 % of 6.3 kvar
    bad = {
        r["quantity"] for r in compare.aid_effect(a, b, names, policy, 1) if r["verdict"] == "FAIL"
    }
    assert "Q_INV1" in bad


def test_series_chain_and_resampling(tmp_path: Path) -> None:
    policy = compare.load_policy()
    eng = psim.engine_series(rec("sm01_m4b")["result"]["payload"])
    assert np.all(np.diff(eng["time"]) > 0)  # the duplicated disturbance instant is dropped
    fine = np.arange(0.0, 3.0 + 1e-12, 5e-4)  # a 0.5 ms PSIM export (Doc 13 §5)
    write_csv(
        tmp_path / "dr.csv",
        {"time": fine}
        | {k: np.interp(fine, eng["time"], v) for k, v in eng.items() if k != "time"},
    )
    rows = compare.series(eng, psim.read_psim(tmp_path / "dr.csv"), 1.0, policy, layer=1)
    assert all(r["nrmse"] < 1e-6 and r["nrmse_pass"] for r in rows)
    f = next(r for r in rows if r["quantity"] == "f_INV1")
    assert f["settling_pass"] and f["settling_engine_s"] == f["settling_psim_s"]
    assert f["extreme_pass"] and f["extreme_engine"] < 49.89  # the nadir after the load step


def test_psim_mode_against_m4a_eigenvalue() -> None:
    """The `eig` route used for D2-AB growth (D-123), here on the D2-LR ring-down."""
    eng = psim.engine_series(rec("sm01_m4b")["result"]["payload"])
    y = eng["f_INV1"][eng["time"] >= 1.0]
    m = compare.eig(y, 2.5e-3, rec("m4a")["result"]["payload"], compare.load_policy(), 1)
    assert m["verdict"] == "PASS" and m["m4a"]["freq_hz"] == pytest.approx(6.1467, abs=1e-4)


def test_matrix_pencil_on_a_known_mode() -> None:
    dt, t = 2.5e-3, np.arange(0, 2, 2.5e-3)
    y = 0.3 * np.exp(-8.6 * t) * np.cos(2 * np.pi * 6.15 * t + 0.4) + 0.01 * np.exp(-40 * t)
    d = mpencil.dominant(y, dt, {"r2_min": 0.99, "snr_min": 10})
    assert d["trusted"]
    assert d["mode"]["sigma_per_s"] == pytest.approx(-8.6, rel=1e-6)
    assert d["mode"]["freq_hz"] == pytest.approx(6.15, rel=1e-6)


def test_engine_ring_down_matches_m4a_mode() -> None:
    """SM-01 on D2-LR: the M4b frequency after the +3 % step against the M4a eigenvalue
    (-8.636 +/- j38.62 s^-1, zeta 0.218, 6.147 Hz), under the layer-1 mode tolerances."""
    policy = compare.load_policy()
    eng = psim.engine_series(rec("sm01_m4b")["result"]["payload"])
    after = eng["time"] >= 1.0
    y = eng["f_INV1"][after]
    d = mpencil.dominant(y - y[-1], 2.5e-3, policy["mode"]["trust"])
    (lam,) = [e for e in rec("m4a")["result"]["payload"]["eigenvalues"] if e["imag_per_s"] > 0][:1]
    tol = policy["mode"]
    assert d["trusted"], d
    assert compare.within(d["mode"]["sigma_per_s"], lam["real_per_s"], *tol["decay_rate"]["layer1"])
    assert compare.within(
        d["mode"]["freq_hz"], lam["imag_per_s"] / (2 * math.pi), *tol["damped_frequency"]["layer1"]
    )


def test_bridge_current_at_no_load_is_the_capacitor_current() -> None:
    d = layer2.scaled(50e3, 440.0, 50.0)
    i = layer2.bridge_current_a(0.0, 0.0, 440.0, d, 50.0)
    assert i / (50e3 / (math.sqrt(3) * 440)) == pytest.approx(0.2268, abs=1e-3)  # Cf 0.227 p.u.


def test_layer2_sheet_refuses_a_case_that_starts_in_limit() -> None:
    r = rec("m1")
    s = sheet.input_sheet(r, with_layer2=True)
    assert s["inverters"][0]["layer2_start_current_a"] == pytest.approx(25.6, abs=0.1)
    pay = json.loads(json.dumps(r["result"]["payload"]))
    pay["inverter_results"][0]["p_kw"] = 120.0  # FIXTURE ONLY: 1.6 p.u. of 75 kVA
    with pytest.raises(sheet.RefusedRecordError):
        sheet.input_sheet(r | {"result": r["result"] | {"payload": pay}}, with_layer2=True)


def test_params_file_carries_initial_state_and_disturbance() -> None:
    """Everything the PSIM model needs comes from the file, nothing typed by hand (§8 step 5)."""
    txt = sheet.psim_params(sheet.input_sheet(rec("sm01_m4b")))
    vals = dict(ln.split(" = ") for ln in txt.splitlines()[1:])
    assert float(vals["dp_L1"]) == pytest.approx(815.0) and float(vals["dq_L1"]) == 326.0
    assert float(vals["t_dist"]) == 1.0 and float(vals["t_end"]) == 3.0
    assert float(vals["theta0_INV1"]) == pytest.approx(math.radians(0.46339462), rel=1e-6)
    assert float(vals["P0_INV1"]) == pytest.approx(16372.31, abs=0.01)
    assert float(vals["f0"]) == pytest.approx(49.89085, abs=1e-5)
    assert "V0_B1" in vals and "I0_LR1" in vals
    assert float(vals["trip_INV2"]) == 0 and float(vals["dp_star_INV1"]) == 0  # unused: zero
    ss = dict(
        ln.split(" = ") for ln in sheet.psim_params(sheet.input_sheet(rec("m1"))).splitlines()[1:]
    )
    assert float(ss["t_end"]) == 5.0 and float(ss["t_dist"]) > 5.0 and float(ss["dp_L1"]) == 0


def test_tripped_inverter_frequency_is_nan_not_a_crash() -> None:
    pay = json.loads(json.dumps(rec("sm01_m4b")["result"]["payload"]))
    f2 = pay["inverter_frequency_hz"][1]["values"]
    pay["inverter_frequency_hz"][1]["values"] = f2[:500] + [None] * (len(f2) - 500)  # as TS-02
    eng = psim.engine_series(pay)
    assert np.isnan(eng["f_INV2"][-1])
    full = psim.engine_series(rec("sm01_m4b")["result"]["payload"])
    rows = compare.series(eng, full, 1.0, compare.load_policy(), layer=1)
    assert next(r for r in rows if r["quantity"] == "f_INV2")["nrmse"] < 1e-12


def test_class_rule_reproduces_the_engine_class() -> None:
    r = rec("sm01_m4b")
    eng = psim.engine_series(r["result"]["payload"])
    policy = compare.load_policy()
    cons = r["snapshot"]["design_constraints"]
    cls = compare.transient_class(eng, 1.0, policy["settling"], cons, 440.0)
    assert cls == r["result"]["payload"]["transient_class"] == "RECOVERED_STABLE"
    low = cons | {"frequency_min_hz": 49.9}  # SM-01 dips below 49.9 Hz: limit violated
    assert compare.transient_class(eng, 1.0, policy["settling"], low, 440.0) == "CRITERIA_VIOLATED"
    grow = eng | {"f_sys": eng["f_sys"] + 0.2 * (eng["time"] > 2.6)}  # moves in the final window
    assert compare.transient_class(grow, 1.0, policy["settling"], cons, 440.0) == "UNSTABLE"


def test_mode_on_identical_data_passes() -> None:
    eng = psim.engine_series(rec("sm01_m4b")["result"]["payload"])
    w = eng["time"] >= 1.0
    m = compare.mode(eng["f_INV1"][w], eng["f_INV1"][w], 2.5e-3, compare.load_policy(), 1)
    assert m["verdict"] == "PASS"


def test_limiter_prediction_on_d2_lr_sm01() -> None:
    rows = layer2.limiter_prediction(rec("sm01_m4b"))
    assert [r["engages"] for r in rows] == [False, False]
    assert rows[0]["limit_a"] == pytest.approx(147.6, abs=0.1)


def test_shortened_run_d128(tmp_path: Path) -> None:
    """Layer-2 subset (D-128): t_end shortens the PSIM run, the disturbance instant stays, and the
    comparison stops where PSIM stops."""
    vals = dict(
        ln.split(" = ")
        for ln in sheet.psim_params(sheet.input_sheet(rec("sm01_m4b"), t_end_s=2.0)).splitlines()[
            1:
        ]
    )
    assert float(vals["t_dist"]) == 1.0 and float(vals["t_end"]) == 2.0
    ss = sheet.input_sheet(rec("m1"), t_end_s=1.5)
    ss_vals = dict(ln.split(" = ") for ln in sheet.psim_params(ss).splitlines()[1:])
    assert float(ss_vals["t_end"]) == 1.5 and float(ss_vals["t_dist"]) > 1.5
    with pytest.raises(sheet.RefusedRecordError):
        sheet.input_sheet(rec("sm01_m4b"), t_end_s=0.9)
    eng = psim.engine_series(rec("sm01_m4b")["result"]["payload"])
    fine = np.arange(0.0, 2.0 + 1e-12, 5e-4)
    write_csv(
        tmp_path / "short.csv",
        {"time": fine}
        | {k: np.interp(fine, eng["time"], v) for k, v in eng.items() if k != "time"},
    )
    data = psim.read_psim(tmp_path / "short.csv")
    cut = psim.until(eng, data["time"][-1])
    assert cut["time"][-1] <= 2.0 + 1e-9
    rows = compare.series(cut, data, 1.0, compare.load_policy(), layer=2)
    assert all(r["nrmse"] < 1e-6 and r["nrmse_pass"] for r in rows)
    # SIMVIEW's text export has no t = 0 row: the engine grid starts at the first PSIM sample
    late = {k: v[1:] for k, v in data.items()}
    with pytest.raises(ValueError, match="does not cover"):
        compare.series(cut, late, 1.0, compare.load_policy(), layer=2)
    cut = psim.until(eng, late["time"][-1], late["time"][0])
    assert cut["time"][0] >= late["time"][0]
    rows = compare.series(cut, late, 1.0, compare.load_policy(), layer=2)
    assert all(r["nrmse"] < 1e-6 and r["nrmse_pass"] for r in rows)
    json.dumps(rows)  # the CLI prints the rows


def test_policy_v3_adds_only_the_nrmse_floor() -> None:
    v2, v3 = compare.load_policy(2), compare.load_policy(3)
    assert v3["policy_version"] == 3 and v3["sha256"] != v2["sha256"]
    added = set(v3) - set(v2)
    assert added == {"nrmse_floor"} and v3["nrmse_floor"]["layers"] == [2]
    assert all(v3[k] == v2[k] for k in v2 if k not in ("policy_version", "source", "sha256"))
    assert compare.policy_for_layer(1)["sha256"] == v2["sha256"]  # layer 1 stays on v2 (D-132)
    assert compare.policy_for_layer(2)["sha256"] == v3["sha256"]


def test_nrmse_floor_clamps_only_small_excursions() -> None:
    p = np.array([0.0, 1.0, 1.0])
    a = p + 0.01
    assert compare.nrmse(a, p, 0.0, floor=0.5) == compare.nrmse(a, p, 0.0)  # move ≥ floor
    assert compare.nrmse(a, p, 0.0, floor=2.0) == pytest.approx(0.01 / 2.0)
    assert compare.nrmse(a, np.zeros(3), 0.0) == math.inf  # no move, no floor
    # F4 at 2.5 µs: 8 mV RMS on a 0.133 V move; layer-1 V tolerance 0.002 × 436.2 V
    assert 0.008 / 0.133 > 0.05 and 0.008 / (0.002 * 436.2) < 0.01


def test_series_floor_is_layer_2_only_and_reports_both() -> None:
    t = np.arange(0.0, 2.0 + 1e-9, 0.01)
    eng = {"time": t, "V_B1": 400.0 + 0.1 * (t >= 1.0)}  # a 0.1 V move
    ps = {"time": t, "V_B1": eng["V_B1"] + 0.01}  # 10 mV offset: raw NRMSE 0.1
    l1 = compare.series(eng, ps, 1.0, compare.policy_for_layer(1), 1)[0]
    assert "nrmse_floored" not in l1 and not l1["nrmse_pass"]  # v2 unchanged
    l2 = compare.series(eng, ps, 1.0, compare.policy_for_layer(2), 2)[0]
    assert l2["nrmse"] == pytest.approx(0.1) and l2["floor_active"]
    assert l2["floor"] == pytest.approx(0.006 * 400.01)
    assert l2["nrmse_floored"] == pytest.approx(0.01 / (0.006 * 400.01)) and l2["nrmse_pass"]
    big = {"time": t, "V_B1": 400.0 + 50.0 * (t >= 1.0)}  # a 50 V move: floor inactive
    r = compare.series(big, {"time": t, "V_B1": big["V_B1"] + 0.01}, 1.0,
                       compare.policy_for_layer(2), 2)[0]  # fmt: skip
    assert not r["floor_active"] and r["nrmse_floored"] == r["nrmse"]


def test_layer2_series_starts_after_the_aids(tmp_path: Path, capsys: pytest.CaptureFixture) -> None:
    from m5.__main__ import main

    r = rec("sm01_m4b")
    eng = psim.engine_series(r["result"]["payload"])
    fine = np.arange(5e-4, 2.0 + 1e-12, 5e-4)  # no t = 0 row, as SIMVIEW
    cols = {k: np.interp(fine, eng["time"], v) for k, v in eng.items() if k != "time"}
    cols["P_INV1"] = np.where(fine < 0.3, 0.0, cols["P_INV1"])  # start-up: load gated out
    write_csv(tmp_path / "l2.csv", {"time": fine} | cols)
    (tmp_path / "rec.json").write_text(json.dumps(r), encoding="utf-8")
    rows = {}
    for layer in ("1", "2"):
        main(["series", str(tmp_path / "rec.json"), str(tmp_path / "l2.csv"), layer])
        rows[layer] = {x["quantity"]: x for x in json.loads(capsys.readouterr().out)["rows"]}
    assert not rows["1"]["P_INV1"]["nrmse_pass"]  # layer 1 still compares from the start
    assert rows["2"]["P_INV1"]["nrmse"] < 1e-6  # layer 2 from 0.55 s (D-134)
