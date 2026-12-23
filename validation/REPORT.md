# Offline validation report (WP 1.6.6)

Deliverable of work package 1.6.6 (Doc 10 §4, Doc 13 §8): the offline M5 validation of the calculation engine against PSIM, reported per case with **no aggregate score** (manuscript 3.8 [41]). Compiled 2026-12-08 on branch `tahap-1.7`. It adds no result: every number is copied from the results files named in each section, which win on any difference. It is the source for Bab 4 (map: `.scratch/writing/structure.md` part B) and for the evidence package (WP 1.7.5).

Engine 0.5.0 (`mgengine`), PSIM 9.1.4.400. Policy v2 for layer 1 (sha256 `4455808075cf3857d8f0e7e0a68dbfbc742fad715fb303040d54a3d9d0d38764`, D-123), policy v3 for layer 2 (v2 plus the NRMSE resolution floor, D-133; KONFLIK with manuscript Eq. 4.25, Doc 14 D23, accepted by the supervisor D-135 K443). Error causes (1)–(6) as recorded before testing (Doc 13 §9).

## 1. Verification and validation levels (manuscript Tabel 3.4)

| Level | What | Outcome | Source |
|---|---|---|---|
| 1 Analytical oracle | Hand checks (D2 sharing, D-63 K124; M1 droop-law hand check on D2-AB (`d2`): 49.89088 Hz, 16.3680 kW, 10.9120 kW, P1/P2 = 1.5, REAL 0.5.0 RunRecord 80736ea1, 2026-12-09; replaces the pre-catalogue D-64 value 49.87736 Hz) and sanity tests (monotonicity against load, conjugate eigenvalue pairs, D-129) | PASS; engine tests 61 pass | `engine/tests/` |
| 2 Literature cases | [20] Abdelaziz 2013 six-bus, [45] Bayat 2022 seven-bus, [22] Hameed 2019 33-bus | 3 of 3 pass (§2) | D-130, `engine/tests/test_literature.py` |
| 3 PSIM layer 1 (averaged) | Eleven cases of Doc 13 §5 on six designs | 20 case–design verdicts: 17 PASS, 1 reported only, 2 FAIL (§3) | `RESULTS_LAYER1.md` |
| 4 PSIM layer 2 (switching) | Tiered subset A–D (D-128) | Per case (§4) | `RESULTS_LAYER2.md` |
| Boundary test | Held-out prediction of the critical reactor k_X × droop k_m on D2-LR | 4 of 4 FAIL, engine optimistic, cause A1 (§5) | `RESULTS_BOUNDARY.md` |
| Indicator calibration (WP-1) | Six layer-1 cases spreading r_τ and κ | 2 PASS, 4 FAIL; no threshold (§6) | `RESULTS_CALIBRATION.md` |

## 2. Level 2: literature cases

| Case | Buses | Largest voltage error | Paper's own agreement | Pass rule | Verdict |
|---|---|---|---|---|---|
| [20] Abdelaziz 2013 | 6 | 0.00008 p.u., 0.0092° (vs power flow) | 0.0005 p.u., 0.0037° | 10 × own agreement | PASS |
| [45] Bayat 2022, Case 1 | 7 | 0.00005 p.u., 0.00007° | — | 10 × last printed digit | PASS |
| [22] Hameed 2019, Test 3 | 33 | 0.00006 p.u., 0.0009° | 0.0001 p.u., 0.0006° | 10 × own agreement | PASS |

Disclosed: the pass rule was set after a first look at [45] (K413); on [22] the 500 kVA base and zero nominal DG powers were inferred from Table IV, not printed (K414); on [20] n_q acts on the peak value (K411).

## 3. Level 3: PSIM layer 1

Runs 2026-12-06 at 10 µs (retests at 2.5 and 1.25 µs as noted). Per-case table with every quantity: `RESULTS_LAYER1.md` §1.

| Case | D1 | D2-LR | D2-AB | D2-LF | D2S | D2H |
|---|---|---|---|---|---|---|
| SS-01 | PASS | | | | | |
| SS-02 | | PASS | reported only (D-123) | FAIL, F1 | | |
| SS-03 | | | | | PASS | |
| SS-04 | | | | | | PASS |
| SM-01 | | PASS | PASS | | | |
| SM-02 | | PASS | PASS | | | |
| DR-01 | | PASS after F2 retest | PASS | | | |
| DR-02 | | PASS after F4 check | PASS | | | |
| TS-01 | | PASS | PASS | | | |
| TS-02 | | PASS | FAIL, F3 | | | |
| TS-03 | | PASS | PASS | | | |

