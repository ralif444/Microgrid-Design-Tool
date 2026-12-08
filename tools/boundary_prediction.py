"""Write the frozen boundary-test prediction validation/predictions/boundary_v1.json (D-137, D-138).

Usage: python tools/boundary_prediction.py
       python tools/boundary_prediction.py --point K_M K_X [--layer2]   (PSIM input for one bisection point)
       python tools/boundary_prediction.py --calib   (WP-1: the six calibration cases, out/calibration/)

--point writes the REAL M1, M4a and SM-01 M4b RunRecords of D2-LR at (k_m, k_X) to
validation/records/BT_km<K_M>_kx<K_X>_*.mgrun.json and the m5 input sheet and PSIM parameter
file to validation/out/boundary/BT_km<K_M>_kx<K_X>/; nothing is compared (D-139).

Layer 1 (no L_c) is predicted by the engine's critical k_X on D2-LR. Layer 2 is predicted by the
same engine with each unit's coupling inductor L_c (Doc 13 §7) inserted as a series element
ahead of its reactor: test-only snapshot change, engine unchanged (as D-130 K410). The k_X axis
scales the reactors only, so L_c stays fixed. Both runs repeat with equal result hashes.
"""

from __future__ import annotations

import datetime
import json
import math
import subprocess
import sys
from pathlib import Path

from _common import BACKEND, ROOT, uv
from km_lambda_sweep import CASE, REACTORS, critical_kx, kx_axis, scaled, study

K_M = [1, 2, 4]  # D-137: layer-2 boundary stays in reach (k_m ≤ 0.5 may fall below k_X 0.05)
LC = {  # Doc 13 §7 layer-2 units, DERIVED: reactor id → (inverter bus, L_c H, r_Lc Ω)
    "LR1": ("INV1T", 0.0626e-3, 5.36e-3),  # 75 kVA
    "LR2": ("INV2T", 0.0939e-3, 8.04e-3),  # 50 kVA
}
OUT = ROOT / "validation" / "predictions" / "boundary_v1.json"
CALIBRATION_K_X = 1.0  # WP-1 cases all keep the nominal reactors (3.10.4)


def with_lc(snap: dict) -> dict:
    """L_c as a 1 m series element from the inverter bus to a new bus that feeds the reactor."""
    w = 2 * math.pi * snap["nominal_frequency_hz"]
    buses, lines = list(snap["buses"]), []
    for ln in snap["lines"]:
        if ln["id"] in LC:
            bus, l_h, r = LC[ln["id"]]
            mid = f"{bus}_LC"
            buses.append({"id": mid})
            lines.append({"id": f"LC_{ln['id']}", "kind": "REACTOR", "from_bus_id": bus, "to_bus_id": mid,
                          "r_ohm_per_km": r / 0.001, "x_ohm_per_km": w * l_h / 0.001, "length_km": 0.001,
                          "current_limit_a": ln["current_limit_a"]})  # fmt: skip
            ln = ln | {"from_bus_id": mid}
        lines.append(ln)
    return snap | {"buses": buses, "lines": lines}


def side(c, snap: dict, tol: float) -> dict:
    pts, recs, crit = critical_kx(c, snap, K_M, 0.02, 1.0, 50)
    again = critical_kx(c, snap, K_M, 0.02, 1.0, 50)[1]
    assert [r["result_hash"] for r in recs] == [r["result_hash"] for r in again], (
        "result hashes differ on repeat"
    )
    assert [cr["k_m"] for cr in crit] == K_M, f"one crossing per k_m expected: {crit}"
    for cr in crit:  # engine σ and ζ at the planned bisection start points, for window lengths
        mid = sum(cr["k_x_bracket"]) / 2
        p, r = study(c, snap, kx_axis(0.8 * mid, 1.2 * mid, 3), "k_x", [cr["k_m"]])
        recs += r
        cr["start_points"] = [
            {k: q[k] for k in ("k_x", "zeta_min", "re_lambda_dom_per_s")} for q in p
        ]
        slope = (p[0]["re_lambda_dom_per_s"] - p[2]["re_lambda_dom_per_s"]) / (
            p[2]["k_x"] - p[0]["k_x"]
        )
        cr["dsigma_dkx_per_s"] = slope  # σ falls as k_X grows
        cr["pass_half_width_k_x"] = tol / slope  # §6 decay-rate tolerance mapped onto k_X
        cr["pass_half_width_pct"] = 100 * tol / slope / mid
    return {
        "critical_k_x": crit,
        "records": [{"record_id": r["record_id"], "result_hash": r["result_hash"]} for r in recs],
    }


