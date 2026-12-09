"""Selection rule R1 (skripsi draft v2 3.10) applied to the 1D sweep candidates of D2-LR.

Usage: python tools/rule_r1.py

Reads validation/parametric/oned.json and, for total losses, the M1 RunRecords in
validation/records/parametric/ (git-ignored). Writes validation/parametric/r1.json. No engine call.
Candidates: every point of the six design-variable sweeps (k_m, k_n, tau_s, k_R, v_star, k_S), each
evaluated at lambda = 1; the lambda sweep is an operating condition, not a design, so it is left out.
R1, lexicographic, no weights:
  1 screen: M2 FEASIBLE at lambda = 1; M4a STABLE (max Re < 0); validity thresholds not set, so
    "validity not yet calibrated" is a label, not a filter; no TS disturbance declared for the sweep,
    so (d) does not apply;
  2 largest lambda_c; 3 within one lambda grid step of the best, largest zeta_min;
  4 still tied, smallest total losses at lambda = 1; 5 report runner-up and limiting constraints.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESIGN_VARS = ("k_m", "k_n", "tau_s", "k_R", "v_star", "k_S")


def losses_kw(record_id: str) -> float:
    r = json.loads(
        (ROOT / "validation/records/parametric" / f"{record_id}.mgrun.json").read_text("utf-8")
    )
    assert r["analysis_type"] == "M1"
    return r["result"]["payload"]["total_losses_kw"]


def rank(cands: list[dict], step: float) -> list[dict]:
    """R1 steps 2-4: lambda_c, then zeta_min inside one grid step of the leader, then losses."""
    left, order = list(cands), []
    while left:
        top = max(c["lambda_c"] for c in left)
        tied = [c for c in left if c["lambda_c"] >= top - step]
        best = min(tied, key=lambda c: (-c["zeta_min"], c["losses_kw"]))
        order.append(best)
        left.remove(best)
    return order


def main() -> None:
    d = json.loads((ROOT / "validation/parametric/oned.json").read_text("utf-8"))
    pts, recs = d["points"], d["records"]
    assert len(recs) == 3 * len(pts)
    cands, screened = [], []
    for i, p in enumerate(pts):
        if p["variable"] not in DESIGN_VARS:
            continue
        lc = p["loadability"]["lambda_c"] if p.get("loadability") else None
        row = {
            "variable": p["variable"],
            "value": p["value"],
            "m2_status": p["m2_status"],
            "stability_class": p.get("stability_class"),
            "lambda_c": lc,
            "zeta_min": p.get("zeta_min"),
            "losses_kw": losses_kw(recs[3 * i]["record_id"]),
            "limiting": (p.get("limiting") or {}).get("kind"),
            "r_tau": (p.get("indicators") or {}).get("r_tau"),
            "kappa": (p.get("indicators") or {}).get("kappa"),
        }
        ok = (
            p["m2_status"] == "FEASIBLE" and p.get("stability_class") == "STABLE" and lc is not None
        )
        (cands if ok else screened).append(row)
    step = pts[0]["loadability"]["grid_step"]
    order = rank(cands, step)
    out = {
        "rule": "R1, skripsi draft v2 3.10",
        "case": d["case"],
        "engine": d["engine"],
        "lambda_grid_step": step,
        "candidates": len(cands),
        "screened_out": screened,
        "validity": "not yet calibrated (no threshold for r_tau, kappa; REPORT §6)",
        "ranking": order,
    }
    (ROOT / "validation/parametric/r1.json").write_text(json.dumps(out, indent=1), "utf-8")
    for k, c in enumerate(order[:5], 1):
        print(
            k,
            c["variable"],
            c["value"],
            "lambda_c",
            round(c["lambda_c"], 4),
            "zeta",
            round(c["zeta_min"], 4),
            "loss",
            round(c["losses_kw"], 4),
            c["limiting"],
        )
    print(
        len(cands),
        "candidates,",
        len(screened),
        "screened out:",
        [(s["variable"], s["value"]) for s in screened],
    )


# self-check: lambda_c decides first; inside one step zeta wins; then losses
_a = {"lambda_c": 2.0, "zeta_min": 0.1, "losses_kw": 1.0}
_b = {"lambda_c": 1.98, "zeta_min": 0.3, "losses_kw": 2.0}
_c = {"lambda_c": 1.5, "zeta_min": 0.9, "losses_kw": 0.1}
assert rank([_a, _b, _c], 0.05) == [_b, _a, _c]

if __name__ == "__main__":
    main()
