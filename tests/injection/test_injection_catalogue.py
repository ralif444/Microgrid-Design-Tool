"""P1: injection catalogue I1–I8 (skripsi draft v3 Tabel 3.13) as a REAL regression (D-145).

Parameters live in `tests/fixtures/injection/catalogue.json`, committed before the first run.
Pass = exact status, and for M2 exactly the targeted limiting-constraint kind.
I3 is engine-level only.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient

from mgapp.adapters.real_engine import RealEngine
from mgapp.main import create_app

ROOT = Path(__file__).parents[2]
CAT = json.loads(
    (ROOT / "tests" / "fixtures" / "injection" / "catalogue.json").read_text(encoding="utf-8")
)
CASES = {c["id"]: c for c in CAT["cases"]}


def base() -> dict[str, Any]:
    d = json.loads(
        (ROOT / "frontend" / "public" / "examples" / "d2-lr.mgproj.json").read_text(
            encoding="utf-8"
        )
    )
    keys = ["buses", "lines", "loads", "load_profile", "inverters", "design_constraints"]
    return {
        "nominal_voltage_kv": d["project"]["nominal_voltage_kv"],
        "nominal_frequency_hz": d["project"]["nominal_frequency_hz"],
        **{k: copy.deepcopy(d[k]) for k in keys},
    }


def set_load_p(snap: dict[str, Any], p: dict[str, float]) -> dict[str, Any]:
    return snap | {
        "loads": [ld | ({"p_kw": p[ld["id"]]} if ld["id"] in p else {}) for ld in snap["loads"]]
    }


@pytest.fixture(scope="module")
def client() -> TestClient:
    return TestClient(create_app(engine=RealEngine(), serve_static=False))


def post(c: TestClient, t: str, snap: dict[str, Any], **body: Any) -> dict[str, Any]:
    r = c.post(
        f"/api/analyses/{t}",
        json={"project_snapshot": snap, "parameters": {}, "solver_config": {}} | body,
    )
    assert r.status_code == 200, r.text
    return r.json()["run_record"]


def m1_ref(rec: dict[str, Any]) -> dict[str, Any]:
    ref = {k: rec[k] for k in ("record_id", "snapshot_hash", "result_hash")}
    return ref | {
        "analysis_type": "M1",
        "status": rec["result"]["status"],
        "result_payload": rec["result"]["payload"],
    }


def run_case(c: TestClient, case: dict[str, Any]) -> dict[str, Any]:
    snap = base()
    if "load_p_kw" in case:
        snap = set_load_p(snap, case["load_p_kw"])
    if "load_scale" in case:
        s = case["load_scale"]
        snap["loads"] = [
            ld | {"p_kw": ld["p_kw"] * s, "q_kvar": ld["q_kvar"] * s} for ld in snap["loads"]
        ]
    snap["design_constraints"] = dict(case.get("design_constraints", {}))  # every other limit empty
    m1 = post(c, "M1", snap)
    if case["analysis"] == "M1":
        return m1["result"]
    m2_snap = set_load_p(snap, case["stale_load_p_kw"]) if "stale_load_p_kw" in case else snap
    return post(c, "M2", m2_snap, parameters=CAT["m2_parameters"], depends_on=m1_ref(m1))["result"]


def test_catalogue_matches_table_3_13() -> None:
    assert list(CASES) == [f"I{k}" for k in range(1, 9)]
    assert "engine_level_only" in CASES["I3"]


@pytest.mark.parametrize("cid", ["I1", "I2", "I4", "I5", "I6", "I7", "I8"])
def test_injection_case(client: TestClient, cid: str) -> None:
    case, r = CASES[cid], run_case(client, CASES[cid])
    exp = case["expect"]
    assert r["status"] == exp["status"], (cid, r["status"], r["status_code"], r["message"])
    if "status_code" in exp:
        assert r["status_code"] == exp["status_code"], r
    if "limiting_kinds" in exp:
        assert {lc["kind"] for lc in r["limiting_constraints"]} == set(exp["limiting_kinds"]), r[
            "limiting_constraints"
        ]
    if "issue" in exp:
        issues = (r["payload"] or {}).get("issues") or r["diagnostics"].get("issues") or []
        assert any(
            i.get("id") == exp["issue"]["id"] and i.get("field") == exp["issue"]["field"]
            for i in issues
        ), r