def inner() -> int:
    from fastapi.testclient import TestClient
    from measure_time import snapshot

    from mgapp.config import EngineChoice, Settings
    from mgapp.main import create_app

    c = TestClient(create_app(Settings(engine=EngineChoice.REAL), serve_static=False))
    base = snapshot(CASE)
    lc = with_lc(base)
    assert len(lc["lines"]) == len(base["lines"]) + 2 and len(lc["buses"]) == len(base["buses"]) + 2
    l1, l2 = side(c, base, 0.5), side(c, lc, 1.5)  # Doc 13 §6 decay-rate tolerance per layer
    for cr in (
        l1["critical_k_x"] + l2["critical_k_x"]
    ):  # held-out: no start point near the calibration set
        assert all(sp["k_x"] <= 0.9 * CALIBRATION_K_X for sp in cr["start_points"]), cr
    doc = {
        "written": datetime.date.today().isoformat(),
        "status": "frozen before any boundary-test PSIM run (D-138)",
        "engine": c.get("/api/meta").json()["engine"],
        "design": CASE, "lambda": 1.0, "k_m": K_M,
        "axis": "k_X scales x_ohm_per_km of LR1 and LR2 (R kept); k_m scales frequency_droop_hz_per_kw of both inverters",
        "disturbance": "SM-01: load step +3 % at B2 at 1 s (Doc 13 §5), run 3 s",
        "stability_criterion": {
            "signal": "f_INV1, matrix pencil (python -m m5 eig / mode); layer 2 on the declared one-cycle mean (D-135 K444)",
            "window": "stable: from the step to the end; unstable: growth window of the D2-AB rule (Doc 13 §5, D-123), ending at the first LIM, network loss or 10 % deviation",
            "trust": "R^2 >= 0.99 and SNR >= 10 (Doc 13 §6); untrusted: no verdict, rerun once at 5 s, then report as undetermined",
            "verdict": "per point by the sign of the fitted sigma: STABLE if sigma < -0.1 1/s, UNSTABLE if sigma > +0.1 1/s, MARGINAL otherwise (author convention: a fit-resolution deadband, about 20 % amplitude change over 2 s; MARGINAL counts as the boundary). The Doc 13 §6 decay-rate tolerance is not used per point: near the boundary the engine sigma at the start points is only 0.8-4 1/s",
            "limiter": "STABLE needs LIM_INV1 = LIM_INV2 = 0 over the run (validation/predictions/limiter_v1.json)",
        },
        "bisection": "start bracket [0.8, 1.2] x the predicted critical k_X; if both ends give the same verdict, widen that side by a factor 1.5, at most 3 times and never above k_x_cap (held out from calibration); reaching the cap reports 'critical k_X above the cap'; halve until (hi - lo)/mid <= 5 % (layer 1) or 10 % (layer 2); PSIM critical k_X = bracket mid",
        "layer_2_scope": "k_m 1 required (D-135 dissent); k_m 2 and 4 optional, run time about 35 min per simulated second",
        "time_step": {"layer_1": "2.5 us; final bracket ends rerun once at 1.25 us (D-135 K445)", "layer_2": "1.25 us (Doc 13 §10)"},
        "first_run": "layer 1 at the lowest start point (k_m 1, 0.8 x critical): numerical feasibility; collapse stops the test",
        "report": "shift of the PSIM critical k_X against the prediction in %, per k_m and layer; indicator values at the point",
        "pass": "PASS if |PSIM critical k_X - predicted bracket mid| <= pass_half_width_k_x: the §6 decay-rate tolerance (layer 1 0.5, layer 2 1.5 1/s) divided by the engine slope dsigma/dk_X at the boundary",
        "prediction": {
            "layer_1": {"rule": "PSIM critical k_X matches the engine's (no L_c in layer 1)", **l1},
            "layer_2": {"rule": "PSIM critical k_X matches the engine-with-L_c value, below the layer-1 one (engine conservative)",
                        "l_c": {k: {"bus": v[0], "l_h": v[1], "r_ohm": v[2]} for k, v in LC.items()}, **l2},
        },
        "k_x_cap": 0.9 * CALIBRATION_K_X,
        "held_out": f"all start points k_X <= {0.9 * CALIBRATION_K_X}; WP-1 calibration cases keep k_X = {CALIBRATION_K_X}",
    }  # fmt: skip
    OUT.write_text(json.dumps(doc, indent=1), encoding="utf-8")
    print(f"written {OUT.relative_to(ROOT)}")
    for name, s in (("layer 1", l1), ("layer 2 (engine + L_c)", l2)):
        for cr in s["critical_k_x"]:
            print(
                f"{name}: k_m {cr['k_m']} critical k_X {cr['k_x_bracket']} start {[round(p['re_lambda_dom_per_s'], 2) for p in cr['start_points']]} 1/s, pass +-{cr['pass_half_width_pct']:.1f} %"
            )
    return 0


def at_point(snap: dict, k_m: float, k_x: float) -> dict:
    ids = {r.split("/")[1] for r in REACTORS}
    lines = [
        ln | {"x_ohm_per_km": ln["x_ohm_per_km"] * k_x} if ln["id"] in ids else ln
        for ln in snap["lines"]
    ]
    return scaled(snap, k_m) | {"lines": lines}


