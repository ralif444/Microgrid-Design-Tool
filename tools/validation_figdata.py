"""Figure and table data for the validation chapter (Bab 4), written to validation/figdata/*.csv.

Sources only, no new results: engine and indicator values from the local records (validation/records,
git-ignored, so this runs on the machine that holds them), A1A4 from tools/a1_network_dynamics.py on the
same records, PSIM values from the verdict tables of validation/RESULTS_BOUNDARY.md §2 and
RESULTS_CALIBRATION.md §2, engine critical k_X from validation/parametric/km_kx.json, DR-01 D2-LR
waveforms from the engine record and the PSIM exports as compared by `m5 series`, the λ × k_m study
from validation/parametric/km_lambda.json.

Run from the repo root: python tools/validation_figdata.py
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "validation"
OUT = VAL / "figdata"
NUM = r"[+−-]?\d+(?:\.\d+)?"


def num(s: str) -> float:
    return float(s.replace("−", "-").replace("+", ""))


def table(md: Path, section: str, prefix: str) -> list[list[str]]:
    text = md.read_text(encoding="utf-8").split(section)[1].split("\n## ")[0]
    return [
        [c.strip() for c in r.split("|")[1:-1]] for r in text.splitlines() if r.startswith(prefix)
    ]


def record(name: str) -> dict:
    return json.loads((VAL / "records" / name).read_text(encoding="utf-8"))


def m4a(run_id: str) -> tuple[float, float, dict]:
    p = record(f"{run_id}_M4a.mgrun.json")["result"]["payload"]
    d = p["eigenvalues"][p["dominant_modes"][0]["eigenvalue_index"]]
    ind = {k: v["value"] for k, v in p["indicators"].items()}
    return d["real_per_s"], abs(d["imag_per_s"]) / (2 * 3.141592653589793), ind


def a1a4(run_ids: list[str]) -> dict[str, tuple[float, float]]:
    paths = [str(VAL / "records" / f"{r}_M1.mgrun.json") for r in run_ids]
    out = subprocess.run([sys.executable, str(ROOT / "tools" / "a1_network_dynamics.py"), *paths],
                         capture_output=True, text=True, check=True).stdout  # fmt: skip
    rows = [json.loads(line) for line in out.splitlines() if line.startswith("{")]
    return {
        r["record"].removesuffix("_M1.mgrun.json"): (r["A1A4"]["sigma_per_s"], r["A1A4"]["freq_hz"])
        for r in rows
    }


def write(name: str, header: list[str], rows: list[list]) -> None:
    with (OUT / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows")


def run_id(layer: str, k_m: str, k_x: str) -> str:
    kx = f"{float(k_x):.4f}".replace(".", "p")
    tag = "BTL2NLC" if "no" in layer else "BTL2" if layer.startswith("2") else "BT"
    return f"{tag}_km{int(float(k_m))}_kx{kx}"


def boundary_points() -> None:
    rows = table(VAL / "RESULTS_BOUNDARY.md", "## 2. Verdicts", "| BT")
    base = [
        r for r in rows if "1.25" not in r[1]
    ]  # 1.25 µs reruns are time-step checks, not new points
    ids = [run_id(r[1], r[2], r[3]) for r in base]
    a1 = a1a4([i for i in ids if not i.startswith("BTL2_")])  # A1A4 is a layer-1 model (no L_c)
    out = []
    for r, rid in zip(base, ids, strict=True):
        s, f = (num(x) for x in re.match(rf"({NUM}), ({NUM})", r[5]).groups())
        es, ef, _ = m4a(
            rid
        )  # BTL2 records hold the engine without L_c; the L_c value is in the §2 prediction text
        if rid.startswith("BTL2_"):
            m = re.search(rf"\(({NUM}), engine with|engine with \$L_c\$ ({NUM})", r[4])
            es, ef = num(m.group(1) or m.group(2)), float("nan")
        a = a1.get(rid, (None, None))
        verdict = r[6].split(",")[0].split(" ")[0]
        out.append([r[0], r[1].split(" ")[0], "no_Lc" if "no" in r[1] else "", int(float(r[2])), float(r[3]),
                    s, f, round(es, 4), round(ef, 4), a[0] and round(a[0], 4), a[1] and round(a[1], 4), verdict])  # fmt: skip
    write("boundary_points.csv", ["point", "layer", "variant", "k_m", "k_x", "psim_sigma", "psim_f_hz",
          "engine_sigma_m4a_or_with_lc", "engine_f_hz", "a1a4_sigma", "a1a4_f_hz", "psim_verdict"], out)  # fmt: skip


def engine_curves() -> None:
    d = json.loads((VAL / "parametric" / "km_kx.json").read_text(encoding="utf-8"))
    write("engine_sigma_kx.csv", ["k_m", "k_x", "status", "engine_sigma"],
          [[p["k_m"], p["k_x"], p["status"], p.get("re_lambda_dom_per_s")] for p in d["points"]])  # fmt: skip
    psim = {1: (0.39663, 0.40865), 2: (0.594544, 0.610613), 4: (0.9, 0.9)}  # RESULTS_BOUNDARY §0
    write("critical_kx.csv", ["k_m", "engine_lo", "engine_hi", "psim_lo", "psim_hi", "psim_at_cap"],
          [[c["k_m"], *c["k_x_bracket"], *psim.get(c["k_m"], ("", "")), c["k_m"] == 4] for c in d["critical_k_x"]])  # fmt: skip


def calibration() -> None:
    rows = table(VAL / "RESULTS_CALIBRATION.md", "## 2. Verdicts", "| CAL_")
    out = []
    for r in [r for r in rows if "," in r[3]]:  # §2 verdict table only, not the §2a series table
        e = [num(x) for x in re.findall(NUM, r[3])[:2]]
        p = [num(x) for x in re.findall(NUM, r[4])[:2]]
        _, _, ind = m4a(r[0])
        tol = 0.5 + 0.1 * abs(p[0])
        out.append([r[0], round(ind["r_tau"], 4), round(ind["kappa"], 4), *e, *p,
                    round(abs(p[0] - e[0]), 3), round(tol, 3), r[6].split(" ")[0]])  # fmt: skip
    # reference D2-LR SM-01 (RESULTS_LAYER1 §1): PSIM −8.51 / 6.29 Hz against engine −9.18 / 6.15 Hz, PASS
    _, _, ind = m4a("d2-lr")
    out.append(
        [
            "D2-LR",
            round(ind["r_tau"], 4),
            round(ind["kappa"], 4),
            -9.18,
            6.15,
            -8.51,
            6.29,
            0.67,
            round(0.5 + 0.851, 3),
            "PASS",
        ]
    )
    write("calibration_wp1.csv", ["case", "r_tau", "kappa", "engine_m4b_fit_sigma", "engine_m4b_fit_f_hz", "psim_sigma",
          "psim_f_hz", "abs_dsigma", "sigma_tol", "verdict"], out)  # fmt: skip


def dr01_waveforms() -> None:
    """DR-01 on D2-LR: engine M4b and the PSIM exports the verdicts used (layer 1 at 2.5 µs, layer 2),
    f_INV1 (Hz), P_INV1 (kW) and V_B1 (V, line-line), raw samples, no averaging."""
    sys.path.insert(0, str(VAL))
    from m5 import psim  # the same readers `m5 series` uses

    eng = psim.engine_series(record("d2-lr_DR-01.mgrun.json")["result"]["payload"])

    def fmt(src: str, d: dict) -> list[list[str]]:
        return [[src, f"{t:.6g}", f"{f:.8g}", f"{p / 1e3:.6g}", f"{v:.6g}"]
                for t, f, p, v in zip(d["time"], d["f_INV1"], d["P_INV1"], d["V_B1"], strict=True)]  # fmt: skip

    rows = fmt("engine", eng)
    for src, path in (
        ("psim_l1", "out/results/d2-lr_DR-01_dt2p5us.txt"),
        ("psim_l2", "out/results_layer2/d2-lr_DR-01.txt"),
    ):
        rows += fmt(src, psim.read_psim(VAL / path))
    write("dr01_waveforms.csv", ["source", "t_s", "f_inv1_hz", "p_inv1_kw", "v_b1_v"], rows)


# (case, M4a record, PSIM export, layer, fit window as in the verdict, plotted range): the growth fits of
# RESULTS_LAYER1 §1 (verify_layer1.py) and RESULTS_LAYER2 §3 tier A/C, signal f_INV1 as `m5 eig` fits it
GROWTH = [
    ("d2ab_l1", "d2_M4a", "out/results/d2_M1.txt", 1, (0.05, 0.3), (0.0, 0.4)),
    ("d2lf_l1", "d2-lf_M4a", "out/results/d2-lf_M1.txt", 1, (1.0, 5.0), (0.0, 5.0)),
    ("d2ab_l2", "d2_M4a", "out/results_layer2/d2_SM-01.txt", 2, (0.5, 0.85), (0.0, 1.0)),
    ("d2ab_l2_nolc", "d2_M4a", "out/results_layer2/d2_SM-01_NLC.txt", 2, (0.375, 0.53), (0.0, 1.0)),
]


def growth() -> None:
    """Growing modes: PSIM f_INV1 samples and, per case, the `m5 eig` fit (same call as the verdict) and
    the M4a eigenvalue. Envelope anchor for the plot: f_ref = the engine M1
    system frequency (the operating point the mode grows from), amp = largest |f − f_ref| in the last
    fitted cycle, at t_to (drawing aid only, both envelopes share it; the first
    cycle still holds the start-up transient)."""
    sys.path.insert(0, str(VAL))
    import numpy as np
    from m5 import compare, psim

    series, fits = [], []
    for case, m4a_rec, path, layer, (t0, t1), (p0, p1) in GROWTH:
        data = psim.read_psim(VAL / path)
        keep = (data["time"] >= p0) & (data["time"] <= p1 + 1e-9)
        series += [
            [case, f"{t:.6g}", f"{f:.9g}"]
            for t, f in zip(data["time"][keep], data["f_INV1"][keep], strict=True)
        ]
        dt = 2.5e-3  # as `m5 eig` (__main__.py)
        t = np.arange(t0, t1 + 1e-12, dt)
        y = psim.resample(data, "f_INV1", t)
        e = compare.eig(y, dt, record(f"{m4a_rec}.mgrun.json")["result"]["payload"],
                        compare.policy_for_layer(layer), layer)  # fmt: skip
        m = e["psim"]["mode"]
        cyc = t >= t[-1] - 1 / m["freq_hz"]
        f_ref = record(m4a_rec.replace("_M4a", "_M1") + ".mgrun.json")["result"]["payload"][
            "system_frequency_hz"
        ]
        fits.append([case, layer, t0, float(t[-1]), round(m["sigma_per_s"], 4), round(m["freq_hz"], 4),
                     round(m["zeta"], 4), e["psim"]["trusted"], round(e["m4a"]["sigma_per_s"], 4),
                     round(e["m4a"]["freq_hz"], 4), e["verdict"], f"{f_ref:.9g}",
                     f"{float(np.abs(y[cyc] - f_ref).max()):.6g}"])  # fmt: skip
    write("growth_series.csv", ["id", "t_s", "f_inv1_hz"], series)
    write("growth_fits.csv", ["id", "layer", "t_from_s", "t_to_s", "sigma_psim", "freq_psim_hz", "zeta_psim",
                              "trusted", "sigma_m4a", "freq_m4a_hz", "verdict", "f_ref_hz", "amp_hz"], fits)  # fmt: skip


def ts01_waveforms() -> None:
    """TS-01 on D2-LR, layer 2: engine M4b and PSIM, raw and with the §2b one-cycle mean
    (diagnostics/layer2_onecycle.py, same operator on both), f_sys (Hz) and V_B2 (V, line-line)."""
    sys.path.insert(0, str(VAL))
    import numpy as np
    from diagnostics.layer2_onecycle import DT, filtered
    from m5 import psim

    eng = psim.engine_series(record("d2-lr_TS-01.mgrun.json")["result"]["payload"])
    data = psim.read_psim(VAL / "out/results_layer2/d2-lr_TS-01.txt")
    grid = np.arange(data["time"][0], data["time"][-1] + 1e-9, DT)
    eng = psim.until(eng, data["time"][-1])
    rows = []
    for src, d in (("engine", eng), ("psim_l2", data), ("engine_mean", filtered(eng, grid)),
                   ("psim_l2_mean", filtered(data, grid))):  # fmt: skip
        rows += [
            [src, f"{t:.6g}", f"{f:.9g}", f"{v:.6g}"]
            for t, f, v in zip(d["time"], d["f_sys"], d["V_B2"], strict=True)
        ]
    write("ts01_waveforms.csv", ["source", "t_s", "f_sys_hz", "v_b2_v"], rows)


def km_lambda() -> None:
    pts = json.loads((VAL / "parametric" / "km_lambda.json").read_text(encoding="utf-8"))["points"]
    write("km_lambda.csv", ["k_m", "lambda", "status", "zeta_min"],
          [[p["k_m"], p["lambda"], p["status"], round(p["zeta_min"], 5)] for p in pts])  # fmt: skip


# F2 (RESULTS_LAYER1 §3): PSIM exports per time step (µs) behind the steady test and the DR retests
DELAY_STEADY = [
    ("d1_M1", {10: "d1_M1", 5: "d1_M1_dt5us"}),
    ("d2-lr_M1", {10: "d2-lr_M1", 5: "d2-lr_M1_dt5us"}),
]
DELAY_SERIES = [
    ("d2-lr_DR-01", {10: "d2-lr_DR-01", 2.5: "d2-lr_DR-01_dt2p5us"}),
    ("d2-lr_DR-02", {10: "d2-lr_DR-02", 2.5: "d2-lr_DR-02_dt2p5us", 1.25: "d2-lr_DR-02_dt1p25us"}),
]
DELAY_Q = ["P_INV1", "Q_INV1", "Q_INV2", "V_INV1T", "V_INV2T", "V_B1"]


def delay_offset() -> None:
    """F2: steady error PSIM − engine (`m5 steady`) and NRMSE (`m5 series`, layer 1) per PSIM time step,
    the same CLI calls as verify_layer1.py."""

    def m5(*args: str) -> list[dict]:
        out = subprocess.run(
            [sys.executable, "-m", "m5", *args], cwd=VAL, capture_output=True, text=True, check=True
        )
        return json.loads(out.stdout)["rows"]

    rows = []
    for rec, runs in DELAY_STEADY:
        for dt, run in runs.items():
            for r in m5("steady", f"records/{rec}.mgrun.json", f"out/results/{run}.txt", "1"):
                if r["quantity"] in DELAY_Q:
                    rows.append(
                        ["steady", rec, dt, r["quantity"], f"{r['psim'] - r['engine']:.6g}"]
                    )
    for rec, runs in DELAY_SERIES:
        for dt, run in runs.items():
            for r in m5("series", f"records/{rec}.mgrun.json", f"out/results/{run}.txt", "1"):
                if r["quantity"] in DELAY_Q:
                    rows.append(["nrmse", rec, dt, r["quantity"], f"{r['nrmse']:.6g}"])
    write("delay_offset.csv", ["kind", "record", "dt_us", "quantity", "value"], rows)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    assert num("−0.5") == -0.5 and run_id("2 (no $L_c$)", "1", "0.315563") == "BTL2NLC_km1_kx0p3156"
    boundary_points()
    engine_curves()
    calibration()
    dr01_waveforms()
    growth()
    ts01_waveforms()
    km_lambda()
    delay_offset()
