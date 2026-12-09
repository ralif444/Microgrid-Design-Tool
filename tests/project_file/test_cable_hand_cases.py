"""Cable hand cases H1 - H6 (guideline §7; skripsi v3 Lampiran F.6) on the user's PUIL 2011 tables.

Expected values were worked by hand and committed before this test first ran (f61d34f). The
tables are private (data/private/, git-ignored), so the test skips where they are absent.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from mgapp.services.cable_sizing.method import METHOD_ID, CableSizingSettings, SizingElement
from mgapp.services.cable_sizing.registry import get_method
from mgapp.services.cable_sizing.tables import load_tables

ROOT = Path(__file__).parents[2]
TABLES = ROOT / "data" / "private" / "cable_tables.json"
FIXTURE = ROOT / "tests" / "fixtures" / "cable_hand_cases.json"
CASES = json.loads(FIXTURE.read_text(encoding="utf-8"))["cases"]

pytestmark = pytest.mark.skipif(not TABLES.exists(), reason="private PUIL tables not present")


@pytest.mark.parametrize("name", sorted(CASES))
def test_hand_case(name: str) -> None:
    c, x = CASES[name], CASES[name]["expected"]
    tables = load_tables(json.loads(TABLES.read_text(encoding="utf-8")))
    settings = CableSizingSettings.model_validate(c["settings"])
    method = get_method(METHOD_ID)
    assert method.validate(settings, tables) == []
    el = SizingElement(element_id=name, element_kind="LINE", ib_a=c["ib_a"],
                       ib_source="M2.sizing_check.per_line",
                       r_line_ohm_per_km=c.get("r_line_ohm_per_km"))  # fmt: skip
    [out] = method.size([el], settings, tables)
    assert out.outcome == x["outcome"]
    assert (out.device.device_class, out.device.in_a) == (x["class"], x["in_a"])
    if "size_mm2" in x:
        assert out.cable is not None
        assert out.cable.size_mm2 == x["size_mm2"]
        assert out.cable.iz_a == pytest.approx(x["iz_a"], abs=0.01)
    if "deviation_ratio" in x:
        assert out.r_check is not None
        assert out.r_check.r_cable_ohm_per_km == pytest.approx(x["r_cable_ohm_per_km"], abs=1e-4)
        assert out.r_check.deviation_ratio == pytest.approx(x["deviation_ratio"], abs=1e-4)
        assert out.r_check.flagged is x["flagged"]
        assert x["warning"] in out.warnings
