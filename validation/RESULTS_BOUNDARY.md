# Boundary test results (reactor X × k_m, PSIM)

Basis: frozen prediction `predictions/boundary_v1.json` (D-138; verdict rule, bisection, pass width, time steps), axis D-137, plan `.scratch/boundary-test/plan.md`. Points are made by `python tools/boundary_prediction.py --point K_M K_X` (records `records/BT_*`, sheet and parameter file `out/boundary/BT_*/`, D-139).

## 1. Run log (each prediction written before its run)

### BT-1 — layer 1, k_m 1, k_X 0.2564 (0.8 × critical; `BT_km1_kx0p2564`, written 2026-12-07)

First run of the test: numerical feasibility (D-138 `first_run`).

- **PSIM:** Save As the layer-1 `d2-lr_SM-01` schematic, load `out/boundary/BT_km1_kx0p2564/params.txt`. Against `d2-lr_SM-01` only `l_LR1` (0.3 → 0.07692 mH), `l_LR2` (0.42 → 0.107688 mH) and the M1 start values change. Time step 2.5 µs, print step 200 (0.5 ms), 3.0 s, load aid as `d2-lr_SM-01` (50 µF + 1 Ω at B2).
- **Engine:** M4a UNSTABLE, dominant mode σ +2.84 s⁻¹, 9.80 Hz, ζ −0.046 (INV2). The M4b SM-01 run shows the growth (f_sys peak-to-peak 0.24 → 1.02 → 4.28 mHz over 1.5–2.0, 2.0–2.5, 2.5–3.0 s, about ×4.2 per 0.5 s) but classes RECOVERED_STABLE, because the swing is still inside the ±0.05 Hz band at 3 s. Near the boundary the class says nothing; the D-138 verdict is the σ fit.
- **Feasibility pass rule:** the run reaches 3.0 s with finite values in every export column; before the step (0.9–1.0 s) f_INV1 stays within 1 mHz of f0 = 49.8909 Hz. A collapse stops the test (D-138).
- **Prediction: UNSTABLE.** `python -m m5 eig records/BT_km1_kx0p2564_M4a.mgrun.json CSV 1 f_INV1 1.5 3.0` gives a trusted fit (R² ≥ 0.99, SNR ≥ 10) with σ > +0.1 s⁻¹, near +2.84 s⁻¹ and 9.8 Hz. If the growth starts before the step (start-up error grows about ×17 per second), the window moves to where the oscillation stands clear, as for D2-AB (Doc 13 §5).
- **Next point:** UNSTABLE as predicted → k_X 0.3846 (1.2 × critical), predicted STABLE (σ −2.16 s⁻¹).

## 2. Verdicts

| Point | Layer | k_m | k_X | Predicted | PSIM σ (s⁻¹), f (Hz) | Verdict |
|---|---|---|---|---|---|---|
| BT-1 | 1 | 1 | 0.2564 | UNSTABLE (+2.84, 9.80) | pending | pending |
