"""P2(a): every cited validation result has its REAL RunRecord committed (D-145).

The manifest is built by tools/evidence_manifest.py; this test needs only the committed files.
"""

from __future__ import annotations

import gzip
import json
from pathlib import Path

EVID = Path(__file__).parents[1] / "evidence"
MAN = json.loads((EVID / "manifest.json").read_text(encoding="utf-8"))
FIELDS = (
    "record_id",
    "analysis_type",
    "engine_kind",
    "engine_version",
    "engine_git_commit",
    "result_hash",
)


def test_every_cited_record_is_committed_and_real():
    assert MAN["records"]
    for e in MAN["records"]:
        rec = json.loads(gzip.decompress((EVID / e["file"]).read_bytes()))
        assert {k: rec[k] for k in FIELDS} == {k: e[k] for k in FIELDS}, e["record_id"]
        assert rec["engine_kind"] == "REAL" and e["cited_by"], e["record_id"]


def test_one_engine_source_behind_all_records():
    commits = {e["engine_git_commit"] for e in MAN["records"]}
    assert commits == set(MAN["engine_src_tree"])
    assert len(set(MAN["engine_src_tree"].values())) == 1, MAN["engine_src_tree"]


def test_no_uncited_record_files():
    listed = {e["file"] for e in MAN["records"]}
    assert {f"records/{p.name}" for p in (EVID / "records").glob("*.gz")} == listed
