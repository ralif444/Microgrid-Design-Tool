# WP-1 indicator calibration cases (manuscript 3.10.4, layer 1)

Six layer-1 SM-01 cases on D2-LR beside the eleven Doc 13 §5 cases. They spread the indicators r_τ and κ (Eq. 4.23) so the PSIM agreement can be read against them. Made by `python tools/boundary_prediction.py --calib` (records `records/CAL_*`, sheets `out/calibration/CAL_*/`; D-141). The boundary points (`predictions/boundary_v1.json`) are held out (D-138).

## 1. Predictions (written 2026-12-07, before any run)

Common: the layer-1 `d2-lr_SM-01` schematic (averaged inverter), its `.FILE` pointed at the case's `params.txt`; 2.5 µs, print step 200, 3 s (D-135). Comparison: `python -m m5 mode records/<case>_SM-01.mgrun.json CSV 1` and `series` as for SM-01 D2-LR, policy v2 layer 1. r_in is not evaluated in layer 1 (no τ_in; it comes from layer 2, §3).

| Case | Change against D2-LR | Engine mode σ (s⁻¹), f (Hz), ζ | r_τ | κ | ε_X |
|---|---|---|---|---|---|
| CAL_tau0p01 | τ_p = τ_q = 0.01 s | −48.09, 12.07, 0.536 | 20.98 | 18.83 | 0.0022 |
| CAL_tau0p02 | τ_p = τ_q = 0.02 s | −23.27, 9.35, 0.368 | 10.49 | 13.26 | 0.0022 |
| CAL_tau0p10 | τ_p = τ_q = 0.10 s | −3.98, 4.37, 0.144 | 2.10 | 5.81 | 0.0022 |
| CAL_kR2 | cable R (LN1, LN2) × 2, reactors fixed | −6.46, 5.56, 0.182 | 4.20 | 7.45 | 0.0022 |
| CAL_kR8 | cable R × 8, reactors fixed | −4.71, 2.63, 0.274 | 4.20 | 3.61 | 0.0022 |
| CAL_km2 | P–f droop of both inverters × 2 | −7.95, 8.73, 0.144 | 4.20 | 11.63 | 0.0044 |

Reference: D2-LR itself has r_τ 4.20 and passes `mode` in layer 1 (SM-01, DR-01).

- **Expected direction.** r_τ is the reactor time constant over τ_p (LR1: L/R ≈ 0.21 s), so A1 (quasi-static network) holds worse as r_τ grows. CAL_tau0p10 and CAL_kR8 lie at or below the D2-LR reference values on both indicators: predicted PASS. CAL_kR2 and CAL_km2 keep r_τ at 4.20 but raise κ to 7.4 / 11.6: predicted PASS, the margin unknown. CAL_tau0p02 and CAL_tau0p01 push both indicators 2.5–5 × past the reference: the first failures are expected there, CAL_tau0p01 first. Where the limit falls is what the cases measure; no threshold is predicted.
- M4b classes all six RECOVERED_STABLE; the limiter is not modelled in layer 1.

### 1b. A1 diagnostic predictions (addendum written 2026-12-07, before any run)

The predictions above were written before the boundary test. The boundary test then showed that the offline A1A4 model (`tools/a1_network_dynamics.py`, D-146; RESULTS_BOUNDARY §3) reproduces PSIM layer 1 within 0.07 s⁻¹ at boundary points and within 0.55 s⁻¹ at nominal D2-LR. Its values for the six cases, fixed now beside the §1 predictions (which stay as written), with the §6 layer-1 mode check (Eq. 13.5: |Δσ| ≤ 0.5 + 0.1|σ|, |Δf| ≤ 0.2 + 0.03 f, |Δζ| ≤ 0.03) applied to A1A4 as the stand-in for PSIM:

| Case | Engine σ, f, ζ | A1A4 σ, f, ζ | Δσ (tol) | Δf (tol) | Δζ | Predicted mode verdict |
|---|---|---|---|---|---|---|
| CAL_tau0p01 | −48.09, 12.07, 0.536 | −48.02, 12.64, 0.517 | +0.07 (5.30) | +0.57 (0.58) | −0.019 | PASS, f at the edge |
| CAL_tau0p02 | −23.27, 9.35, 0.368 | −22.61, 9.70, 0.348 | +0.66 (2.76) | +0.35 (0.49) | −0.020 | PASS |
| CAL_tau0p10 | −3.98, 4.37, 0.144 | −3.49, 4.44, 0.124 | +0.49 (0.85) | +0.07 (0.33) | −0.020 | PASS |
| CAL_kR2 | −6.46, 5.56, 0.182 | −5.33, 5.68, 0.148 | +1.13 (1.03) | +0.12 (0.37) | −0.034 | FAIL, at the edge (σ and ζ 0.1 / 0.004 over) |
| CAL_kR8 | −4.71, 2.63, 0.274 | −4.48, 2.64, 0.261 | +0.23 (0.95) | +0.01 (0.28) | −0.013 | PASS |
| CAL_km2 | −7.95, 8.73, 0.144 | −5.97, 9.06, 0.104 | +1.98 (1.10) | +0.33 (0.47) | −0.040 | FAIL |

- **Where A1A4 and §1 differ.** §1 expected the τ cases to fail first (r_τ high). A1A4 says the short-τ droop modes are so well damped that the relative tolerance (0.1|σ|) absorbs the network error: they pass. The failures it predicts come where the error is large against a lightly damped mode: k_m 2 (κ 11.6) and, at the edge, k_R 2. This matches the boundary test, where the engine error grew with k_m.
- **Reading rule.** The verdicts are those of `m5 mode` under policy v2; A1A4 is only the prediction. A case counts as "A1A4 confirmed" if the PSIM σ is within 0.5 s⁻¹ and f within 0.2 Hz of A1A4.
- **Risks.** CAL_kR2 sits within A1A4's own error (0.55 s⁻¹ at nominal D2-LR) of the tolerance edge: either verdict is possible. CAL_tau0p01: A1A4 has a second mode at σ −33.8 (absent in the engine) less damped than the droop mode; the fit may pick it, and with decay rates of 34–48 s⁻¹ the step response is gone within about 0.15 s, so the fit may fail the trust rule (then: undetermined, window cut once, as D-138).
- **Exports:** `out/results_calibration/<case>.txt`.

## 2. Verdicts (exports `out/results_calibration/<case>.txt`, fitted 2026-12-07)

All six reach 3.0 s, 6000 samples, every column finite. Verdict = `m5 mode` on f_INV1 (1.0–3.0 s, engine M4b fit against PSIM fit, policy v2 layer 1), as SM-01 D2-LR in `RESULTS_LAYER1.md`; `series` is reported (§2a).

| Case | r_τ | κ | Engine (M4b fit) σ, f, ζ | PSIM σ, f, ζ (R², SNR) | Checks σ / f / ζ | Verdict | §1 | A1A4 (§1b) |
|---|---|---|---|---|---|---|---|---|
| CAL_tau0p01 | 20.98 | 18.83 | −44.14, 11.55, 0.520 | −54.78, 13.10, 0.554 (0.999999, 872) | ✗ / ✗ / ✗ | FAIL (fit window-sensitive, see below) | FAIL ✓ | PASS ✗ |
| CAL_tau0p02 | 10.49 | 13.26 | −23.90, 9.06, 0.387 | −17.46, 10.87, 0.248 (0.999997, 577) | ✗ / ✗ / ✗ | FAIL | FAIL ✓ | PASS ✗ |
| CAL_tau0p10 | 2.10 | 5.81 | −4.12, 4.39, 0.148 | −3.61, 4.45, 0.128 (1.0, 3247) | ✓ / ✓ / ✓ | PASS | PASS ✓ | PASS ✓ |
| CAL_kR2 | 4.20 | 7.45 | −7.09, 5.59, 0.198 | −5.84, 5.71, 0.161 (0.999999, 878) | ✗ / ✓ / ✗ | FAIL | PASS ✗ | FAIL (edge) ✓ |
| CAL_kR8 | 4.20 | 3.61 | −4.74, 2.60, 0.279 | −4.51, 2.61, 0.265 (0.999999, 1322) | ✓ / ✓ / ✓ | PASS | PASS ✓ | PASS ✓ |
| CAL_km2 | 4.20 | 11.63 | −8.24, 8.77, 0.148 | −6.21, 9.09, 0.108 (1.0, 1768) | ✗ / ✓ / ✗ | FAIL | PASS ✗ | FAIL ✓ |