def make_point(c, snap: dict, run_id: str, out: str, layer2: bool = False) -> dict:
    """REAL M1, M4a, SM-01 M4b records and the m5 sheet for one snapshot; returns the M4a payload."""
    sys.path.insert(0, str(ROOT / "validation"))
    from m5 import sheet

    ex = json.loads(
        (ROOT / "frontend/public/examples/guided-d2-lr.example.json").read_text(encoding="utf-8")
    )
    sm01 = next(p["fields"] for p in ex["screens"]["transient"]["presets"] if p["id"] == "SM-01")
    settling = {
        "frequency_band_hz": 0.05,
        "voltage_band_kv": 0.0088,
        "window_s": 0.5,
    }  # as make_validation_fixtures

    def post(t: str, **body) -> dict:
        body = {"project_snapshot": snap, "parameters": {}, "solver_config": {}} | body
        rec = c.post(f"/api/analyses/{t}", json=body).json()["run_record"]
        assert rec["engine_kind"] == "REAL" and rec["result"]["status_code"] == "OK", rec["result"]
        return rec

    m1 = post("M1")
    ref = {k: m1[k] for k in ("record_id", "snapshot_hash", "result_hash")}
    ref |= {
        "analysis_type": "M1",
        "status": m1["result"]["status"],
        "result_payload": m1["result"]["payload"],
    }
    m4a, m4b = (
        post("M4a", depends_on=ref),
        post("M4b", depends_on=ref, parameters=sm01 | {"settling": settling}),
    )
    rdir, odir = ROOT / "validation" / "records", ROOT / "validation" / "out" / out / run_id
    for name, rec in (("M1", m1), ("M4a", m4a), ("SM-01", m4b)):
        (rdir / f"{run_id}_{name}.mgrun.json").write_text(json.dumps(rec), "utf-8")
    odir.mkdir(parents=True, exist_ok=True)
    sh = sheet.input_sheet(m4b, with_layer2=layer2)
    (odir / "sheet.json").write_text(json.dumps(sh, indent=1), encoding="utf-8")
    (odir / "params.txt").write_text(sheet.psim_params(sh), encoding="utf-8")
    pay = m4a["result"]["payload"]
    dom = pay["dominant_modes"][0]
    ev = pay["eigenvalues"][dom["eigenvalue_index"]]
    print(f"{run_id}: sigma {ev[0] if isinstance(ev, list) else ev}, {dom['frequency_hz']:.3f} Hz, zeta {dom['damping_ratio']:.4f}, "
          f"M4b {m4b['result']['payload']['transient_class']}; indicators {pay['indicators']}; written {odir.relative_to(ROOT)}")  # fmt: skip
    return pay


def client():
    from fastapi.testclient import TestClient

    from mgapp.config import EngineChoice, Settings
    from mgapp.main import create_app

    # offline tool: an unstable M4b integrates to network loss and can pass the app's 30 s budget
    return TestClient(
        create_app(
            Settings(engine=EngineChoice.REAL, time_budget_s_override=900), serve_static=False
        )
    )


def inner_point(k_m: float, k_x: float, layer2: bool) -> int:
    from measure_time import snapshot

    pred = json.loads(OUT.read_text(encoding="utf-8"))
    assert k_m in pred["k_m"] and 0 < k_x <= pred["k_x_cap"], (
        "point outside the frozen protocol (D-138)"
    )
    run_id = f"BT{'L2' if layer2 else ''}_km{k_m:g}_kx{k_x:.4f}".replace(".", "p")
    make_point(client(), at_point(snapshot(CASE), k_m, k_x), run_id, "boundary", layer2)
    return 0


def calibration_cases(snap: dict) -> dict[str, dict]:
    """WP-1, manuscript 3.10.4: six layer-1 SM-01 cases on D2-LR beside the 11 of Doc 13 §5."""

    def tau(t: float) -> dict:
        return snap | {"inverters": [i | {"tau_p_s": t, "tau_q_s": t} for i in snap["inverters"]]}

    def k_r(k: float) -> dict:  # cable R only, reactors fixed (D-141)
        return snap | {"lines": [ln | {"r_ohm_per_km": ln["r_ohm_per_km"] * k} if ln.get("kind") != "REACTOR" else ln
                                 for ln in snap["lines"]]}  # fmt: skip

    return {"CAL_tau0p01": tau(0.01), "CAL_tau0p02": tau(0.02), "CAL_tau0p10": tau(0.10),
            "CAL_kR2": k_r(2), "CAL_kR8": k_r(8), "CAL_km2": scaled(snap, 2)}  # fmt: skip


def inner_calib() -> int:
    from measure_time import snapshot

    c = client()
    for run_id, snap in calibration_cases(snapshot(CASE)).items():
        make_point(c, snap, run_id, "calibration")
    return 0


def main(argv: list[str]) -> int:
    if argv[:1] == ["--inner"]:
        if argv[1:2] == ["--point"]:
            return inner_point(float(argv[2]), float(argv[3]), "--layer2" in argv)
        if argv[1:2] == ["--calib"]:
            return inner_calib()
        return inner()
    cmd = [
        uv(),
        "run",
        "--project",
        str(BACKEND),
        "python",
        str(Path(__file__).resolve()),
        "--inner",
        *argv,
    ]
    return subprocess.call(cmd, cwd=BACKEND)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
