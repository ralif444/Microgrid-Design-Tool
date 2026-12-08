# Boundary test results (reactor X × k_m, PSIM)

Basis: frozen prediction `predictions/boundary_v1.json` (D-138; verdict rule, bisection, pass width, time steps), axis D-137, plan `.scratch/boundary-test/plan.md`. Points are made by `python tools/boundary_prediction.py --point K_M K_X` (records `records/BT_*`, sheet and parameter file `out/boundary/BT_*/`, D-139).


## 0. Status and summary (closed 2026-12-07)

All D-138 brackets are closed; every layer-1 bracket end was confirmed at 1.25 µs. The engine is optimistic in every case: it calls points STABLE that PSIM shows UNSTABLE, so the true critical k_X lies above the predicted one and every case FAILS the pass test.

| Layer | k_m | Predicted critical k_X (engine) | PSIM bracket | PSIM critical k_X | Shift | Pass width | Verdict | Register |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 0.3205 | [0.39663, 0.40865] | 0.4026 | +25.6 % | ±4.0 % | FAIL | D-149, D-150 |
| 1 | 2 | 0.4285 | [0.594544, 0.610613] | 0.6026 | +40.6 % | ±3.4 % | FAIL | D-154, D-155 |
| 1 | 4 | 0.5295 | MARGINAL at the cap 0.9 | 0.9 (at the cap) | ≥ +70 % | ±2.9 % | FAIL | D-153, D-157 |
| 2 (with $L_c$) | 1 | 0.1275 | [0.286875, 0.315563] | 0.3012 | +136 % | ±34 % | FAIL | D-156 |

- **Cause (layer 1):** the quasi-static network (A1). The offline A1A4 model (§3, `tools/a1_network_dynamics.py`) reproduced every layer-1 boundary point at k_m 1, 2 and 4 within 0.23 s⁻¹ (bracket points within 0.07; the unneeded spare k_m 2 point at 0.9 0.185), against 1.5–13 s⁻¹ for the engine (`figdata/boundary_points.csv`).
- **Layer 2:** the PSIM boundary lies below the layer-1 one (0.301 against 0.403), the predicted direction of $L_c$, but $L_c$ moves it by about half of what the engine predicts (−0.10 against −0.19 in k_X).
- **Held out from calibration (plan step 7, checked 2026-12-07):** all 30 PSIM points in §2 lie at k_X ≤ 0.9 (the cap); the six WP-1 calibration runs keep the nominal reactors (k_X = 1.0: `l_LR1` 0.3 mH, `l_LR2` 0.42 mH in every `out/calibration/CAL_*/params.txt`). The nearest boundary point (k_m 4, at the cap) is 0.1 in k_X from the calibration set; every other closed bracket is at least 0.39 away. Test `tests/test_boundary_holdout.py::test_every_run_point_held_out`.
- **Files:** sheets and parameter files `out/boundary/<run_id>/`; PSIM exports `out/results_boundary/<run_id>.txt` (moved there from `out/results_layer2/` on 2026-12-07; register rows before D-158 cite the old folder); records `records/<run_id>_*.mgrun.json`; all git-ignored. Fits: layer 1 `python -m m5 eig records/<run_id>_M4a.mgrun.json out/results_boundary/<run_id>.txt 1 f_INV1 LO HI`; layer 2 `python diagnostics/boundary_l2_fit.py <run_id> [LO-HI ...]` (one-cycle mean, LIM check). Both from `validation/` with `uv run --project ../backend`.
## 1. Run log (each prediction written before its run)

### BT-1 — layer 1, k_m 1, k_X 0.2564 (0.8 × critical; `BT_km1_kx0p2564`, written 2026-12-07)

First run of the test: numerical feasibility (D-138 `first_run`).

- **PSIM:** Save As the layer-1 `d2-lr_SM-01` schematic, load `out/boundary/BT_km1_kx0p2564/params.txt`. Against `d2-lr_SM-01` only `l_LR1` (0.3 → 0.07692 mH), `l_LR2` (0.42 → 0.107688 mH) and the M1 start values change. Time step 2.5 µs, print step 200 (0.5 ms), 3.0 s, load aid as `d2-lr_SM-01` (50 µF + 1 Ω at B2).
- **Engine:** M4a UNSTABLE, dominant mode σ +2.84 s⁻¹, 9.80 Hz, ζ −0.046 (INV2). The M4b SM-01 run shows the growth (f_sys peak-to-peak 0.24 → 1.02 → 4.28 mHz over 1.5–2.0, 2.0–2.5, 2.5–3.0 s, about ×4.2 per 0.5 s) but classes RECOVERED_STABLE, because the swing is still inside the ±0.05 Hz band at 3 s. Near the boundary the class says nothing; the D-138 verdict is the σ fit.
- **Feasibility pass rule:** the run reaches 3.0 s with finite values in every export column; before the step (0.9–1.0 s) f_INV1 stays within 1 mHz of f0 = 49.8909 Hz. A collapse stops the test (D-138).
- **Prediction: UNSTABLE.** `python -m m5 eig records/BT_km1_kx0p2564_M4a.mgrun.json CSV 1 f_INV1 1.5 3.0` gives a trusted fit (R² ≥ 0.99, SNR ≥ 10) with σ > +0.1 s⁻¹, near +2.84 s⁻¹ and 9.8 Hz. If the growth starts before the step (start-up error grows about ×17 per second), the window moves to where the oscillation stands clear, as for D2-AB (Doc 13 §5).
- **Next point:** BT-2, the other bracket end, run in parallel.

### BT-2 — layer 1, k_m 1, k_X 0.3846 (1.2 × critical; `BT_km1_kx0p3846`, written 2026-12-07)

The other end of the start bracket, run beside BT-1 (both ends are always run, D-138).

- **PSIM:** as BT-1 with `out/boundary/BT_km1_kx0p3846/params.txt`: `l_LR1` 0.11538 mH, `l_LR2` 0.161532 mH.
- **Engine:** M4a STABLE, dominant mode σ −2.16 s⁻¹, 8.90 Hz, ζ +0.039 (INV2). M4b SM-01 RECOVERED_STABLE; f_sys peak-to-peak 3.29 mHz over 1.0–1.5 s (the step response), then 0.0046, 0.0015, 0.0005 mHz over the next three 0.5 s windows: the dominant mode is excited only at the µHz level.
- **Prediction: STABLE.** `python -m m5 eig records/BT_km1_kx0p3846_M4a.mgrun.json CSV 1 f_INV1 1.0 3.0` gives a trusted fit with σ < −0.1 s⁻¹, near −2.16 s⁻¹ and 8.9 Hz.
- **Risk:** the mode sits about three decades under the step response, so the fit may pick the faster step-response mode or fail the trust rule. Untrusted → the D-138 rerun at 5 s does not help a decaying mode; the window is cut to 1.0–2.5 s once and reported, and the point stays "undetermined" if that fails too.

### BT-L2a, BT-L2b — layer 2, k_m 1, k_X 0.102 and 0.153 (0.8 and 1.2 × the engine-with-$L_c$ critical; `BTL2_km1_kx0p1020`, `BTL2_km1_kx0p1530`, written 2026-12-07)

The required layer-2 start bracket (D-138 `layer_2_scope`), run in parallel.