Numerical aids (B2 capacitor with its current cancelled, 1 Ω series, thyristor breaker) are declared; the aid steady-effect check passed on all six reruns, so every case stays layer 1 (D-121, `RESULTS_LAYER1.md` §2). Closing check `python -m m5.verify_layer1`: 35/35 verdicts reproduced; archive `archive_layer1.json` (D-132).

## 4. Level 4: PSIM layer 2

Time step 1.25 µs; series compared from 0.55 s (decided after the first DR-01 result, D-134 K437, disclosed). Details: `RESULTS_LAYER2.md`.

| Tier | Case | Outcome |
|---|---|---|
| A | SS-02 D2-LR | PASS (27 rows) |
| A | SM-01 D2-AB | FAIL, cause (4) $L_c$: σ +13.54 s⁻¹, 9.54 Hz against M4a +25.31 s⁻¹, 11.30 Hz; still unstable |
| B | DR-01 D2-LR | f, P, Q, I and settling PASS; V NRMSE and V nadir/peak FAIL, cause (3) PWM ripple |
| C | SM-01 D2-LR | `mode` FAIL, cause (3) |
| C | SM-01-NLC D2-AB | Diagnostic, no verdict: without $L_c$ σ +30.88 s⁻¹, back inside the M4a band |
| D | TS-01 D2-LR | PASS: class CRITERIA_VIOLATED in both, every series NRMSE passes |

One-cycle-mean diagnostic (D-135 K441, decided after the raw result): D2-LR `mode` passes on DR-01 and SM-01; the raw verdicts above stand.

## 5. Boundary test (held out, predicted before every run)

Frozen prediction `predictions/boundary_v1.json` (D-138); boundary points never used for calibration (`tests/test_boundary_holdout.py`, D-161a held-out check). Details: `RESULTS_BOUNDARY.md` §0–§3.

| Layer | k_m | Engine critical k_X | PSIM critical k_X | Shift | Pass width | Verdict |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.3205 | 0.4026 | +25.6 % | ±4.0 % | FAIL |
| 1 | 2 | 0.4285 | 0.6026 | +40.6 % | ±3.4 % | FAIL |
| 1 | 4 | 0.5295 | 0.9, MARGINAL at the cap | ≥ +70 % | ±2.9 % | FAIL |
| 2 | 1 | 0.1275 (with $L_c$) | 0.3012 | +136 % | ±34 % | FAIL |

- The engine is optimistic in every case: it calls points STABLE that PSIM shows UNSTABLE.
- Cause A1 (quasi-static network). In-sample rule: not attributed (0.55 against a 0.5 s⁻¹ band; fit bias disclosed as post-hoc). Pre-registered out-of-sample check BT-6/BT-7 met (D-149); the offline A1A4 model then matched every k_m 2 and k_m 4 bracket point within 0.07 s⁻¹, predicted before the runs.
- Time step ruled out: every layer-1 bracket end moves σ by at most 0.0003 s⁻¹ at 1.25 µs (D-150, D-155, D-157).
- Layer 2 without $L_c$ (D-163): $L_c$ stabilizes by about 8.1 s⁻¹, the rest of layer 2 destabilizes by about 4.3 s⁻¹; the layer-2 boundary is the net of both.

## 6. Indicator calibration (WP-1)

Six layer-1 SM-01 cases on D2-LR (D-159). Details: `RESULTS_CALIBRATION.md`.

| Case | Change against D2-LR | r_τ | κ | Verdict |
|---|---|---|---|---|
| CAL_tau0p01 | τ_p = τ_q = 0.01 s | 20.98 | 18.83 | FAIL (fit-limited) |
| CAL_tau0p02 | τ_p = τ_q = 0.02 s | 10.49 | 13.26 | FAIL (gap +2.8 s⁻¹ to A1A4 unexplained, time step ruled out, D-161b) |
| CAL_tau0p10 | τ_p = τ_q = 0.10 s | 2.10 | 5.81 | PASS |
| CAL_kR2 | cable R × 2 | 4.20 | 7.45 | FAIL |
| CAL_kR8 | cable R × 8 | 4.20 | 3.61 | PASS |
| CAL_km2 | P–f droop × 2 | 4.20 | 11.63 | FAIL |

Neither r_τ nor κ alone separates PASS from FAIL (D2-LR κ 8.30 PASS, CAL_kR2 κ 7.45 FAIL): **no validity threshold follows**, and the app keeps "validity not yet calibrated". r_in: 0.00796, validated at this one value in layer 2 (rule set after the data, disclosed).