Count: **2 PASS, 4 FAIL**. In every FAIL the engine is more damped than PSIM except CAL_tau0p01 (PSIM more damped, a fit effect). Reference D2-LR (r_τ 4.20, κ 8.30) PASS.

- **Predictions.** §1 and §1b each got 4 of 6 right, on different cases. §1 caught the two τ failures and missed k_R 2 and k_m 2; A1A4 caught k_R 2 and k_m 2 and missed the τ cases.
- **A1A4 value check** (PSIM within 0.5 s⁻¹ and 0.2 Hz of A1A4): met at CAL_tau0p10 (Δσ 0.12), CAL_kR8 (0.03) and CAL_km2 (0.24, Δf 0.02); just missed at CAL_kR2 (Δσ 0.52, Δf 0.03); not met at the τ cases. Where the droop mode is slow (σ −3.5 to −6), the A1 network dynamics explain the engine–PSIM gap, as in the boundary test.
- **CAL_tau0p01, fit sensitivity.** The mode lasts about 0.1 s (σ ≈ −50, ζ ≈ 0.5, barely one cycle). The PSIM fit (order 5) moves with the window start: 1.0–1.3/1.5/2.0 s give −60.5, 13.41 Hz; 1.002–1.4 s gives −47.6, 12.65 Hz, equal to A1A4 (−48.02, 12.64) and within the band of M4a (−48.09, 12.07). The verdict stays FAIL under the fixed window; the mode is not resolved well enough for a sharp claim either way.
- **CAL_tau0p02, a real gap.** The fit is stable over every window (1.0–1.3 to 1.0–2.0 s and 1.002–1.4 s: −19.7 to −19.8, 10.45–10.67 Hz). Against A1A4 (−22.61, 9.70) the gap is about +2.8 s⁻¹ and +0.8 Hz: A1 alone does not explain it. Cause open: the 1.25 µs rerun (§2b) rules out the time step; reported as cause (5), unexplained.
- **Indicators.** Neither r_τ nor κ alone separates PASS from FAIL: r_τ 4.20 occurs in two PASS (CAL_kR8, D2-LR) and two FAIL cases; κ 8.30 (D2-LR) passes while κ 7.45 (CAL_kR2) fails. What separates them is the size of the A1 error against the mode tolerance 0.5 + 0.1|σ|: the tolerance is tight on lightly damped slow modes. No validity threshold on r_τ or κ follows from these six cases.

### 2b. CAL_tau0p02r — rerun at 1.25 µs (`CAL_tau0p02_dt1p25us`, diagnostic, no verdict; written 2026-12-08 before the run)

User request 2026-12-08 (test the CAL_tau0p02 gap if it is quick). Tests cause (6), the PSIM time step, as the source of the +2.8 s⁻¹ gap to A1A4.

- **PSIM:** Save As the `CAL_tau0p02` schematic into `out/calibration/CAL_tau0p02_dt1p25us/` (the folder holds a copy of the unchanged `params.txt` and `sheet.json`); point `.FILE` at the new `params.txt`. Set the time step to **1.25 µs** and the print step to **400** (0.5 ms), with 3 s. Export to `out/results_calibration/CAL_tau0p02_dt1p25us.txt`.
- **Quantity:** `m5 eig records/CAL_tau0p02_M4a.mgrun.json CSV 1 f_INV1 1.0 2.0` (order 4). At 2.5 µs it gives σ −19.77 s⁻¹, 10.45 Hz, stable over every window from 1.0–1.3 to 1.0–3.0. The `mode` command (order 3) gives −17.46 s⁻¹ on the same data; it is reported beside it.
- **Prediction: unchanged**, |Δσ| < 0.05 s⁻¹. Every earlier 1.25 µs rerun moved σ by ≤ 0.0003 s⁻¹ (BT-2r, BT-6r/7r, BT2-6r/7r, BT4-3r). The gap to A1A4 (−22.61 s⁻¹) should stay at about +2.8.
- **Reading rule (fixed now):**
  - σ moves toward A1A4 by ≥ 1.4 s⁻¹ (half the gap): the time step is the main cause.
  - σ moves by < 0.5 s⁻¹: the time step is not the cause. The gap is reported as unexplained, cause (5) under Doc 13 §9.
  - In between: partial.
  - The `mode` verdict of §2 stays FAIL either way.