- **PSIM:** Save As the layer-2 `d2-lr_SM-01` schematic (tier C), `.FILE` → `out/boundary/BTL2_km1_kx0p1020/params.txt` (resp. `…0p1530`). Against tier C only `l_LR1`, `l_LR2` (0.0306 / 0.04284 mH, resp. 0.0459 / 0.06426 mH), the start values and `t_end` (3 s) change. Time step 1.25 µs, print step 400 (0.5 ms), start-up aids as tier C.
- **Engine without $L_c$** (the records): UNSTABLE at both points, σ +13.70 s⁻¹, 10.72 Hz (k_X 0.102) and +9.43 s⁻¹, 10.48 Hz (k_X 0.153). The sheets needed a longer M4b budget (offline tool, 900 s): the growth runs to network loss.
- **Prediction (engine with $L_c$, `predictions/boundary_v1.json`):** BT-L2a UNSTABLE, σ +0.93 s⁻¹; BT-L2b STABLE, σ −0.82 s⁻¹. `m5 eig … CSV 2 f_INV1` on the one-cycle mean (D-135 K444), from 1.0 s (BT-L2b) or from where the growth stands clear (BT-L2a), until the first LIM.
- **Reading:** BT-L2b stable rejects the plain engine's verdict at that point and supports the $L_c$ attribution (cause (4)); both unstable says $L_c$ does not account for the shift.
- **Risk:** σ ≈ ±0.9 s⁻¹ moves the amplitude by about 2.5 × over 1 s, near the PWM ripple level seen in tier C (0.015 mHz rms on f). An untrusted fit is reported as undetermined (D-138).

### BT-1, BT-2 outcome (exports `out/results_boundary/BT_km1_kx0p2564.txt`, `…0p3846.txt`, fitted 2026-12-07)

- **Feasibility:** both runs reach 3.0 s, every column finite, no collapse: the test continues. BT-1 fails the pre-step rule (f_INV1 42 mHz off f0 at 0.9–1.0 s) because the mode grows from the start-up, ×1.84 per 0.1 s from 0.2 s, and settles into a bounded oscillation of about 5 Hz peak-to-peak from 1.6 s (no limiter in layer 1). The prediction's fallback applies: the fit window moves to the clear growth, 0.2–1.2 s.
- **BT-1** (`m5 eig … f_INV1 0.2 1.2`): σ **+6.11 s⁻¹**, 9.88 Hz, ζ −0.098, R² 0.9999, SNR 99, trusted. Engine +2.84, 9.80 Hz. **Verdict UNSTABLE, as predicted.** The 1.5–3.0 s window of the prediction fits the bounded oscillation (σ ≈ 0, 7.4 Hz) and is not used.
- **BT-2** (`m5 eig … f_INV1 1.0 3.0`): σ **+0.59 s⁻¹**, 9.11 Hz, ζ −0.010, R² 0.999998, SNR 661, trusted; the same σ on 1.2–3.0 s and before the step (0.1–0.95 s, +0.59). Engine −2.16, 8.90 Hz. **Verdict UNSTABLE, predicted STABLE: mismatch.** The step was not needed: the mode grows from the start-up through the whole run.
- **Pattern:** the PSIM σ sits about **+3.0 s⁻¹** above the engine at both points (+3.27, +2.75); the frequency agrees within 0.2 Hz. A straight line through the two PSIM σ puts the PSIM crossing near k_X 0.40 against the engine 0.3205 (about +24 %, pass width ±4.0 %); estimate only, the bisection decides.
- **Direction:** the engine is optimistic here: PSIM needs the larger reactor. This is the case the D-135 grill flagged as dangerous for a design tool.
- **Indicators at the points:** r_τ 1.08 / 1.61, κ 3.32 / 4.52, ε_X 0.002, all below the D2-LR reference (4.20 / 8.30) at which layer 1 passed `mode`.
- **Next (D-138 protocol):** both ends UNSTABLE → widen the upper end ×1.5: BT-3 at k_X 0.5769 (`out/boundary/BT_km1_kx0p5769/params.txt`), engine σ −5.91 s⁻¹, 7.77 Hz, ζ 0.120. **Prediction: STABLE** (σ < −0.1 s⁻¹; a +3 s⁻¹ offset still leaves about −2.9). Same schematic and settings as BT-1.
- **Cause: open at this point (closed later: A1, §3 and D-149).** Candidates, none tested: (6) the time-step delay (2.5 µs; F2 showed it is real, but a 2.5 µs delay is 0.01° at 10 Hz); A1, the quasi-static network (PSIM integrates the reactor and line currents, the engine does not; the points sit at small reactor L); a sheet or schematic difference at these points.

### BT-2r — BT-2 rerun at 1.25 µs (`BT_km1_kx0p3846_dt1p25us`, diagnostic, no verdict; written 2026-12-07 before the run)

User request 2026-12-07 ("do the bt3 run and bt2 rerun too"). Tests candidate (6), the time-step delay, as the source of the +3 s⁻¹ offset of D-142. Same schematic and `params.txt` as BT-2 (copied into its own folder so the `.smv` stays apart), time step **1.25 µs**, print step **400** (0.5 ms), 3 s.

- **Reading rule (fixed now):** fit `m5 eig records/BT_km1_kx0p3846_M4a.mgrun.json CSV 1 f_INV1 1.0 3.0`, compare with BT-2 (+0.59 s⁻¹).
  - σ falls by about half the offset or more (to ≤ −0.9 s⁻¹, offset ≤ +1.3): the time step is the main cause; the frozen protocol's 2.5 µs is then too coarse at this axis and the bisection moves to 1.25 µs (needs a decision).
  - σ moves by less than 0.5 s⁻¹ (stays ≥ +0.1): the time step is not the cause; A1 (quasi-static network) or a build difference stays open.
  - In between: reported as partial.
- **Prediction:** σ moves by less than 0.5 s⁻¹. F2 showed the delay scales with Δt, but a 2.5 µs delay is 0.01° of phase at 9 Hz, too small for a 3 s⁻¹ shift.

### BT-3, BT-2r outcome (exports `out/results_boundary/BT_km1_kx0p5769.txt`, `…0p3846_dt1p25us.txt`, fitted 2026-12-07)

