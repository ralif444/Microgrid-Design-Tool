"""P3 tolerance comparer and P9 engine lock (alignment 2026-12-03)."""

from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest
from m5 import sheet, tolerance

FIX = Path(__file__).parent / "fixtures"
M1 = json.loads((FIX / "d2-lr_m1.runrecord.json").read_text(encoding="utf-8"))


def test_p3_identical_records() -> None:
    assert tolerance.differences(M1, copy.deepcopy(M1)) == {"identical": True, "quantities": {}}


def test_p3_perturbed_record_gives_the_known_maximum() -> None:
    other = copy.deepcopy(M1)
    other["result_hash"] = "changed"
    f = other["result"]["payload"]["system_frequency_hz"]
    other["result"]["payload"]["system_frequency_hz"] = f + 1e-6
    d = tolerance.differences(M1, other)
    q = d["quantities"]["system_frequency_hz"]
    assert q["max_abs"] == pytest.approx(1e-6)
    assert q["max_rel"] == pytest.approx(1e-6 / f)
    assert all(v["max_abs"] == 0 for k, v in d["quantities"].items() if k != "system_frequency_hz")


def test_p9_engine_lock_refuses_another_engine(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("M5_ENGINE_COMMIT", "not-this-engine")
    with pytest.raises(sheet.RefusedRecordError, match="evidence engine"):
        sheet.input_sheet(M1)
    monkeypatch.setenv("M5_ENGINE_COMMIT", M1["engine_git_commit"])
    sheet.input_sheet(M1)
