"""Boundary test is held out from the WP-1 calibration set (council (b), D-138)."""

from __future__ import annotations

import json
from pathlib import Path

PRED = json.loads(
    (Path(__file__).parents[1] / "predictions" / "boundary_v1.json").read_text(encoding="utf-8")
)
CALIBRATION_K_X = 1.0  # WP-1: τ, k_R and k_m cases all on the nominal reactors (3.10.4)


def test_no_boundary_point_near_calibration():
    assert (
        PRED["k_x_cap"] < CALIBRATION_K_X and "k_x_cap" in PRED["bisection"]
    )  # widening stops at the cap
    for layer in ("layer_1", "layer_2"):
        for cr in PRED["prediction"][layer]["critical_k_x"]:
            assert max(sp["k_x"] for sp in cr["start_points"]) <= PRED["k_x_cap"], (
                layer,
                cr["k_m"],
            )


def test_layer2_prediction_below_layer1():
    l1 = {
        c["k_m"]: sum(c["k_x_bracket"]) / 2 for c in PRED["prediction"]["layer_1"]["critical_k_x"]
    }
    l2 = {
        c["k_m"]: sum(c["k_x_bracket"]) / 2 for c in PRED["prediction"]["layer_2"]["critical_k_x"]
    }
    assert l1.keys() == l2.keys() == set(PRED["k_m"])
    assert all(l2[k] < l1[k] for k in l1)


def test_every_run_point_held_out():
    """After the runs (plan step 7): every PSIM point in RESULTS_BOUNDARY §2 sits at k_X <= cap,
    and no closed bracket reaches the calibration k_X."""
    text = (Path(__file__).parents[1] / "RESULTS_BOUNDARY.md").read_text(encoding="utf-8")
    table = text.split("## 2. Verdicts")[1].split("\n## ")[0]
    rows = [r.split("|") for r in table.splitlines() if r.startswith("| BT")]
    k_x = [float(r[4]) for r in rows]
    assert len(k_x) >= 30
    assert max(k_x) <= PRED["k_x_cap"] < CALIBRATION_K_X