## 7. Findings and attribution

No finding is attributed to cause (5) engine defect, except the unexplained CAL_tau0p02 gap, which is reported as cause (5) by default (Doc 13 §9).

| Finding | Case | Cause | Reading |
|---|---|---|---|
| F1 | SS-02 D2-LF | growth of the predicted mode | The engine predicts the instability that stops PSIM holding the point (eig PASS) |
| F2 | DR-01/02 D2-LR at 10 µs | (6) PSIM time-step delay | Steady errors halve at half the step (ρ ≈ 0.50, Eq. 4.26); DR-01 passes at 2.5 µs |
| F3 | TS-02 D2-AB | initial state at the trip | Limit of comparing an unstable design in the time domain; final state matches |
| F4 | DR-02 D2-LR at 2.5 µs | (6) as F2 | Passes at 1.25 µs as predicted |
| Layer 2 $L_c$ | SM-01 D2-AB | (4) A2 | $L_c$ halves the growth rate; the design verdict (unstable) is unchanged |
| Layer 2 ripple | DR-01, SM-01 D2-LR | (3) measurement chain | Switching harmonics on instantaneous V; fundamental agrees |
| Boundary | k_X × k_m, D2-LR | (2) A1 | Engine optimistic near weakly damped boundaries |

## 8. Changes against the manuscript

| Manuscript | Done instead | Record |
|---|---|---|
| D2 with 70/45 kVA inverters | Catalogue designs D2-AB, D2-LR, D2-LF (75/50 kVA, N2XY 4×16) | D-116, D-118 – D-120, Doc 14 D19 |
| Tabel 4.14 policy v1 | Policy v2 (layer 1), v3 (layer 2) | D-123, D-133, Doc 14 D23 |
| Every case on both layers | Layer 2 tiered subset | D-128 |
| Comparison from t = 0 | From 0.5 ms (layer 1), 0.55 s (layer 2) | D-131 K415, D-134 K437 |
| (none) | Declared numerical aids | D-121 |
| (none) | Boundary test and A1 diagnostic (test-only offline model) | D-136 – D-158, Doc 14 D24 |

## 9. Limitations

1. PSIM is a comparator, not ground truth; an error common to the engine and the matched model cannot be seen (manuscript 3.8 [49]). Layer 1 shares A2–A6 with the engine.
2. A1: near weakly damped stability boundaries the engine is optimistic in σ, by 1.5–13 s⁻¹ against layer 1 (growing with k_m) and 4.0–6.6 s⁻¹ against layer 2; a design near its limit needs margin. Deep in the unstable region (D2-AB) the error has the other sign.
3. No threshold on r_τ or κ from six cases.
4. Layer 2 is a subset; PWM ripple and $L_c$ put V and some `mode` rows outside the band.
5. Post-hoc readings, each disclosed: the level-2 pass rule, the layer-2 0.55 s start, the one-cycle mean, the A1 fit-bias note.
6. The boundary test covers one design (D2-LR), one axis family, layer 2 at k_m 1 only; k_m 4 closed at the cap, so its shift is a lower bound.
7. PSIM runs were made by hand in the GUI; parallel layer-2 runs accepted without a solo byte-identity check.
8. Exact reproduction (equal `result_hash`) holds on the same machine only. On a second platform (Linux, GitHub Codespace, 2026-12-10) 233 of 563 records are REPRODUCED and 330 DIFFER in floating-point digits; no Status, status code or class changes (§10).

## 10. Reproducibility and evidence

- 563 cited REAL records gzipped in `evidence/` (manifest `evidence/manifest.json`), all REPRODUCED on replay (`docs/regression/2026-12-07/replay_evidence_563.json`, D-160).
- Cross-machine replay 2026-12-10 (`docs/regression/2026-12-10/`): clean environment on the same laptop 563 of 563 REPRODUCED; Linux 233 REPRODUCED, 330 DIFFER. Largest absolute difference on Linux: M1 1.4e-14, M2 2.8e-14, M4a 3.4e-12, M3b 3.0e-8, M4b 1.1e-4 for runs that stay stable; unstable M4b trajectories diverge (up to 35 in the payload unit) with the same transient class.
- 935 archived records replayed, all REPRODUCED under the limit they were made with (D-145).
- Figure and table data: `figdata/`, regenerated by `python tools/validation_figdata.py` (byte-identical on 2026-12-08).
- Not tracked, back up by hand: `out/results*/`, `out/layer1/`, `out/layer2/`, `out/boundary/`, `out/calibration/`, `records/`.