- **Feasibility:** both runs reach 3.0 s, every column finite. BT-2r is a separate run (own `.smv`, 12 min at 1.25 µs; the export differs from BT-2's from line 2).
- **BT-2r** (`m5 eig … f_INV1 1.0 3.0`): σ **+0.590 s⁻¹**, 9.11 Hz, R² 0.999998, SNR 664, trusted; 1.2–3.0 s +0.589, 0.1–0.95 s +0.593. BT-2 gave +0.59: σ moves by less than 0.001 s⁻¹. **Reading rule: the time step is not the cause**, as predicted. The bisection stays at 2.5 µs; the protocol's 1.25 µs rerun of the final bracket stays as planned.
- **BT-3** (`m5 eig … f_INV1 1.0 3.0`): σ **−4.42 s⁻¹**, 8.05 Hz, ζ 0.087, R² 0.999999, SNR 900, trusted; 1.0–2.5 s −4.42, 0.1–0.95 s −4.19. Engine −5.91, 7.77 Hz. **Verdict STABLE, as predicted.** Pre-step f_INV1 peak-to-peak 0.004 mHz (0.9–1.0 s).
- **Offset pattern:** PSIM σ − engine σ is +3.27, +2.75, +1.49 s⁻¹ at k_X 0.2564, 0.3846, 0.5769: the gap shrinks as the reactor grows, frequency within 0.3 Hz. This fits candidate A1 (the quasi-static network error grows as the network L gets small) better than a fixed build offset; not tested, no claim.
- **Bracket:** [0.3846, 0.5769] (UNSTABLE, STABLE). Layer-1 pass interval 0.3077–0.3333 (0.3205 ± 4.0 %): the PSIM boundary already lies above it, so **layer 1 at k_m 1 FAILS** whatever the bisection gives; the bisection only measures the shift. Linear interpolation between BT-2 and BT-3 puts σ = 0 near k_X 0.407 (+27 %); estimate only.
- **Next (D-138 halving, stop at (hi − lo)/mid ≤ 5 %):** BT-4 at the mid k_X 0.4808 (`out/boundary/BT_km1_kx0p4808`), engine σ −4.42 s⁻¹, 8.30 Hz. Run in parallel with BT-5 at k_X 0.4327 (`…0p4327`, engine σ −3.41 s⁻¹, 8.59 Hz), the next mid if BT-4 is STABLE; if BT-4 is UNSTABLE, BT-5 is dropped. About two further halvings after these reach 5 %.
  - **Prediction BT-4: STABLE** (σ near −2.3 s⁻¹ with the offset interpolated at +2.1).
  - **Prediction BT-5: STABLE** (σ near −1.0 s⁻¹ with the offset interpolated at +2.4).

### BT-4, BT-5 outcome (exports `out/results_boundary/BT_km1_kx0p4808.txt`, `…0p4327.txt`, fitted 2026-12-07)

- **Feasibility:** both reach 3.0 s, every column finite; pre-step f_INV1 peak-to-peak 0.024 and 0.083 mHz (0.9–1.0 s).
- **BT-4** k_X 0.4808 (`m5 eig … f_INV1 1.0 3.0`): σ **−2.30 s⁻¹**, 8.55 Hz, R² 0.999998, SNR 725, trusted; 1.2–3.0 s −2.22, 0.1–0.95 s −2.22. Engine −4.42. **Verdict STABLE, as predicted** (predicted σ near −2.3).
- **BT-5** k_X 0.4327: σ **−0.94 s⁻¹**, 8.82 Hz, R² 0.999998, SNR 638, trusted; 1.2–3.0 s −0.94, 0.1–0.95 s −0.94. Engine −3.41. **Verdict STABLE, as predicted** (predicted σ near −1.0).
- **Offset** PSIM − engine: +3.27, +2.75, +2.47, +2.11, +1.49 s⁻¹ at k_X 0.2564, 0.3846, 0.4327, 0.4808, 0.5769, falling steadily with k_X.
- **Bracket:** [0.3846, 0.4327], (hi − lo)/mid 11.8 % > 5 %: two more halvings. Linear interpolation of σ between BT-2 and BT-5 puts σ = 0 near k_X 0.403.
- **Next:** BT-6 at the mid k_X 0.40865 (`out/boundary/BT_km1_kx0p4087`, engine σ −2.82 s⁻¹, 8.75 Hz), in parallel with BT-7 at k_X 0.39663 (`…0p3966`, engine σ −2.50 s⁻¹, 8.82 Hz), the next mid if BT-6 is STABLE; if BT-6 is UNSTABLE, BT-7 is dropped and the next point is 0.42068. Either way the bracket then reaches 2.9–3.0 % and the bisection stops; the two final bracket ends are rerun once at 1.25 µs (D-135 K445).
  - **Prediction BT-6: STABLE**, σ near −0.2 s⁻¹ (offset interpolated +2.61). Close to the −0.1 deadband: MARGINAL is possible and counts as the boundary.
  - **Prediction BT-7: UNSTABLE**, σ near +0.2 s⁻¹ (offset interpolated +2.68). Close to the +0.1 deadband: MARGINAL is possible.

### BT-L2a, BT-L2b outcome (exports `out/results_boundary/BTL2_km1_kx0p1020.txt`, `…0p1530.txt`, fitted 2026-12-07)

- **Feasibility:** both reach 3.0 s, every column finite; run time about 2 h 10 min each (two in parallel). The one-cycle mean of f_INV1 grows from the 0.3 s aid release: peak-to-peak 0.30 → 14 → 332 mHz over 0.3–0.4, 0.8–0.9, 1.2–1.3 s (L2a); 0.10 → 1.5 → 11.5 mHz (L2b). First LIM at **1.28 s** (L2a) and **1.91 s** (L2b), so both points are out of scope for STABLE; the growth window ends at the first LIM (D-138).
- **Fit:** one-cycle mean (D-135 K444), 2.5 ms grid, matrix pencil, policy v3 layer 2; a scratch script calls `layer2_onecycle.one_cycle` and `m5.compare.eig`, since `m5 eig` itself does not filter.
  - **BT-L2a** k_X 0.102, 0.55–1.25 s: σ **+7.48 s⁻¹**, 9.02 Hz, R² 0.99990, SNR 103, trusted; 0.55–0.95 s +7.58. Engine with $L_c$ +0.93. **Verdict UNSTABLE, as predicted.**
  - **BT-L2b** k_X 0.153, 0.55–1.85 s: σ **+5.13 s⁻¹**, 8.86 Hz, R² 0.9992, SNR 35, trusted; 0.55–0.95 s +5.30, 1.05–1.85 s +5.13. Engine with $L_c$ −0.82. **Verdict UNSTABLE, predicted STABLE: mismatch.**
- **Offset** PSIM − engine with $L_c$: +6.55 and +5.95 s⁻¹, about twice the layer-1 offset at nearby k_X; frequency agrees within 0.2 Hz. Same direction as layer 1: the engine is optimistic.
- **Next (D-138):** both ends UNSTABLE → widen the upper end ×1.5: **BT-L2c** at k_X 0.2295 (`out/boundary/BTL2_km1_kx0p2295`), engine with $L_c$ σ −2.86 s⁻¹. Run in parallel with **BT-L2d** at k_X 0.34425 (`…0p3443`, engine with $L_c$ σ −4.99 s⁻¹), the second widening if BT-L2c is UNSTABLE; if BT-L2c is STABLE, BT-L2d is not used for the bracket. Cap 0.9 not reached. Layer-2 sheets, 1.25 µs, print 400, 3 s, as BT-L2a.
  - **Prediction BT-L2c: UNSTABLE**, σ near +2 s⁻¹ (offset shrinking with k_X as in layer 1, about +5 here).
  - **Prediction BT-L2d: STABLE**, σ near −1.5 s⁻¹ (offset about +3.5), below the layer-1 PSIM bracket [0.3846, 0.4327] as the predicted direction (layer-2 critical below layer 1) requires.

### BT-L2c, BT-L2d outcome (exports `out/results_boundary/BTL2_km1_kx0p2295.txt`, `…0p3443.txt`, fitted 2026-12-07)

- **Feasibility:** both reach 3.0 s, every column finite, about 2 h each (in parallel). LIM_INV1 = 1 only at the 0.5 ms start-up sample in both (as TS-01, `RESULTS_LAYER2.md` tier D, accepted there), none after; LIM_INV2 = 0 throughout. Fits on the one-cycle mean, same script as BT-L2a/b.
- **BT-L2c** k_X 0.2295: the mode grows from the step to the end (one-cycle peak-to-peak 0.23 → 1.6 → 4.3 mHz over 1.2–1.3, 2.0–2.1, 2.5–2.6 s), no LIM. 1.05–2.90 s: σ **+2.12 s⁻¹**, 8.55 Hz, R² 0.99999, SNR 260, trusted; 1.05–2.0 s +2.14. Engine with $L_c$ −2.86. **Verdict UNSTABLE, as predicted** (σ near +2).
- **BT-L2d** k_X 0.34425: the step response decays to the PWM ripple floor (detrended peak-to-peak 0.70 mHz at 1.05–1.30 s, then 0.02–0.04 mHz to the end, no growth). 1.05–2.90 s: σ **−0.99 s⁻¹**, 8.17 Hz, R² 0.99967, SNR 55, trusted; 1.10–2.90 s −1.14 (SNR 20); 1.05–2.50 s −0.80 (SNR 60). Windows starting at 1.2 s or later sit on the ripple floor and fail the trust rule. Engine with $L_c$ −4.99. **Verdict STABLE, as predicted** (σ near −1.5); the σ value rests on the first 0.25 s after the step.
- **Offset** PSIM − engine with $L_c$: +6.55, +5.95, +4.98, +4.00 s⁻¹ at k_X 0.102, 0.153, 0.2295, 0.34425: falling with k_X, as in layer 1, about 1.7–2.7 × the layer-1 offset.
- **Bracket:** [0.2295, 0.34425], (hi − lo)/mid 40 % > 10 %. The layer-2 PSIM boundary lies below the layer-1 PSIM bracket [0.3846, 0.4327], the predicted direction, but far above the engine-with-$L_c$ prediction [0.127, 0.128] (pass width ±34 %): **layer 2 at k_m 1 FAILS** the D-138 pass test whatever the halving gives (engine optimistic). Linear interpolation puts σ = 0 near k_X 0.308.
- **Next (D-138 halving, stop at 10 %):** BT-L2e at the mid k_X 0.286875 (`out/boundary/BTL2_km1_kx0p2869`, engine with $L_c$ σ −4.04 s⁻¹), in parallel with BT-L2f at k_X 0.315563 (`…0p3156`, engine with $L_c$ σ −4.54 s⁻¹), the next mid if BT-L2e is UNSTABLE; if BT-L2e is STABLE, BT-L2f is dropped and the next point is 0.258188. With BT-L2e UNSTABLE and BT-L2f either way the bracket reaches 9.5 % and the halving stops; the third case needs one more run.
  - **Prediction BT-L2e: UNSTABLE**, σ near +0.45 s⁻¹ (offset interpolated +4.5).
  - **Prediction BT-L2f: STABLE**, σ near −0.3 s⁻¹ (offset interpolated +4.25). Both near the ±0.1 deadband; MARGINAL is possible and counts as the boundary.

### BT-6, BT-7 outcome (exports `out/results_boundary/BT_km1_kx0p4087.txt`, `…0p3966.txt`, fitted 2026-12-07)

- **Feasibility:** both reach 3.0 s, every column finite.
- **BT-6** k_X 0.40865 (`m5 eig … f_INV1 1.0 3.0`): σ **−0.207 s⁻¹**, 8.96 Hz, R² 0.999997, SNR 603, trusted; 1.2–3.0 s −0.209, 0.1–0.95 s −0.205. Engine −2.82. **Verdict STABLE, as predicted** (σ near −0.2).
- **BT-7** k_X 0.39663: σ **+0.183 s⁻¹**, 9.04 Hz, R² 0.999997, SNR 598, trusted; 1.2–3.0 s +0.182, 0.1–0.95 s +0.185. Engine −2.50. **Verdict UNSTABLE, as predicted** (σ near +0.2). Both outside the ±0.1 deadband: no MARGINAL.
- **A1 out-of-sample check** (§3, `predictions/a1_diagnostic_v1_predictions.json`): A1A4 −0.206 / 8.965 Hz and +0.184 / 9.038 Hz against PSIM −0.207 / 8.96 and +0.183 / 9.04: |Δσ| ≤ 0.002 s⁻¹, |Δf| ≤ 0.003 Hz, inside the ±0.5 s⁻¹ band, verdicts equal. **Check met.** Per D-146 K486 this decides the formal attribution of the layer-1 shift to A1 (quasi-static network).
- **Bisection closed (D-138):** bracket [0.39663, 0.40865], (hi − lo)/mid 2.99 % ≤ 5 %. **PSIM critical k_X 0.4026** (bracket mid) against the predicted 0.3205 (bracket [0.320, 0.321]): shift **+25.6 %**, pass half-width ±4.0 % → **layer 1, k_m 1: FAIL** (engine optimistic; cause A1).
- **Next (D-135 K445):** the two final bracket ends rerun once at 1.25 µs, print 400, 3 s: `out/boundary/BT_km1_kx0p3966_dt1p25us`, `…0p4087_dt1p25us` (params and sheet copied unchanged). **Prediction:** σ moves by less than 0.01 s⁻¹ and both verdicts stay (BT-2r moved < 0.001 at 1.25 µs), so the critical k_X stays 0.4026.

### BT-6r, BT-7r outcome — final bracket ends at 1.25 µs (exports `out/results_boundary/BT_km1_kx0p4087_dt1p25us.txt`, `…0p3966_dt1p25us.txt`, fitted 2026-12-07)

- **Feasibility:** both reach 3.0 s, every column finite; separate runs (exports differ from BT-6 and BT-7).
- **BT-6r** k_X 0.40865: σ **−0.2068 s⁻¹**, 8.963 Hz, R² 0.999997, SNR 602, trusted (BT-6 −0.2066); 1.2–3.0 s −0.2088, 0.1–0.95 s −0.2055. **STABLE.**
- **BT-7r** k_X 0.39663: σ **+0.1829 s⁻¹**, 9.035 Hz, R² 0.999997, SNR 598, trusted (BT-7 +0.1830); 1.2–3.0 s +0.1817, 0.1–0.95 s +0.1851. **UNSTABLE.**
- **As predicted:** σ moves by at most 0.0003 s⁻¹, verdicts unchanged. The time step does not move the layer-1 result (D-135 K445 met); **PSIM critical k_X at k_m 1 stays 0.4026.**

### k_m 2 and k_m 4, layer 1 — start and widening points (written 2026-12-07 before any run)

User request 2026-12-07 ("Yes, make them"). Sheets made with `tools/boundary_prediction.py --point K_M K_X` (layer 1, same schematic and settings as BT-1: 2.5 µs, 3 s, print 200). Two predictions per point, both fixed now: the frozen engine value (`predictions/boundary_v1.json`, D-138) and the A1A4 value of the offline A1 diagnostic (`tools/a1_network_dynamics.py`, D-146), which matched BT-6 and BT-7 within 0.002 s⁻¹.

| Run | k_m | k_X | Role (D-138) | Engine σ, f | A1A4 σ, f | Predicted PSIM verdict |
|---|---|---|---|---|---|---|
| BT2-1 | 2 | 0.3428 | 0.8 × critical | +3.49, 12.45 | +10.0, 12.61 (fsolve warned: value rough) | UNSTABLE |
| BT2-2 | 2 | 0.5142 | 1.2 × critical | −2.47, 11.20 | +2.69, 11.59 | UNSTABLE (engine says STABLE) |
| BT2-3 | 2 | 0.7713 | first widening ×1.5 | −6.43, 9.71 | −3.36, 10.12 | STABLE |
| BT4-1 | 4 | 0.4236 | 0.8 × critical | +4.15, 16.12 | +17.1, 16.33 | UNSTABLE |
| BT4-2 | 4 | 0.6354 | 1.2 × critical | −2.77, 14.47 | +7.47, 15.12 | UNSTABLE (engine says STABLE) |
| BT4-3 | 4 | 0.9000 | first widening, capped (0.9531 > k_x_cap 0.9) | −6.47, 12.81 | +0.07, 13.52 | MARGINAL (σ within ±0.1) |

- **Folders:** `out/boundary/BT_km2_kx0p3428`, `…km2_kx0p5142`, `…km2_kx0p7713`, `…km4_kx0p4236`, `…km4_kx0p6354`, `…km4_kx0p9000` (a `BT_km2_kx0p9000` sheet also exists for a second k_m 2 widening; not needed if BT2-3 is STABLE).
- **Run order:** the widening points are run together with the start points (six runs in parallel) to save a round trip; each is used only if the protocol reaches it.
- **Expected outcome:** k_m 2: PSIM boundary in [0.5142, 0.7713], A1A4 crossing about 0.66 (linear between the two A1A4 values), against the predicted 0.4285: shift about +50 %, FAIL. k_m 4: PSIM boundary at or above the cap; a MARGINAL or UNSTABLE BT4-3 reports "critical k_X at or above the cap 0.9" (D-138), FAIL. The engine's optimism grows with k_m (quasi-static error larger at the faster droop modes, 12–16 Hz).
- **Risk:** the A1A4 values at k_m 2 and 4 are outside the range where the diagnostic was checked (k_m 1, 6–10 Hz); BT2-1 had a solver warning. The engine verdicts stay the frozen D-138 reference.

### k_m 2 start and widening outcome (exports `out/results_boundary/BT_km2_kx0p3428.txt`, `…0p5142`, `…0p7713`, `…0p9000`, fitted 2026-12-07)

- **Feasibility:** all four reach 3.0 s, every column finite. BT2-1 grows from the start-up and saturates into a bounded oscillation from about 0.9 s (8.3 Hz peak-to-peak, as BT-1), so its window is the clear growth 0.1–0.6 s (prediction's fallback, as BT-1).

| Run | k_X | Window | PSIM σ, f (R², SNR) | Engine σ | A1A4 σ (written before) | Verdict |
|---|---|---|---|---|---|---|
| BT2-1 | 0.3428 | 0.1–0.6 s | +10.01, 12.61 (0.999998, 653) | +3.49 | +10.0 | UNSTABLE, as predicted |
| BT2-2 | 0.5142 | 1.0–3.0 s | +2.69, 11.59 (0.99998, 228) | −2.47 | +2.69 | UNSTABLE, as predicted by A1A4; engine predicted STABLE: mismatch |
| BT2-3 | 0.7713 | 1.0–3.0 s | −3.43, 10.14 (0.999999, 1249) | −6.43 | −3.36 | STABLE, as predicted |
| BT2-spare | 0.9000 | 1.0–3.0 s | −5.22, 9.52 (1.0, 1544) | −7.42 | −5.04 | STABLE (not needed by the protocol; run by the user) |

- Other windows agree within 0.07 s⁻¹ (BT2-1 0.2–0.7 s +9.97; BT2-2 1.2–3.0 s +2.69, 0.1–0.95 s +2.70; BT2-3 1.0–2.5 s −3.43, 0.1–0.95 s −3.36; spare 1.0–2.0 s −5.23).
- **A1A4 out of its checked range:** within 0.07 s⁻¹ at three points and 0.18 at 0.9; the engine is 3.0–6.2 s⁻¹ off. The A1 attribution holds at k_m 2 as well.
- **Bracket:** [0.5142, 0.7713], 40 %, above the predicted 0.4285 ± 3.4 %: **layer 1 at k_m 2 FAILS** whatever the halving gives.
- **Next (D-138 halving to 5 %, four steps):** the A1A4 values at the candidate mids (written now, before any run) give the expected path, so the four mids run in parallel:

| Run | k_X | Step | Engine σ | A1A4 σ, f | Predicted |
|---|---|---|---|---|---|
| BT2-4 | 0.64275 | mid of [0.5142, 0.7713] | −4.91 | −0.91, 10.82 | STABLE |
| BT2-5 | 0.578475 | mid of [0.5142, 0.64275] | −3.84 | +0.72, 11.20 | UNSTABLE |
| BT2-6 | 0.610613 | mid of [0.578475, 0.64275] | −4.41 | −0.13, 11.01 | STABLE (near the −0.1 deadband; MARGINAL possible) |
| BT2-7 | 0.594544 | mid of [0.578475, 0.610613] | −4.13 | +0.28, 11.11 | UNSTABLE |

  Folders `out/boundary/BT_km2_kx0p6428`, `…0p5785`, `…0p6106`, `…0p5945` (spare `…0p6267`, A1A4 −0.53, for a deviating path; not needed, never run, sheet removed 2026-12-07). Each run counts only if the halving reaches it; a verdict off the expected path drops the later points and a new mid is made. Expected end: bracket [0.5945, 0.6106] (2.7 %), **PSIM critical k_X about 0.603, shift about +41 %**.

### k_m 4 start and widening outcome (exports `out/results_boundary/BT_km4_kx0p4236.txt`, `…0p6354`, `…0p9000`, fitted 2026-12-07)

- **Feasibility:** all three reach 3.0 s, every column finite. BT4-1 grows from the start-up and saturates into a bounded oscillation from about 0.5 s; BT4-2 grows from the start-up and saturates from about 1.25 s. Their windows are the clear growth before saturation (prediction's fallback, as BT-1 and BT2-1). BT4-3 stays at the 1–2 mHz peak-to-peak level after the step.

| Run | k_X | Window | PSIM σ, f (R², SNR) | Engine σ | A1A4 σ (written before) | Verdict |
|---|---|---|---|---|---|---|
| BT4-1 | 0.4236 | 0.1–0.4 s | +17.17, 16.34 (0.99999, 352) | +4.15 | +17.1 | UNSTABLE, as predicted |
| BT4-2 | 0.6354 | 0.1–0.95 s | +7.47, 15.11 (0.99996, 167) | −2.77 | +7.47 | UNSTABLE, as predicted by A1A4; engine predicted STABLE: mismatch |
| BT4-3 | 0.9000 | 1.0–3.0 s | +0.072, 13.52 (1.0, 1606) | −6.47 | +0.07 | MARGINAL, as predicted |

- Other windows: BT4-2 0.3–0.9 s +7.47, 15.11; BT4-3 1.0–2.0 s +0.071 and 0.1–0.95 s +0.071, both 13.52 Hz. BT4-1 windows reaching into the saturation (0.1–0.6 s, 0.2–0.7 s) fit the limit cycle, not the mode, and are not used. BT4-2 over 1.0–3.0 s fits the saturated cycle (σ 0.005, 10.6 Hz, order 29) and is not used.
- **A1A4 out of its checked range:** within 0.07 s⁻¹ and 0.01 Hz at all three points; the engine is 6.5–13 s⁻¹ off. The A1 attribution holds at k_m 4 as well.
- **Bisection closed (D-138):** start ends both UNSTABLE, so the upper side was widened once to the cap (0.9531 > k_x_cap 0.9); the cap point is MARGINAL, which counts as the boundary. **PSIM critical k_X at the cap, 0.9** (σ slightly positive, so the true crossing is at or just above it), against the predicted 0.5295 (bracket [0.529, 0.530]): shift **≥ +70 %**, pass half-width ±2.9 % → **layer 1, k_m 4: FAIL** (engine optimistic; cause A1). No halving runs are needed at k_m 4.
- **Next (D-135 K445, user request 2026-12-07):** the cap point reruns once at 1.25 µs, print 400, 3 s: `out/boundary/BT_km4_kx0p9000_dt1p25us` (params and sheet copied unchanged). **Prediction (written before the run):** σ moves by less than 0.01 s⁻¹ (k_m 1 and k_m 2 reruns moved < 0.001) and stays in the ±0.1 deadband (BT4-3 +0.072), so BT4-3r is MARGINAL and the k_m 4 result (critical k_X at the cap 0.9, FAIL) stands. A move above +0.1 would make it UNSTABLE: then "critical k_X above the cap" (D-138), still FAIL.

### k_m 2 halving outcome (exports `out/results_boundary/BT_km2_kx0p6428.txt`, `…0p5785`, `…0p6106`, `…0p5945`, fitted 2026-12-07)

- **Feasibility:** all four reach 3.0 s, every column finite, no saturation; windows from the step to the end (1.0–3.0 s).

| Run | k_X | PSIM σ, f (R², SNR) | Engine σ | A1A4 σ (written before) | Verdict |
|---|---|---|---|---|---|
| BT2-4 | 0.64275 | −0.911, 10.82 (0.999999, 998) | −4.91 | −0.91 | STABLE, as predicted |
| BT2-5 | 0.578475 | +0.720, 11.20 (0.999999, 1247) | −3.84 | +0.72 | UNSTABLE, as predicted by A1A4; engine predicted STABLE: mismatch |
| BT2-6 | 0.610613 | −0.134, 11.01 (0.999999, 944) | −4.41 | −0.13 | STABLE (just outside the −0.1 deadband), as predicted |
| BT2-7 | 0.594544 | +0.283, 11.10 (0.999999, 950) | −4.13 | +0.28 | UNSTABLE, as predicted by A1A4; engine predicted STABLE: mismatch |

- Other windows agree within 0.002 s⁻¹ (BT2-4 and BT2-6 1.0–2.5 s; BT2-5 and BT2-7 1.2–3.0 s).
- **A1A4:** within 0.004 s⁻¹ and 0.01 Hz at all four points; every point ran on the expected path, so all four count.
- **Bisection closed (D-138):** bracket [0.594544, 0.610613], (hi − lo)/mid 2.67 % ≤ 5 %. **PSIM critical k_X 0.6026** (bracket mid) against the predicted 0.4285 (bracket [0.428, 0.429]): shift **+40.6 %**, pass half-width ±3.4 % → **layer 1, k_m 2: FAIL** (engine optimistic; cause A1).
- **Next (D-135 K445):** the two final bracket ends rerun once at 1.25 µs, print 400, 3 s: `out/boundary/BT_km2_kx0p5945_dt1p25us`, `…0p6106_dt1p25us` (params and sheet copied unchanged; user request 2026-12-07). **Prediction (written before the runs):** σ moves by less than 0.01 s⁻¹ and both verdicts stay (BT-6r/7r moved < 0.001 at k_m 1), so the critical k_X stays 0.6026. BT2-6r (−0.134) is the closer one to the −0.1 deadband: a move of +0.034 would make it MARGINAL, which counts as the boundary: critical k_X 0.6106 (+1.3 %), the k_m 2 verdict unchanged (FAIL).

### BT2-6r, BT2-7r outcome — k_m 2 final bracket ends at 1.25 µs (exports `out/results_boundary/BT_km2_kx0p6106_dt1p25us.txt`, `…0p5945_dt1p25us.txt`, fitted 2026-12-07)

- Both reach 3.0 s, 6000 samples, every column finite.
- **BT2-6r** k_X 0.610613: σ **−0.1337 s⁻¹**, 11.007 Hz, R² 0.999999, SNR 940, trusted (BT2-6 −0.1338); 1.2–3.0 s −0.1352, 0.1–0.95 s −0.1331. **STABLE.**
- **BT2-7r** k_X 0.594544: σ **+0.2825 s⁻¹**, 11.102 Hz, R² 0.999999, SNR 956, trusted (BT2-7 +0.2825); 1.2–3.0 s +0.2820, 0.1–0.95 s +0.2842. **UNSTABLE.**
- As predicted: σ moved by less than 0.0002 s⁻¹, both verdicts stay. **Final k_m 2 bracket [0.594544, 0.610613] unchanged; PSIM critical k_X 0.6026, +40.6 %, FAIL.**

### BT-L2e, BT-L2f outcome (exports `out/results_boundary/BTL2_km1_kx0p2869.txt`, `…0p3156.txt`, fitted 2026-12-07)

- **Feasibility:** both reach 3.0 s, every column finite. LIM_INV1 = LIM_INV2 = 0 throughout, the start-up sample included. Fits on the one-cycle mean, same script as BT-L2a–d (now `diagnostics/boundary_l2_fit.py`).
- **BT-L2e** k_X 0.286875: the mode grows slowly from the step to the end (one-cycle peak-to-peak 0.14 → 0.17 → 0.18 mHz at 1.5, 2.0, 2.5 s; about four times the PWM ripple floor seen at BT-L2d/f). 1.05–2.90 s: σ **+0.229 s⁻¹**, 8.29 Hz, R² 0.99964, SNR 52, trusted. Every other trusted window positive: 1.05–2.0 s +0.200, 1.05–1.5 s +0.161, 1.05–2.5 s +0.279, 1.1–2.9 s +0.256, 1.2–2.9 s +0.256, 1.5–2.9 s +0.282. Engine with $L_c$ −4.04. **Verdict UNSTABLE, as predicted** (σ near +0.45).
- **BT-L2f** k_X 0.315563: the step response decays to the ripple floor (one-cycle peak-to-peak 0.17 mHz at 0.9–1.0 s, 0.057 at 1.2–1.3 s, then 0.03–0.04 mHz to the end, the pre-step level). 1.05–2.90 s: σ **−0.517 s⁻¹**, 8.28 Hz, R² 0.99961, SNR 51, trusted. Trusted windows −0.29 to −1.75 (1.05–1.5 s −0.291, 1.05–2.0 s −1.746, 1.05–2.5 s −0.780, 1.1–2.9 s −0.468), all below −0.1; windows from 1.2 s on sit on the floor and fail the trust rule. Engine with $L_c$ −4.54. **Verdict STABLE, as predicted** (σ near −0.3). As at BT-L2d, the σ value rests on the first 0.2–0.3 s after the step and is not resolved better than the sign.
- **Offset** PSIM − engine with $L_c$: +4.27 and +4.02 s⁻¹, on the falling trend of BT-L2a–d (+6.55, +5.95, +4.98, +4.00).
- **Bisection closed (D-138):** bracket [0.286875, 0.315563], (hi − lo)/mid 9.52 % ≤ 10 %. **Layer-2 PSIM critical k_X 0.3012** (bracket mid) against the engine-with-$L_c$ prediction 0.1275 (bracket [0.127, 0.128]): shift **+136 %**, pass half-width ±34 % → **layer 2, k_m 1: FAIL** (engine optimistic). The layer-2 boundary lies below the layer-1 one (0.4026), the predicted direction of $L_c$.

### BT4-3r outcome — k_m 4 cap point at 1.25 µs (export `out/results_boundary/BT_km4_kx0p9000_dt1p25us.txt`, fitted 2026-12-07)

- Reaches 3.0 s, 6000 samples, every column finite.
- k_X 0.9: σ **+0.0718 s⁻¹**, 13.519 Hz, R² 1.0, SNR 1574, trusted (BT4-3 +0.0718); 1.0–2.0 s +0.0707, 1.2–3.0 s +0.0722, 0.1–0.95 s +0.0709. **MARGINAL**, as predicted (Δσ < 0.0001). The k_m 4 result stands: critical k_X at the cap 0.9, FAIL.

### BT-L2NLC — layer 2 without $L_c$ at the layer-2 boundary (`BTL2NLC_km1_kx0p3156`, written 2026-12-07 before the run)

Plan step 6 (D-138 `layer_2_scope`, triggered by D-156: layer-2 shift +136 % against ±34 %). One run, SM-01-NLC pattern (RESULTS_LAYER2 tier C), at the STABLE end of the layer-2 bracket.

- **Question.** Is the gap between the layer-2 boundary (0.3012) and the layer-1 boundary (0.4026) the $L_c$ effect, with everything else in layer 2 (inner loops, PWM, delay) behaving as layer 1?
- **PSIM:** Save As the `BTL2_km1_kx0p3156` schematic into `out/boundary/BTL2NLC_km1_kx0p3156/`; replace the two inverter subcircuits with `INV_L2_NLC` / `INV2_L2_NLC` (`out/layer2/d1_M1/`: `rlc`+`lc` removed per phase, $C_f$ node wired to the terminal); `.FILE` → the new folder's `params.txt` (copied unchanged from `BTL2_km1_kx0p3156`; `lc_h_`/`rlc_ohm_` stay, unused). 1.25 µs, print 400, 3 s. Export `out/results_boundary/BTL2NLC_km1_kx0p3156.txt`.
- **Records:** `records/BTL2NLC_km1_kx0p3156_*` are copies of the layer-1 point `BT_km1_kx0p3156` (engine without $L_c$, D-139 tool).
- **Values at k_X 0.315563, k_m 1:** with $L_c$ (BT-L2f) PSIM σ −0.517 s⁻¹, 8.28 Hz, STABLE. Without $L_c$: engine M4a +0.18 s⁻¹, 9.38 Hz; A1A4 +3.29 s⁻¹, 9.53 Hz; layer-1 PSIM interpolated between BT-1 and BT-2 about +3.3.
- **Prediction: UNSTABLE**, σ near +3.3 s⁻¹, f near 9.5 Hz (A1A4). Fit on the one-cycle mean with `diagnostics/boundary_l2_fit.py`, window from the step to the first LIM (growth of about ×700 over 2 s may reach the limiter before 3 s).
- **Reading rule (fixed now):** "$L_c$ accounts for the layer-2 shift" if σ is within the layer-2 mode band of A1A4 (|Δσ| ≤ 1.5 + 0.3 · 3.29 = 2.49 s⁻¹) and f within 0.6 + 0.09 · 9.53 = 1.46 Hz, i.e. σ in [+0.80, +5.78]. σ below +0.80 (still near zero or negative) means a second layer-2 effect besides $L_c$ moves the boundary. Diagnostic, no verdict on the D-138 pass test.

### BT-L2NLC outcome (export `out/results_boundary/BTL2NLC_km1_kx0p3156.txt`, fitted 2026-12-08)

- **Feasibility:** reaches 3.0 s, every column finite. No LIM before 1.4345 s; from then the limiter engages repeatedly (3132 LIM samples), so every fit ends at 1.38 s (first LIM − 0.05 s). Fits on the one-cycle mean with `diagnostics/boundary_l2_fit.py`.
- The mode grows from the droop release at 0.3 s, before the step (one-cycle peak-to-peak 0.36 mHz at 0.5 s, 9.0 at 0.9 s, 98 at 1.2 s). 1.05–1.38 s: σ **+7.62 s⁻¹**, 9.574 Hz, R² 0.99999, SNR 287, trusted; 0.55–0.95 s +7.76, 0.4–0.9 s +7.75, 0.6–1.2 s +7.48, 1.0–1.38 s +7.63, all 9.57–9.59 Hz. **UNSTABLE, as predicted.**
- **Against the reading rule:** f within band (9.57 against A1A4 9.53, |Δf| 0.05 ≤ 1.46 Hz), but σ +7.6 is above the band [+0.80, +5.78] around A1A4 (+3.29). So $L_c$ alone does not account for the layer-2 shift. The rule named only the low side (σ < +0.80); a value above the band means the same thing the other way: a second layer-2 effect besides $L_c$, here destabilizing.
- **Reading.** At k_X 0.3156: layer 1 / A1A4 about +3.3; layer 2 without $L_c$ +7.6; layer 2 with $L_c$ (BT-L2f) −0.52. $L_c$ stabilizes by about 8.1 s⁻¹; the rest of layer 2 (inner loops, PWM delay, $C_f$) destabilizes by about 4.3 s⁻¹ against layer 1. The layer-2 boundary (0.301) is the net of two opposing effects, the first larger. The same structure shows on D2-AB (RESULTS_LAYER2 tier A/C): with $L_c$ +13.5, without +30.9, engine +25.3, i.e. without $L_c$ layer 2 is 5.6 s⁻¹ more unstable than the engine there as well.
- Diagnostic, no verdict on the D-138 pass test (layer 2 at k_m 1 stays FAIL, D-156).

## 2. Verdicts

| Point | Layer | k_m | k_X | Predicted | PSIM σ (s⁻¹), f (Hz) | Verdict |
|---|---|---|---|---|---|---|
| BT-1 | 1 | 1 | 0.2564 | UNSTABLE (+2.84, 9.80) | +6.11, 9.88 (0.2–1.2 s) | UNSTABLE, as predicted |
| BT-2 | 1 | 1 | 0.3846 | STABLE (−2.16, 8.90) | +0.59, 9.11 (1.0–3.0 s) | UNSTABLE, mismatch |
| BT-3 | 1 | 1 | 0.5769 | STABLE (−5.91, 7.77) | −4.42, 8.05 (1.0–3.0 s) | STABLE, as predicted |
| BT-2r | 1 (1.25 µs) | 1 | 0.3846 | σ moves < 0.5 | +0.59, 9.11 (1.0–3.0 s) | diagnostic: time step not the cause |
| BT-4 | 1 | 1 | 0.4808 | STABLE (−4.42, 8.30) | −2.30, 8.55 (1.0–3.0 s) | STABLE, as predicted |
| BT-5 | 1 | 1 | 0.4327 | STABLE (−3.41, 8.59) | −0.94, 8.82 (1.0–3.0 s) | STABLE, as predicted |
| BT-6 | 1 | 1 | 0.40865 | STABLE (engine −2.82, 8.75; PSIM σ near −0.2; A1 diagnostic −0.21, 8.97, §3) | −0.207, 8.96 (1.0–3.0 s) | STABLE, as predicted; A1 check met |
| BT-7 | 1 | 1 | 0.39663 | UNSTABLE (engine −2.50, 8.82; PSIM σ near +0.2; A1 diagnostic +0.18, 9.04, §3) | +0.183, 9.04 (1.0–3.0 s) | UNSTABLE, as predicted; A1 check met |
| BT-6r | 1 (1.25 µs) | 1 | 0.40865 | STABLE, σ within 0.01 of BT-6 | −0.207, 8.96 (1.0–3.0 s) | STABLE, as predicted (Δσ 0.0003) |
| BT-7r | 1 (1.25 µs) | 1 | 0.39663 | UNSTABLE, σ within 0.01 of BT-7 | +0.183, 9.04 (1.0–3.0 s) | UNSTABLE, as predicted (Δσ 0.0001) |
| BT2-1 | 1 | 2 | 0.3428 | UNSTABLE (engine +3.49; A1A4 +10.0) | +10.01, 12.61 (0.1–0.6 s) | UNSTABLE, as predicted |
| BT2-2 | 1 | 2 | 0.5142 | engine STABLE (−2.47); A1A4 UNSTABLE (+2.69) | +2.69, 11.59 (1.0–3.0 s) | UNSTABLE, engine mismatch |
| BT2-3 | 1 | 2 | 0.7713 | STABLE (engine −6.43; A1A4 −3.36) | −3.43, 10.14 (1.0–3.0 s) | STABLE, as predicted |
| BT2-spare | 1 | 2 | 0.9000 | STABLE (engine −7.42; A1A4 −5.04) | −5.22, 9.52 (1.0–3.0 s) | STABLE (not needed by the protocol) |
| BT2-4 | 1 | 2 | 0.64275 | STABLE (engine −4.91; A1A4 −0.91) | −0.911, 10.82 (1.0–3.0 s) | STABLE, as predicted |
| BT2-5 | 1 | 2 | 0.578475 | engine STABLE (−3.84); A1A4 UNSTABLE (+0.72) | +0.720, 11.20 (1.0–3.0 s) | UNSTABLE, engine mismatch |
| BT2-6 | 1 | 2 | 0.610613 | STABLE (engine −4.41; A1A4 −0.13) | −0.134, 11.01 (1.0–3.0 s) | STABLE, as predicted |
| BT2-7 | 1 | 2 | 0.594544 | engine STABLE (−4.13); A1A4 UNSTABLE (+0.28) | +0.283, 11.10 (1.0–3.0 s) | UNSTABLE, engine mismatch |
| BT4-1 | 1 | 4 | 0.4236 | UNSTABLE (engine +4.15; A1A4 +17.1) | +17.17, 16.34 (0.1–0.4 s) | UNSTABLE, as predicted |
| BT4-2 | 1 | 4 | 0.6354 | engine STABLE (−2.77); A1A4 UNSTABLE (+7.47) | +7.47, 15.11 (0.1–0.95 s) | UNSTABLE, engine mismatch |
| BT4-3 | 1 | 4 | 0.9000 | engine STABLE (−6.47); A1A4 MARGINAL (+0.07) | +0.072, 13.52 (1.0–3.0 s) | MARGINAL, engine mismatch |
| BT2-7r | 1 (1.25 µs) | 2 | 0.594544 | UNSTABLE, σ within 0.01 of BT2-7 (+0.283) | +0.283, 11.10 (1.0–3.0 s) | UNSTABLE, as predicted (Δσ < 0.0001) |
| BT2-6r | 1 (1.25 µs) | 2 | 0.610613 | STABLE, σ within 0.01 of BT2-6 (−0.134) | −0.134, 11.01 (1.0–3.0 s) | STABLE, as predicted (Δσ 0.0001) |
| BT4-3r | 1 (1.25 µs) | 4 | 0.9000 | MARGINAL, σ within 0.01 of BT4-3 (+0.072) | +0.072, 13.52 (1.0–3.0 s) | MARGINAL, as predicted (Δσ < 0.0001) |
| BT-L2a | 2 | 1 | 0.102 | UNSTABLE (+0.93, engine with $L_c$) | +7.48, 9.02 (0.55–1.25 s, to first LIM) | UNSTABLE, as predicted |
| BT-L2b | 2 | 1 | 0.153 | STABLE (−0.82, engine with $L_c$) | +5.13, 8.86 (0.55–1.85 s, to first LIM) | UNSTABLE, mismatch |
| BT-L2c | 2 | 1 | 0.2295 | UNSTABLE (engine with $L_c$ −2.86; PSIM σ near +2) | +2.12, 8.55 (1.05–2.90 s, no LIM) | UNSTABLE, as predicted |
| BT-L2d | 2 | 1 | 0.34425 | STABLE (engine with $L_c$ −4.99; PSIM σ near −1.5) | −0.99, 8.17 (1.05–2.90 s; LIM only at the start-up sample) | STABLE, as predicted |
| BT-L2e | 2 | 1 | 0.286875 | UNSTABLE (engine with $L_c$ −4.04; PSIM σ near +0.45) | +0.229, 8.29 (1.05–2.90 s, no LIM) | UNSTABLE, as predicted |
| BT-L2f | 2 | 1 | 0.315563 | STABLE (engine with $L_c$ −4.54; PSIM σ near −0.3) | −0.517, 8.28 (1.05–2.90 s, no LIM) | STABLE, as predicted |
| BT-L2NLC | 2 (no $L_c$) | 1 | 0.315563 | UNSTABLE, σ near +3.3 (A1A4), band [+0.80, +5.78] | +7.62, 9.57 (1.05–1.38 s, to first LIM) | UNSTABLE, as predicted; σ above the band: a second layer-2 effect besides $L_c$ (diagnostic) |

## 3. Cause of the layer-1 shift: offline A1 diagnostic (D-146)

**Question.** Is the layer-1 shift (PSIM critical k_X near 0.40 against the engine's 0.3205) caused by line-inductor dynamics (A1, with A4 as PSIM builds it)?

**Method.** `tools/a1_network_dynamics.py`, test-only (engine, M4a and app unchanged; dynamic network stays out of the model's scope). The engine's droop loop and constant-PQ load with RL line and reactor currents as dq states (Pogaku et al. 2007 [26]); series branches through a bus with no load and no inverter are merged (exact). Variants: QS (quasi-static, reproduces M4a to 1e-5 on all eight snapshots), A1 (L = X/ω at the operating point, steady state equals M1), A1A4 (L = X/ω_nom fixed, as PSIM; deciding), A1A4_C100 (aid capacitor doubled). The A1 variants carry PSIM's declared load-bus aid exactly as built (50 µF + 1 Ω per phase at B2, steady RC current cancelled at ω_INV1); without it a constant-PQ load behind pure inductors diverges, in the model and in PSIM. That amendment was committed before any droop-mode value was read (`a24f00a`).

**Reading rule.** Frozen before the run in `predictions/a1_diagnostic_v1.json` (`0d5fb8e`): attributed if |σ_A1A4 − σ_PSIM| ≤ 0.5 s⁻¹ and |Δf| ≤ 0.5 Hz at all six in-sample points with the critical k_X inside the PSIM bracket; partly attributed if the gap is at most half the engine's at every point; otherwise not attributed.

| Point | k_X | PSIM σ, f | Engine σ (frozen file) | A1A4 σ, f | A1A4 − PSIM |
|---|---|---|---|---|---|
| nominal D2-LR | 1.0 | −8.51, 6.29 | −9.18 (M4b fit; M4a eigenvalue −8.64) | −7.96, 6.30 | 0.55 |
| BT-1 | 0.2564 | +6.11, 9.88 | +2.84 | +6.14, 9.88 | 0.03 |
| BT-2 | 0.3846 | +0.59, 9.11 | −2.16 | +0.59, 9.11 | 0.00 |
| BT-5 | 0.4327 | −0.94, 8.82 | −3.41 | −0.94, 8.82 | 0.00 |
| BT-4 | 0.4808 | −2.30, 8.55 | −4.42 | −2.22, 8.54 | 0.08 |
| BT-3 | 0.5769 | −4.42, 8.05 | −5.91 | −4.19, 8.01 | 0.23 |

A1A4 crosses σ = 0 between k_X 0.3966 (+0.18) and 0.4087 (−0.21), about 0.402, inside the PSIM bracket [0.3846, 0.4327]. A1 alone gives the same values within 0.03 s⁻¹ (A4 is negligible here); A1A4_C100 equals A1A4 (the aid does not move the mode). Results `parametric/a1_diagnostic.json`.

**Verdict under the frozen in-sample rule: NOT ATTRIBUTED** (superseded by the out-of-sample check below). Only the nominal point fails: 0.55 against the 0.5 band, and against 0.34 for "partly". Every boundary point is within 0.23 s⁻¹ and 0.04 Hz.

**Disclosed, found after the run (no effect on the verdict).** At the nominal point the engine's own M4b fit (−9.18) differs from its own M4a eigenvalue (−8.64) by 0.54 s⁻¹: fitting the well-damped ring-down (ζ ≈ 0.21) shifts σ by about −0.5. The rule compared a PSIM fit with a diagnostic eigenvalue; with the same fit bias the nominal diagnostic value would be about −8.50 against −8.51. This is a post-hoc reading, reported as such.

**Out-of-sample check (pre-registered, `predictions/a1_diagnostic_v1_predictions.json`, `7e4c7ca`).** BT-6 k_X 0.40865: σ −0.21 s⁻¹, 8.97 Hz, STABLE; BT-7 k_X 0.39663: σ +0.18 s⁻¹, 9.04 Hz, UNSTABLE; band ±0.5 s⁻¹. These decide the formal attribution to A1 (user decision 2026-12-07). **Outcome (D-149 K495): met.** PSIM BT-6 −0.207 s⁻¹, 8.96 Hz; BT-7 +0.183 s⁻¹, 9.04 Hz; |Δσ| ≤ 0.002, |Δf| ≤ 0.003 Hz. The layer-1 shift is formally attributed to A1. The verdict above stays as recorded for the in-sample rule; the thesis reports both. A1A4 later also matched every k_m 2 and k_m 4 point written before its run (D-152–D-154) and the calibration case CAL_km2 (RESULTS_CALIBRATION §2).

**Link to WP-1.** The engine's quasi-static error is 2.6–3.3 s⁻¹ at the boundary points against 0.7 at nominal, where r_τ falls to 1.08–1.61: supporting evidence for the r_τ threshold; the threshold itself still comes from the six WP-1 runs.
