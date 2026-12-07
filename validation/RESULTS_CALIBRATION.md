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

## 2. Verdicts

| Case | Mode (PSIM vs engine) | Series | Verdict |
|---|---|---|---|
| CAL_tau0p01 | pending | pending | pending |
| CAL_tau0p02 | pending | pending | pending |
| CAL_tau0p10 | pending | pending | pending |
| CAL_kR2 | pending | pending | pending |
| CAL_kR8 | pending | pending | pending |
| CAL_km2 | pending | pending | pending |

## 3. r_in (layer 2, 2026-12-07)

- **τ_in** of the layer-2 inner loop: 0.398 ms = 1/(2π · 400 Hz), the voltage-loop bandwidth (Doc 13 §7, `tau_in_s_*` in every layer-2 sheet). Engine M4a on D2-LR with that τ_in (record `dd23c4b6…`, REAL 0.5.0): **r_in = 0.00796** (τ_in / τ_pq, τ_pq 0.05 s).
- **Evidence at that value:** the layer-2 D2-LR ring-down mode agrees with the engine under the one-cycle mean (`RESULTS_LAYER2.md` §2b): SM-01 PSIM σ −9.39 s⁻¹, 6.20 Hz, ζ 0.234 against −7.87, 6.14, 0.200; DR-01 −7.20, 5.81, 0.193 against −7.88, 6.14, 0.200; both inside the layer-2 band.
- **Reading:** r_in is validated at one value, 0.008. A range needs other inner-loop bandwidths in layer 2, which would change the cited Pogaku design (Doc 13 §7); not planned. The CAL_tau cases change τ_pq in layer 1 only (no inner loop), so they do not move r_in evidence.
- **Disclosure:** the §2b comparison was run as a diagnostic (no verdict) and the one-cycle mean was declared for layer-2 `mode` afterwards (D-135 K444). The r_in evidence therefore rests on a rule fixed after the data were seen; the thesis says so.
