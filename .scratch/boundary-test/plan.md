# Boundary test and remaining RM4/RM5 evidence: two tracks

Status: ready-for-human

Source: council verdict `Claude outputs/PUTUSAN_COUNCIL_validasi_tambahan_2026-12-07.md`, handoff in the same folder, Doc 9 D-135.

## Fixed decisions (D-135)
- PSIM step 2.5 µs; final bisection bracket repeated once at 1.25 µs.
- Layer-2 `mode` uses the declared one-cycle mean (Doc 13 §10), filtered to filtered.
- Boundary verdicts on `mode` (σ sign with §6 trust rules) only; LIM = 0 required, otherwise the point is out of scope (reuse `validation/predictions/limiter_v1.json`).
- Axis (D-137): reactor reactance k_X (LR1, LR2, R kept) × k_m at λ = 1.
- Predicted direction: layer-2 critical k_X below the engine's (engine conservative, $L_c$ adds about 0.2 in k_X); layer 1 matches the engine. **Outcome:** both wrong in size, engine optimistic in both layers (step 5).
- Policy v3 accepted by the supervisor.

## Full track (main)
1. Done (D-135 K442): tier D TS-01 D2-LR PASS.
2. Done: λ×k_m has no boundary (D-136); k_X × k_m engine study done (D-137, `validation/parametric/km_kx.json`), critical k_X 0.13–0.53 over k_m 0.25–4.
3. WP-1: six calibration runs on D2-LR (τ 0.01/0.02/0.10 s, k_R 2/8, k_m 2); r_in from layer-2 SM data via the one-cycle mean. Sheets and predictions ready, r_in done (D-141); A1A4 predictions added before any run (23780d0). **Done (D-159):** 2 PASS, 4 FAIL; no r_τ / κ threshold follows.
4. Done (D-138): `validation/predictions/boundary_v1.json` frozen; held-out test `validation/tests/test_boundary_holdout.py`.
5. Done (D-139–D-157): bisection closed in layer 1 at k_m 1, 2, 4 and in layer 2 at k_m 1; all FAIL, engine optimistic; layer-1 cause A1 (D-146, D-149). Summary `validation/RESULTS_BOUNDARY.md` §0.
6. Triggered (layer-2 shift +136 % against ±34 %, D-156): one no-$L_c$ copy at the boundary (SM-01-NLC pattern). Sheet and prediction ready (79cd61a, `BTL2NLC_km1_kx0p3156`); **PSIM run open.**
7. Done (D-138 K458): `validation/tests/test_boundary_holdout.py`; checked again on the run points after the runs (D-161).
8. Done: `validation/RESULTS_BOUNDARY.md` §0, register D-138–D-158. Open: WP-4 manuscript text (`.scratch/writing/structure.md`).

## Backup track (if time runs out)
Steps 1–3 and the 1D sweeps (done, D-141); WP-3 dropped from the skripsi (one sentence in 4.7 as future work) and kept for the paper.

## Blocked
