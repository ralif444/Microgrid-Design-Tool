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
    return [[c.strip() for c in r.split("|")[1:-1]] for r in text.splitlines() if r.startswith(prefix)]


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
    return {r["record"].removesuffix("_M1.mgrun.json"): (r["A1A4"]["sigma_per_s"], r["A1A4"]["freq_hz"]) for r in rows}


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
    base = [r for r in rows if "1.25" not in r[1]]  # 1.25 µs reruns are time-step checks, not new points
    ids = [run_id(r[1], r[2], r[3]) for r in base]
    a1 = a1a4([i for i in ids if not i.startswith("BTL2_")])  # A1A4 is a layer-1 model (no L_c)
    out = []
    for r, rid in zip(base, ids, strict=True):
        s, f = (num(x) for x in re.match(rf"({NUM}), ({NUM})", r[5]).groups())
        es, ef, _ = m4a(rid)  # BTL2 records hold the engine without L_c; the L_c value is in the §2 prediction text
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
    out.append(["D2-LR", round(ind["r_tau"], 4), round(ind["kappa"], 4), -9.18, 6.15, -8.51, 6.29, 0.67, round(0.5 + 0.851, 3), "PASS"])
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
                for t, f, p, v in zip(d["time"], d["f_INV1"], d["P_INV1"], d["V_B1"])]  # fmt: skip

    rows = fmt("engine", eng)
    for src, path in (("psim_l1", "out/results/d2-lr_DR-01_dt2p5us.txt"), ("psim_l2", "out/results_layer2/d2-lr_DR-01.txt")):
        rows += fmt(src, psim.read_psim(VAL / path))
    write("dr01_waveforms.csv", ["source", "t_s", "f_inv1_hz", "p_inv1_kw", "v_b1_v"], rows)


def km_lambda() -> None:
    pts = json.loads((VAL / "parametric" / "km_lambda.json").read_text(encoding="utf-8"))["points"]
    write("km_lambda.csv", ["k_m", "lambda", "status", "zeta_min"],
          [[p["k_m"], p["lambda"], p["status"], round(p["zeta_min"], 5)] for p in pts])  # fmt: skip


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    assert num("−0.5") == -0.5 and run_id("2 (no $L_c$)", "1", "0.315563") == "BTL2NLC_km1_kx0p3156"
    boundary_points()
    engine_curves()
    calibration()
    dr01_waveforms()
    km_lambda()