**Outcome** (export `out/results_calibration/CAL_tau0p02_dt1p25us.txt`, fitted 2026-12-08):
- **`eig`, 1.0–2.0 s:** σ −19.765 s⁻¹, 10.449 Hz, ζ 0.288 (R² 0.9999978, SNR 675), against −19.773, 10.445, 0.289 at 2.5 µs. So Δσ is +0.008 s⁻¹, away from A1A4, and Δf is +0.004 Hz. The 1.0–1.3, 1.0–1.5 and 1.0–3.0 windows move by ≤ 0.03 s⁻¹.
- **`mode`:** −17.466 s⁻¹, 10.869 Hz, FAIL, against −17.459 at 2.5 µs.
- **As predicted (|Δσ| < 0.05).** The time step is not the cause.
- **Gap to A1A4:** stays at +2.84 s⁻¹ and +0.75 Hz. It is reported as unexplained, cause (5) under Doc 13 §9.
- **Fit note:** the order-3 `mode` fit and the order-4 `eig` fit differ by 2.3 s⁻¹ on the same data, at both time steps. That spread is the same size as the gap, so the gap rests on the fit as well as on the model.

### 2a. Series (reported, no verdict)

Every settling and nadir/peak check passes in all six. NRMSE fails only on Q_INV1/2 and V_INV1T/2T (0.047–0.082) and, in CAL_tau0p02, f (0.064): the F2/F4 pattern of `RESULTS_LAYER1.md` §3 (small step excursion in the Eq. 13.6 denominator plus the PSIM time-step offset, cause (6); DR-02 D2-LR passed only at 1.25 µs). Not retested here. The base SM-01 D2-LR at 10 µs had Q_INV1 0.151, V_INV1T 0.254.

| Case | f_INV1 | P_INV1 | Q_INV1 | Q_INV2 | V_B2 | V_INV1T | V_INV2T | I_LN1 |
|---|---|---|---|---|---|---|---|---|
| CAL_tau0p01 | 0.046 | 0.018 | 0.020 | 0.021 | 0.014 | 0.072 | 0.069 | 0.019 |
| CAL_tau0p02 | 0.064 | 0.019 | 0.020 | 0.020 | 0.024 | 0.082 | 0.066 | 0.023 |
| CAL_tau0p10 | 0.026 | 0.044 | 0.069 | 0.059 | 0.045 | 0.062 | 0.058 | 0.042 |
| CAL_kR2 | 0.032 | 0.037 | 0.074 | 0.057 | 0.029 | 0.066 | 0.057 | 0.033 |
| CAL_kR8 | 0.027 | 0.031 | 0.078 | 0.059 | 0.029 | 0.076 | 0.051 | 0.029 |
| CAL_km2 | 0.032 | 0.038 | 0.062 | 0.047 | 0.029 | 0.063 | 0.057 | 0.035 |

## 3. r_in (layer 2, 2026-12-07)

- **τ_in** of the layer-2 inner loop: 0.398 ms = 1/(2π · 400 Hz), the voltage-loop bandwidth (Doc 13 §7, `tau_in_s_*` in every layer-2 sheet). Engine M4a on D2-LR with that τ_in (record `dd23c4b6…`, REAL 0.5.0): **r_in = 0.00796** (τ_in / τ_pq, τ_pq 0.05 s).
- **Evidence at that value:** the layer-2 D2-LR ring-down mode agrees with the engine under the one-cycle mean (`RESULTS_LAYER2.md` §2b): SM-01 PSIM σ −9.39 s⁻¹, 6.20 Hz, ζ 0.234 against −7.87, 6.14, 0.200; DR-01 −7.20, 5.81, 0.193 against −7.88, 6.14, 0.200; both inside the layer-2 band.
- **Reading:** r_in is validated at one value, 0.008. A range needs other inner-loop bandwidths in layer 2, which would change the cited Pogaku design (Doc 13 §7); not planned. The CAL_tau cases change τ_pq in layer 1 only (no inner loop), so they do not move r_in evidence.
- **Disclosure:** the §2b comparison was run as a diagnostic (no verdict) and the one-cycle mean was declared for layer-2 `mode` afterwards (D-135 K444). The r_in evidence therefore rests on a rule fixed after the data were seen; the thesis says so.
