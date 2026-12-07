"""Layer-2 boundary-test fit (RESULTS_BOUNDARY.md, D-138): f_INV1 one-cycle mean, matrix pencil, LIM check.

Run from validation/: python diagnostics/boundary_l2_fit.py CASE [LO-HI ...]
CASE is the run id (e.g. BTL2_km1_kx0p2869); export in out/results_boundary/, record in records/.
Without windows: 0.55-0.95, 0.55-end, 1.05-end, 1.05-2.0 s, end = first LIM after 0.3 s minus 0.05 s (max 2.9).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from layer2_onecycle import DT, one_cycle  # noqa: E402
from m5 import compare, psim  # noqa: E402

case, wins = sys.argv[1], [tuple(map(float, w.split("-"))) for w in sys.argv[2:]]
pol = compare.policy_for_layer(2)
d = psim.read_psim(f"out/results_boundary/{case}.txt")
t = d["time"]
lim = (d["LIM_INV1"] > 0.5) | (d["LIM_INV2"] > 0.5)
after = t[lim & (t > 0.3)]
first = float(after[0]) if len(after) else None
fin = all(np.isfinite(v).all() for v in d.values())
print(
    f"{case}: t_end {t[-1]:.4f}, finite {fin}, LIM samples {int(lim.sum())}, first LIM after 0.3 s {first}"
)
grid = np.arange(t[0], t[-1] + 1e-12, DT)
tc, f = one_cycle(grid, np.interp(grid, t, d["f_INV1"]))
pay = json.loads(Path(f"records/{case}_M4a.mgrun.json").read_text("utf-8"))["result"]["payload"]
end = min(first - 0.05, 2.9) if first else 2.9
for lo, hi in wins or [(0.55, 0.95), (0.55, end), (1.05, end), (1.05, 2.0)]:
    if hi <= lo + 0.3:
        continue
    w = np.arange(lo, hi + 1e-12, 2.5e-3)
    r = compare.eig(np.interp(w, tc, f), 2.5e-3, pay, pol, 2)
    m, p = r["psim"]["mode"], r["psim"]
    print(
        f"  {lo}-{hi:.2f} s: sigma {m['sigma_per_s']:+.3f}, f {m['freq_hz']:.3f}, R2 {p['r2']:.6f}, SNR {p['snr']:.0f}, trusted {p['trusted']}"
    )
for a in [0.5, 0.9, 1.2, 1.5, 2.0, 2.5]:
    s = (tc > a) & (tc < a + 0.1)
    print(f"  one-cycle peak-to-peak {a}-{a + 0.1:.1f} s: {np.ptp(f[s]) * 1e3:.4f} mHz")
