"""Layer-2 one-cycle mean diagnostic (RESULTS_LAYER2.md §2b, D-134). Not a verdict.

Both tools get the same 20 ms moving mean on a 0.5 ms grid, then m5 `series` and `mode`
compare from 0.55 s under policy v3 layer 2.

Run from validation/: python diagnostics/layer2_onecycle.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from m5 import compare, psim  # noqa: E402

DT, N = 5e-4, 40  # 40 × 0.5 ms = one 50 Hz cycle


def one_cycle(t: np.ndarray, y: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Moving mean over exactly N samples, stamped at the window centre."""
    m = np.convolve(y, np.ones(N) / N, mode="valid")
    return t[: len(m)] + (N - 1) * DT / 2, m


def filtered(series: dict[str, np.ndarray], grid: np.ndarray) -> dict[str, np.ndarray]:
    out = {}
    for k, v in series.items():
        if k == "time":
            continue
        tc, out[k] = one_cycle(grid, np.interp(grid, series["time"], v))
    return {"time": tc} | out


def run(case: str, t_end: float) -> dict:
    rec = json.loads(Path(f"records/{case}.mgrun.json").read_text(encoding="utf-8"))
    pay, t0 = rec["result"]["payload"], rec["parameters"]["disturbance"]["start_time_s"]
    data = psim.read_psim(f"out/results_layer2/{case}.txt")
    grid = np.arange(data["time"][0], t_end + 1e-9, DT)
    pf = filtered(data, grid)
    eng = psim.until(psim.engine_series(pay), t_end, 0.0)
    ef = filtered(eng, grid)
    stop = pf["time"][-1] - 0.01  # filter edge
    e_grid = psim.until(eng, stop, psim.LAYER2_FROM_S)["time"]
    ef_on = {"time": e_grid} | {
        k: np.interp(e_grid, ef["time"], v) for k, v in ef.items() if k != "time"
    }
    pol = compare.policy_for_layer(2)
    rows = compare.series(ef_on, pf, t0, pol, 2, rec["snapshot"]["nominal_voltage_kv"] * 1e3)
    w = e_grid >= t0
    mode = compare.mode(ef_on["f_INV1"][w], psim.resample(pf, "f_INV1", e_grid[w]),
                        e_grid[1] - e_grid[0], pol, 2)  # fmt: skip
    return {"case": case, "policy_sha256": pol["sha256"], "series": rows,
            "mode_f_INV1": mode | {"window_s": [float(e_grid[w][0]), float(e_grid[w][-1])]}}  # fmt: skip


if __name__ == "__main__":
    # self-check: the mean removes a 50 Hz tone exactly and keeps a constant
    tt = np.arange(0, 0.2, DT)
    _, m = one_cycle(tt, 3.0 + np.sin(2 * np.pi * 50 * tt))
    assert np.allclose(m, 3.0, atol=1e-12)
    out = [run("d2-lr_DR-01", 2.5), run("d2-lr_SM-01", 2.0)]
    print(json.dumps(out, indent=1, default=float))
