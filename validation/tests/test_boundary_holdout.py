"""Boundary test is held out from the WP-1 calibration set (council (b), D-138)."""

from __future__ import annotations

import json
from pathlib import Path

PRED = json.loads((Path(__file__).parents[1] / "predictions" / "boundary_v1.json").read_text(encoding="utf-8"))
CALIBRATION_K_X = 1.0  # WP-1: τ, k_R and k_m cases all on the nominal reactors (3.10.4)


def test_no_boundary_point_near_calibration():
    assert PRED["k_x_cap"] < CALIBRATION_K_X and "k_x_cap" in PRED["bisection"]  # widening stops at the cap
    for layer in ("layer_1", "layer_2"):
        for cr in PRED["prediction"][layer]["critical_k_x"]:
            assert max(sp["k_x"] for sp in cr["start_points"]) <= PRED["k_x_cap"], (layer, cr["k_m"])


def test_layer2_prediction_below_layer1():
    l1 = {c["k_m"]: sum(c["k_x_bracket"]) / 2 for c in PRED["prediction"]["layer_1"]["critical_k_x"]}
    l2 = {c["k_m"]: sum(c["k_x_bracket"]) / 2 for c in PRED["prediction"]["layer_2"]["critical_k_x"]}
    assert l1.keys() == l2.keys() == set(PRED["k_m"])
    assert all(l2[k] < l1[k] for k in l1)
