# Evidence package (WP 1.7.5)

Index of the evidence for the skripsi and the stage 1.7 exit gate. Everything tracked is in git at the evidence tag; untracked items must be backed up by hand. Compiled 2026-12-08.

| Item | Where | Tracked |
|---|---|---|
| Gate results per criterion | `docs/gate_log.md` | no: local only |
| Decisions and assumptions | `docs/09_register.md` | yes |
| Requirement → test matrix (145 requirements, 140 tested, 5 recorded exceptions) | `docs/regression/coverage_matrix.md` (`python tools/coverage_matrix.py`) | yes |
| Full regression 2026-12-08 and, after D-166, 2026-12-09: check, engine, Python, client, offline validation, build, E2E Chromium and Chrome | `docs/regression/2026-12-08/`, `docs/regression/2026-12-09/` | yes |
| Earlier regression and timing | `docs/regression/2026-11-03/`, `docs/regression/2026-12-03/timing.json` | yes |
| Replay of archived and cited records (935 and 563, all REPRODUCED) | `docs/regression/2026-12-07/` | yes |
| Cross-machine replay of the 563 cited records: same laptop, clean environment 563 REPRODUCED; Linux 233 REPRODUCED, 330 DIFFER in floating-point digits | `docs/regression/2026-12-10/` | yes (`.log` files local) |
| Offline validation report (WP 1.6.6) | `validation/REPORT.md` | yes |
| Per-case validation results | `validation/RESULTS_LAYER1.md`, `RESULTS_LAYER2.md`, `RESULTS_BOUNDARY.md`, `RESULTS_CALIBRATION.md` | yes |
| Frozen tolerance policies and predictions | `validation/m5/policy_v*.json`, `validation/predictions/` | yes |
| Cited REAL RunRecords (gzipped) and manifest | `validation/evidence/` | yes |
| Layer-1 archive manifest | `validation/archive_layer1.json` | yes |
| Figure and table data for Bab 4 | `validation/figdata/` | yes |
| Limitations list (WP 1.7.6) | `docs/LIMITATIONS.md` | yes |
| Demo script (WP 1.7.4) and UAT script | `docs/demo_script.md`, `docs/UAT_SCRIPT.md` | no: local only |
| PSIM exports, sheets, schematics, run records | `validation/out/`, `validation/records/` | no: back up by hand |
| Layer-1 archive zip | `validation/out/archive/` | no: back up by hand |
| Manuscript | `docs/ref/Seminar.pdf` | no (git-ignored) |

## Reproduce

```
cd backend && uv sync && cd ..
cd frontend && npm ci && cd ..
uv run --python 3.13 python tools/build_frontend.py
uv run --python 3.13 python tools/check.py
uv run --python 3.13 python tools/test.py
uv run --project engine python tools/replay_archive.py --help
```

## Tag and backup

- Evidence tag: `skripsi-evidence-2026-12-23` (adds the cross-machine replay to `skripsi-evidence-2026-12-09`; app and engine code unchanged).
- Hand backup of the untracked folders above.
