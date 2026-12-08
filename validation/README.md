# Offline M5 validation (Doc 13)

Outside the app; must not import `mgapp` or `mgengine` (manuscript 4.3.8). Needs numpy only;
the engine environment has it. Step by step: `docs/PSIM_BUILD_GUIDE.md`.

| Module | Doc 13 | Does |
|---|---|---|
| `m5/sheet.py` | §3, §8 step 5 | Input sheet and PSIM parameter file from a REAL RunRecord (FAKE or failed records refused): parameters, M1 initial state, disturbance in SI units |
| `m5/layer2.py` | §7 | Pogaku 2007 Table I inverter scaled in p.u. to each rating; delay (Holmes 2009); limiter |
| `m5/psim.py` | §5, §10 | Read the SIMVIEW export, drop the duplicated disturbance row, resample onto the engine grid; derive S, loading, sharing, losses |
| `m5/compare.py` | §5, §6 | Hash-locked policy (v2 in force, v1 history), Eq. 13.5 steady, Eq. 13.6 NRMSE, settling, nadir/peak, the engine's class rule, modes |
| `m5/mpencil.py` | §6 | Matrix-pencil dominant mode with the R² ≥ 0.99, SNR ≥ 10 trust rule |

PSIM export names: `Time`, `f_sys` (Hz, mean of the inverters in service), `f_<inverter>` (Hz),
`P_`/`Q_<inverter>` (W, VAR), `V_<bus>` (V LL RMS), `A_<bus>` (deg, first bus = 0), `I_<line>` (A).

```
cd validation
../engine/.venv/Scripts/python -m pytest -p no:cacheprovider tests
../engine/.venv/Scripts/python -m m5 sheet RECORD.json out/CASE [--layer2] [--t-end S]
../engine/.venv/Scripts/python -m m5 steady M1_RECORD.json psim.csv 1
../engine/.venv/Scripts/python -m m5 series M4B_RECORD.json psim.csv 1
../engine/.venv/Scripts/python -m m5 class M4B_RECORD.json psim.csv
../engine/.venv/Scripts/python -m m5 mode M4B_RECORD.json psim.csv 1 [SIGNAL] [UNTIL_S]
../engine/.venv/Scripts/python -m m5 eig M4A_RECORD.json psim.csv 1 SIGNAL T_FROM T_TO
../engine/.venv/Scripts/python -m m5.verify_layer1   # layer-1 closing check, 35 comparisons
```

Policy in force: v2 for layer 1, v3 for layer 2 (v2 plus the NRMSE resolution floor, D-133).
Layer 1 is closed (2026-12-06): verdicts in `RESULTS_LAYER1.md`, archive manifest `archive_layer1.json`
(zip in `out/archive/`, git-ignored). Layer 2 complete (tiers A–D, 2026-12-07): `RESULTS_LAYER2.md`. Boundary test closed 2026-12-07: `RESULTS_BOUNDARY.md` (one diagnostic run open, BTL2NLC). WP-1 calibration run, 2 PASS / 4 FAIL, no threshold (D-159): `RESULTS_CALIBRATION.md`. Writing references: `../docs/SKRIPSI_M5_*_REFERENCE.md`. Offline validation report (WP 1.6.6, per case, no aggregate score): `REPORT.md`. After every new result: `uv run --project engine python tools/evidence_manifest.py` from the repo root.

## Where things are

| Item | Place | In git |
|---|---|---|
| Layer 1 / layer 2 suite verdicts | `RESULTS_LAYER1.md`, `RESULTS_LAYER2.md` | yes |
| Boundary test (reactor k_X × k_m) | `RESULTS_BOUNDARY.md` (summary in §0) | yes |
| Calibration runs (WP-1) | `RESULTS_CALIBRATION.md` | yes |
| Frozen predictions | `predictions/` (`boundary_v1.json`, `a1_diagnostic_v1*.json`, `limiter_v1.json`) | yes |
| Engine parameter studies | `parametric/` | yes |
| Figure and table data for Bab 4 (`../tools/validation_figdata.py`) | `figdata/` | yes |
| Diagnostics (not verdicts) | `diagnostics/layer2_onecycle.py`, `diagnostics/boundary_l2_fit.py` | yes |
| Cited REAL engine records, gzipped (D-145, `tools/evidence_manifest.py`) | `evidence/` | yes |
| Layer-1 archive manifest | `archive_layer1.json` | yes |
| Run records | `records/` | no |
| Suite sheets, PSIM schematics | `out/layer1/`, `out/layer2/` | no |
| Suite PSIM exports | `out/results/` (layer 1), `out/results_layer2/` (layer 2) | no |
| Boundary sheets / exports | `out/boundary/<run_id>/`, `out/results_boundary/<run_id>.txt` | no |
| Calibration sheets / exports | `out/calibration/<case>/`, `out/results_calibration/<case>.txt` | no |
| Layer-1 archive zip | `out/archive/` | no |

The engine-side tools live in `../tools/` (`boundary_prediction.py`, `a1_network_dynamics.py`, `km_lambda_sweep.py`). The commands above also run as `uv run --project ../backend python -m m5 …` from this folder.

Records: `uv run --project backend python tools/make_validation_fixtures.py --records validation/records`
(every case; git-ignored). Test fixtures and the limiter prediction: the same tool without
`--records`. Changing a `m5/policy_v*.json` breaks its hash lock on purpose: thresholds change only
through a new policy version.
