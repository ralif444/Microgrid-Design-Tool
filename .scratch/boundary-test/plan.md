# Boundary test and remaining RM4/RM5 evidence: two tracks

Status: ready-for-human

Source: council verdict `Claude outputs/PUTUSAN_COUNCIL_validasi_tambahan_2026-12-07.md`, handoff in the same folder, Doc 9 D-135.

## Fixed decisions (D-135)
- PSIM step 2.5 µs; final bisection bracket repeated once at 1.25 µs.
- Layer-2 `mode` uses the declared one-cycle mean (Doc 13 §10), filtered to filtered.
- Boundary verdicts on `mode` (σ sign with §6 trust rules) only; LIM = 0 required, otherwise the point is out of scope (reuse `validation/predictions/limiter_v1.json`).
- Axis (D-137): reactor reactance k_X (LR1, LR2, R kept) × k_m at λ = 1.
- Predicted direction: layer-2 critical k_X below the engine's (engine conservative, $L_c$ adds about 0.2 in k_X); layer 1 matches the engine.
- Policy v3 accepted by the supervisor.

## Full track (main)
1. Finish tier D TS-01 D2-LR (aid check, then full run).
2. Done: λ×k_m has no boundary (D-136); k_X × k_m engine study done (D-137, `validation/parametric/km_kx.json`), critical k_X 0.13–0.53 over k_m 0.25–4.
3. WP-1: six calibration runs on D2-LR (τ 0.01/0.02/0.10 s, k_R 2/8, k_m 2); r_in from layer-2 SM data via the one-cycle mean.
4. Freeze `validation/predictions/boundary_v1.json` in a dated commit: 2–3 k_m (suggest 1, 2, 4: their layer-2 boundary stays in reach), engine critical k_X, engine-with-$L_c$ critical k_X (test-only run) as the layer-2 prediction, predicted verdict per bisection point, stability criterion, bisection protocol (bracket ±20 %, halve to about 5 %, expand if PSIM falls outside), step.
5. Feasibility run at the smallest k_X first (numerical collapse check), then bisection in layer 1 and layer 2 (parallel, about 15 + 5 runs).
6. Only if the layer-2 shift exceeds the band: one no-$L_c$ copy at the boundary (SM-01-NLC pattern).
7. Test: no boundary point within the bracket of any WP-1 calibration point (distance, not identity).
8. `validation/RESULTS_BOUNDARY.md`, register entry, WP-4 manuscript.

## Backup track (if time runs out)
Steps 1–3 and the 1D sweeps that have grids; WP-3 dropped from the skripsi (one sentence in 4.7 as future work) and kept for the paper.

## Blocked
- P7: grids are in manuscript Tabel 4.7 (D-136 K448); only the D2-LR field mapping is open.
