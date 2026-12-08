# M5 layer-2 results (PSIM switching model)

Basis: Doc 13 (layer-2 subset §5, D-128; tolerance policy v3 (= v2 layer-2 column plus the NRMSE resolution floor, D-133; sha256 `35ae6d31…0093076b`) §6; parameters and decisions §7, D-122; causes §9; aids §10). Engine 0.5.0 records in `validation/records`, case folders `validation/out/layer2/<case>` (`layer2_hash` `be08c043…9b3b4e79`), PSIM 9.1.4.400 exports in `validation/out/results_layer2` (not tracked; per-run log `runlog.txt` there). Time step 1.25 µs, print step 400 (0.5 ms); no t = 0 row in the export (D-131 K415). Policy v3 sha256 `35ae6d316fef3d8cf7d595a01ea5738d19cef7125403455cdbb36bd10093076b` (locked 2026-12-06 before any layer-2 export was opened; its steady, mode and settling rows are v2's, so the bands below are unchanged).

## 1. Predictions (written 2026-12-06, before any layer-2 run)

Engine values from the records; bands are the policy v2 layer-2 column, |a − p| ≤ ε_abs + ε_rel |p| (Eq. 13.5), so a band in the table is evaluated at the engine value and is approximate. A prediction is not a pass rule: the verdict is `python -m m5 … 2` under the frozen policy.

Common to every run:

- **Start-up aids inactive in the compared windows** (Doc 13 §10): load gate `u_on` 0.1 s, denominator `+1`, droop freeze until `u_rel` 0.3 s, 50 µF + 1 Ω at B2 with its RC current cancelled.
- **Time-step residual** about 1/8 of layer 1 at 10 µs (Doc 13 §10): D2-LR Q_INV1 about +6 VAR, Q_INV2 about +4 VAR (layer 1: +50.4, +33.9).
- **Export aliasing** +0.13 % on P and v_od (0.5 ms = 4 carrier periods, Doc 13 §10): about +21 W on P_INV1, +14 W on P_INV2.
- **The remaining steady difference is A2** ($L_c$, $C_f$, inner loops, PWM): what layer 2 measures. Build check D2LR_L2 0.55–0.6 s (`PSIM_STEP3_MODEL_BUILD.md` §13.6): f +0.00003 Hz, P +16/+10 W, Q +24/+1 VAR, V B1–B3 −0.47 V, V INV1T +0.03 V.
- **Limiter** (`predictions/limiter_v1.json`, Doc 13 §7 decision 3): D2-LR never engages (SM-01 peak 26.0/17.1 A, DR-01 27.0/17.8 A against 147.6/98.4 A). D2-AB engages only through the growing oscillation. An engagement on D2-LR after the 0.3 s release is an anomaly.

### Tier A — SS-02, D2-LR (`d2-lr_M1`, 1.5 s, no disturbance: `t_dist` 2.5 > `t_end`)

`m5 steady records/d2-lr_M1.mgrun.json CSV 2`, steady window = last 0.5 s (1.0–1.5 s; the release kick decays as e^{−8.6 t}, about 0.2 % left at 1.0 s).

| Quantity | Engine | Layer-2 band | Expected PSIM − engine |
|---|---|---|---|
| f_sys, f_INV1, f_INV2 | 49.8909 Hz | ±0.015 Hz | ≈ 0 |
| P_INV1 / P_INV2 | 16 372 / 10 915 W | ±276 / ±194 W | +16 / +10 W plus aliasing |
| Q_INV1 / Q_INV2 | 6 471 / 4 656 VAR | ±254 / ±200 VAR | +24 / +1 VAR plus residual |
| V_B1 / V_B2 / V_B3 | 434.77 / 433.05 / 434.37 V | ±2.6 V | −0.47 V |
| V_INV1T / V_INV2T | 436.20 / 435.90 V | ±2.6 V | +0.03 V (INV1T) |
| I_LN1 = I_LR1 / I_LN2 = I_LR2 | 23.30 / 15.72 A | ±0.50 / ±0.39 A | small |
| share_INV1 / share_INV2 | 60.0 / 40.0 % | ±0.9 points | ≈ 0 |
| loss_total | 117.2 W | ±22 W | small |

Prediction: **PASS on every row**; LIM_INV1 = LIM_INV2 = 0 from the release on.

### Tier A — SM-01, D2-AB (`d2_SM-01`, run to 1.5 s, fit window cut at the first LIM = 1 or 10 % exit)

`m5 eig records/d2_M4a.mgrun.json CSV 2 P_INV1 T_FROM T_TO` and the same on `f_INV1` (as layer 1). M4a dominant eigenvalue +25.31 ± j71.02 s⁻¹ (11.30 Hz, ζ −0.336).

- **Expected:** equilibrium held while the droop is frozen (to 0.3 s); the mode grows from the release, not from t = 0 as in layer 1 (`PSIM_STEP3_MODEL_BUILD.md` §13.5), so the 1 s step lands on an already diverged network, as in layer 1. Growth ends at the first LIM = 1 (engine first crossing after the step: 1.330 s INV2; here earlier, because the growth starts at 0.3 s). T_FROM once the oscillation stands clear of the release kick, T_TO before the first LIM = 1 or 10 % V/f exit: both read from the export and logged before the fit.
- **Pass region** (Eq. 13.5 on the mode, layer 2): σ 18.3–38.3 s⁻¹, f 9.8–13.1 Hz, ζ −0.43 to −0.25; trust R² ≥ 0.99, SNR ≥ 10.
- **Direction of the A2 effect:** $L_c$ adds coupling impedance, so layer 2 may damp D2-AB more than the engine (D-122 decision 1, cause (4)). Magnitude not predicted. If the run comes out damped or stable, tier C SM-01-NLC is built.
- **Fallback** if the trust rule fails: class UNSTABLE vs UNSTABLE. Open: `m5 class` refuses a run shorter than the record end (3 s) with RUN_ENDED_EARLY, so the fallback needs a D-128 run-end clip in `class` first, as `series` and `mode` have.

### Tier B — DR-01, D2-LR (`d2-lr_DR-01`, 2.5 s, load +2 717 W / +1 087 VAR at 1 s)

`m5 series records/d2-lr_DR-01.mgrun.json CSV 2`, `m5 mode … CSV 2` beside it.

- **NRMSE** limit 0.15. Layer 1 at 2.5 µs: every NRMSE ≤ 0.038. The tightest rows are those with small excursions, where a pre-step steady offset enters the NRMSE directly (F2, D-131): Q_INV1 (step move 673 VAR; +24 VAR offset ≈ 0.036) and V_INV1T (0.39 V move). Prediction: **PASS**, largest on Q and V at the inverter terminals.
- **Settling:** 0.0 s in both tools (excursion inside the band, as layer 1): PASS, not informative.
- **Nadir:** engine f_sys 49.8799 Hz, band ±0.03 Hz.
- **Mode** on f_INV1, 1–2.5 s: engine σ −9.19 s⁻¹, 6.14 Hz, ζ 0.232 (layer 1 PSIM: −8.50, 6.28 Hz, 0.211). Pass region σ −15.3 to −5.9 s⁻¹, f 5.1–7.4 Hz, ζ 0.14–0.32.
- **Class:** RECOVERED_STABLE in the engine; same `m5 class` run-end gap as above (record end 4 s).
- LIM = 0 throughout after the release.

### Tier C — SM-01, D2-LR (`d2-lr_SM-01`, 2.0 s, load +815 W / +326 VAR at 1 s)

`m5 mode records/d2-lr_SM-01.mgrun.json CSV 2` (f_INV1, window 1–2 s): engine σ −9.18 s⁻¹, 6.15 Hz, ζ 0.231 (layer 1 PSIM: −8.51, 6.29 Hz, 0.211). Pass region σ −15.3 to −5.9 s⁻¹, f 5.1–7.4 Hz, ζ 0.14–0.32. $L_c$ adds about a quarter to the LR reactor coupling (0.063/0.094 mH against 0.30 mH), so a slightly lower frequency or more damping is the expected direction; magnitude not predicted. P_INV1 is diagnostic only (layer 1: the 2 ms network transient after the step took the fit). LIM = 0.

### Tier C — SM-01-NLC, D2-AB without $L_c$ (`d2_SM-01`, file `D2_L2_SM01_NLC`, 1.0 s; written 2026-12-06 after the SM-01 D2-AB run, before this run)

Trigger changed by user decision 2026-12-06: run although SM-01 D2-AB stayed unstable, to measure the cause (4) attribution instead of arguing it. Diagnostic, reported beside SM-01, no verdict (Doc 13 §5).

- **Build:** copies `INV_L2_NLC` / `INV2_L2_NLC` of the two subcircuits with `rlc`+`lc` removed in each phase, $C_f$ node wired straight to `Ta Tb Tc` (the voltage loop then holds the terminal voltage); everything else, the main sheet and `d2_SM-01\params.txt` as SM-01 D2-AB. `lc_h_`/`rlc_ohm_` stay in the parameter file, unused.
- **Run end:** 1.0 s. The fit window ends at the first LIM = 1, which came at 0.8545 s with $L_c$ and should come earlier without it; the 1 s step is outside the window.
- **Fit:** `m5 eig records/d2_M4a.mgrun.json CSV 2 f_INV1 T_FROM T_TO`, P_INV1 beside it; window read from the export and logged before the fit, same rules as SM-01.
- **Reading rule (fixed before the run):**
  - σ and f inside the M4a layer-2 pass region (σ 18.3–38.3 s⁻¹, f 9.8–13.1 Hz): $L_c$ accounts for the SM-01 gap; cause (4) confirmed.
  - σ and f within the SM-01 layer-2 result's own band (about σ 13.5, 9.5 Hz): $L_c$ is not the cause; the attribution is reopened (anomaly).
  - In between: $L_c$ explains part of the gap; reported with the share.
- **Risk:** without $L_c$, $C_f$ (279.7 / 186.5 µF) sits on B1/B3 and meets the 50 µF + 1 Ω aid at B2 through the lines only. If a high-frequency oscillation shows before 0.3 s, it is that resonance, not the droop mode; reported, not fitted.

### Tier D — TS-01, D2-LR (`d2-lr_TS-01`, 5 s, load +81.51 kW / +32.61 kvar at 1 s; written 2026-12-06 before any tier-D run)

`m5 class records/d2-lr_TS-01.mgrun.json CSV 2` is the verdict (Doc 13 §5, categorical); `m5 series … CSV 2` and the §2b one-cycle diagnostic are reported beside it, no verdict.

- **Load aid 200 µF + 1 Ω** per phase at B2 (as layer-1 TS-01; 50 µF + 1 Ω oscillated at this load in layer 1, Doc 13 §10), cancellation terms `200e-6` and `4e-8` (C²R = (200 µF)² × 1 Ω). Layer 1 measured the aid effect 200 → 400 µF at this load point: P_INV1 −19.8 W, V ≤ 0.006 V (D-121).
- **Aid check first** (`d2-lr_TS-01_aidchk`, same file Saved As, 1.2 s, run beside the full run). Pass rule fixed now: LIM_INV1 = LIM_INV2 = 0; every V within 0.9–1.1 p.u. (396–484 V) from 1.01 s; P_INV1 peak-to-peak over 20 ms not growing from 1.05–1.10 s to 1.15–1.20 s. One spike sample at the step through the aid is allowed (layer 1: 514 V at 1.0005 s). Fail → stop the full run; fallback 400 µF + 1 Ω (`400e-6`, `1.6e-7`), new run ids.
- **Engine:** CRITERIA_VIOLATED. Final f_sys 49.557 Hz (limit 49.75, 0.19 Hz below); V_B1/B2/B3 417.38/410.14/415.72 V (limit 0.95 p.u. = 418 V); P 66.46/44.31 kW, Q 27.99/20.07 kvar, loading about 0.96/0.97.
- **Prediction: class CRITERIA_VIOLATED in PSIM, PASS.** The margins (0.19 Hz, about 8 V on B2) are far above the layer-2 offsets seen so far (f 0.00002 Hz, V −0.5 to −0.8 V). LIM = 0 (engine peak 92.1/62.1 A against 147.6/98.4 A). Settles inside the class bands (±0.05 Hz, ±8.8 V) by 4.5 s.
- Risks: the post-step point is near rating, so the PWM bridge runs at a higher modulation (still linear at 950 V, D-124); an aid resonance at this load shows in the aid check.

### Not predicted yet

Nothing else in the D-128 subset.

## 2. Parallel-run pilot (Doc 13 §11 #16; nothing verified yet)

Question: can several PSIM 9.1.4 windows run layer-2 cases at once without corrupting each other's output, and at what wall time? Pilot: Save As copies `PILOT_SS02.psimsch` (in `d2-lr_M1\`) and `PILOT_SM01AB.psimsch` (in `d2_SM-01\`), total time 0.2 s (past the 0.1 s load gate), case files untouched. Two different topologies, so a cross-written export cannot pass as a match. Run each alone, then both at once; export all four.

Pass: each parallel export is byte-identical (sha256) to its solo export, and the two cases differ from each other. Wall time recorded per run.

**Outcome (2026-12-06).** Only the parallel pair was run. Each instance wrote its `.smv` next to its own schematic; `Documents\PSIM\tempgraphfile.smv` was not touched; each export has its own design's columns (23 and 17), 400 rows, a unique sha256 and values near its own M1 point with the droop frozen (D2-LR P +25/+2 W, V −0.53 V; LIM 0). Both ended within about 7 min of the last save (≤ 35 min per simulated second against 29 solo). The solo byte check was skipped (user decision 2026-12-06); parallel runs are accepted on these checks.

## 2a. Attribution of the ripple-limited rows (2026-12-06)

DR-01 V rows (NRMSE, nadir/peak) and the D2-LR `mode` fits (DR-01, SM-01) fail on PWM ripple, not on the response. The user asked for the two candidate causes to be weighed and the more appropriate one recorded.

- **(3) measurement chain, recorded.** The compared PSIM V is the instantaneous $\sqrt{v_a^2+v_b^2+v_c^2}$ at 0.5 ms with no declared averaging (Doc 13 §10 "Signals exported" allows one), so it carries PWM harmonics; harmonics are out of scope (Doc 02 out-of-scope list) and the engine predicts the fundamental only. On the same runs the fundamental agrees: SS-02 0.5 s means V −0.50 V inside ±2.6 V; DR-01 f, P, Q, I pass and V settling passes; the f_INV1 ring-down tracks the engine within 0.03 mHz until it sinks into the ripple (about 1.3 s), which is why the `mode` fit takes a ripple term.
- **(4) A2, the physical source, not taken as primary.** The ripple comes from the PWM bridge the ideal-inverter assumption leaves out, but recording (4) would report as an engine-model miss a quantity the engine does not claim to predict. The A2 effects inside scope are measured where they show: SS-02 steady offset, SM-01 D2-AB growth rate (cause (4), confirmed by SM-01-NLC).
- **Consequence.** No layer-2 evidence on the D2-LR ring-down mode (σ, f, ζ) or on the V transient beyond settling; layer 1 holds that evidence (DR-01 and SM-01 D2-LR mode PASS). A declared one-cycle mean would resolve it in a later run; not applied here (user decision 2026-12-06: attribute as found). Superseded in part by §2b: with the one-cycle mean the D2-LR mode passes in layer 2 (diagnostic, the §3 verdicts stand); from 2026-12-07 the one-cycle mean is the declared averaging window for later layer-2 `mode` comparisons (D-135).

## 2b. One-cycle mean diagnostic (rule and prediction written 2026-12-06 before it was run)

User decision 2026-12-06 ("yes, run it here"): the declared averaging window of Doc 13 §10 ("Signals exported") applied to the existing DR-01 and SM-01 D2-LR exports. **Diagnostic, no verdict: the §3 verdicts stand** (as F2 in layer 1). Script `validation/diagnostics/layer2_onecycle.py`.

- **Filter:** a 20 ms moving mean (40 samples at 0.5 ms, exactly one 50 Hz cycle), time-stamped at the window centre. The engine series is interpolated onto the same 0.5 ms grid and filtered by the same operator, so both tools see the same 2 % loss at 6 Hz and no relative lag.
- **Compare:** `compare.series` and `compare.mode` of m5 on the engine grid, policy v3 layer 2, from 0.55 s (D-134 K437); the last 10 ms (filter edge) cut.
- **Prediction:**
  - f rows unchanged within 0.001 (f is already smooth): PASS.
  - P, Q, I: NRMSE lower than unfiltered: PASS.
  - V_INV1T, V_INV2T: PASS (steady offset −0.004/−0.017 V in SS-02).
  - V_B1–B3: **FAIL**, NRMSE about 0.19–0.20. With the ripple gone the steady offset of SS-02 (−0.50 V, inside the steady band) is left over the whole window; the engine V move (0.54 V) is below the floor (2.6 V), so NRMSE ≈ 0.5/2.6. This is the steady A2 offset, not a dynamic miss.
  - V nadir/peak: PASS (offset 0.5 V against 2.64 V).
  - `mode` on f_INV1 (DR-01 1–2.49 s, SM-01 1–1.99 s): trusted and inside the pass region (σ −15.3 to −5.9 s⁻¹, f 5.1–7.4 Hz, ζ 0.14–0.32), near layer 1 (σ −8.5, 6.3 Hz, ζ 0.21).

**Outcome (2026-12-06): every row as predicted.**

| Row (NRMSE limit 0.15) | DR-01 | SM-01 | Unfiltered (DR-01) |
|---|---|---|---|
| f_sys, f_INV1, f_INV2 | 0.0014, nadir 49.8799 Hz both: PASS | 0.0013: PASS | 0.0014–0.0021 |
| P_INV1 / P_INV2 | 0.022 / 0.025 PASS | 0.055 / 0.060 PASS | 0.077 / 0.105 |
| Q_INV1 / Q_INV2 | 0.060 / 0.026 PASS | 0.100 / 0.041 PASS | 0.143 / 0.130 |
| I_LN1/LR1, I_LN2/LR2 | 0.027 / 0.023 PASS | 0.068 / 0.048 PASS | 0.074 / 0.097 |
| V_INV1T / V_INV2T | 0.021 / 0.024 PASS | 0.010 / 0.013 PASS | 0.28 / 0.24 |
| V_B1–B3 | 0.213–0.219 FAIL (floor active) | 0.197–0.203 FAIL (floor active) | 0.25–0.26 |
| V nadir/peak | PASS (0.66–0.78 V off, tolerance 2.64 V) | PASS | FAIL |
| `mode` f_INV1 | PSIM σ −7.20 s⁻¹, 5.81 Hz, ζ 0.193 (R² 1.0, SNR 496) vs engine −7.88, 6.14 Hz, 0.200: PASS | PSIM −9.39, 6.20 Hz, 0.234 (R² 0.99999, SNR 284) vs engine −7.87, 6.14 Hz, 0.200: PASS | ripple term, FAIL |

- With the ripple removed, the D2-LR ring-down mode agrees within the layer-2 band in both runs, and every f, P, Q, I and inverter-terminal V row passes. This is the layer-2 evidence on the D2-LR dynamics that §2a said was missing.
- V_B1–B3 still fail, as predicted, on the steady A2 offset (about −0.5 to −0.8 V, the SS-02 offset that passes the steady rule), divided by the floor because the engine V move (0.54 V on DR-01) is smaller than the floor.
- The filter changes both tools' fitted modes alike (engine σ −9.19 → −7.88 s⁻¹ on DR-01: the step smeared over 20 ms enters the fit); compare filtered to filtered only.

## 3. Verdicts

Policy v3 (D-133, sha256 `35ae6d31…076b`, NRMSE floor for layer 2) is in force for layer 2 from 2026-12-06 22:33; SS-02 and SM-01 D2-AB were rerun under it with the same values (v3 changes only NRMSE).


| Tier | Case | Design | Run | Verdict | Note |
|---|---|---|---|---|---|
| A | SS-02 | D2-LR | `d2-lr_M1` | PASS | 27 PASS, 5 angles reported, 0 FAIL (1.0–1.5 s). PSIM − engine: f +0.00002 Hz, P +15.0/+10.7 W, Q +23.5/−2.0 VAR, V B1–B3 −0.50 to −0.52 V, V INV1T/INV2T −0.004/−0.017 V, I_LN1 +0.031 A, share 60.00/40.00 %, loss_total +0.28 W; LIM 0 throughout. Matches the D2LR_L2 build check (P +16/+10 W, Q +24/+1 VAR, V −0.47 V), as predicted. |
| A | SM-01 | D2-AB | `d2_SM-01` | FAIL, cause (4) | Unstable as predicted, but slower and lower than M4a. Fit 0.5–0.85 s (window logged before the fit; first LIM_INV2 = 1 at 0.8545 s, before the 1 s step): f_INV1 σ +13.54 s⁻¹, 9.54 Hz, ζ −0.220 (R² 0.99997, SNR 196); P_INV1 +13.46, 9.56 Hz, −0.219 (R² 0.9998, SNR 65). Engine +25.31, 11.30 Hz, −0.336; all three outside the layer-2 band. Attributed to cause (4), $L_c$ coupling (user decision 2026-12-06): the direction was predicted before the run, the magnitude was not. Still unstable, so SM-01-NLC is not triggered. |
| B | DR-01 | D2-LR | `d2-lr_DR-01` | FAIL on V only, cause (3) | After D-134 (layer-2 `series` compares from 0.55 s, after the aids; user decision 2026-12-06): f rows PASS (floored NRMSE 0.0014–0.0021, nadir 49.8799 Hz in both, settling PASS); P 0.077/0.105, Q 0.143/0.130, I 0.074/0.097 PASS (limit 0.15). V_B1–B3 and V_INV1T/INV2T NRMSE 0.24–0.28 and V nadir/peak FAIL: PWM ripple in the instantaneous V (std 0.7 V) against an engine V move of 0.54 V; the extremes pick ripple peaks (PSIM 428.7–438.7 V). V settling PASS. `mode` fit picks a 200 Hz ripple term. LIM 0. Before D-134 the window held the start-up (P, Q, I also failed). |
| C | SM-01 | D2-LR | `d2-lr_SM-01` | FAIL, cause (3) | `mode` f_INV1 1–2 s: the PSIM fit (order 134) picks a 1.5 Hz, ζ 0.996 term. The step moves f by 3.3 mHz; the ring-down sinks into the 0.015 mHz rms ripple by about 1.3 s, so most of the window is ripple. On DR-01 the PSIM f_INV1 tracks the engine within 0.03 mHz for 0.25 s after the step. LIM 0. |
| D | TS-01 | D2-LR | `d2-lr_TS-01` | PASS | Class CRITERIA_VIOLATED in both (`m5 class … 2`), as predicted. Reported: every series NRMSE passes (f ≤ 0.0003, P/Q/I 0.023–0.025, V 0.077–0.109); f nadir 49.5569 Hz in both, settling PASS; V nadir FAILs unfiltered on the step transient through the aid and the PWM ripple (cause (3), as K439) and passes with the §2b one-cycle mean. Final point (4.5–5 s): f 49.557 Hz in both; V_B1–B3 about −2.3 V from the engine (the steady A2 offset grows with load: −0.5 V at M1). LIM 1 only at the 0.5 ms start-up sample. Aid check `d2-lr_TS-01_aidchk` (1.2 s) passed its V and ripple rules first; its values equal the first 1.2 s of this run. |
| C | SM-01-NLC | D2-AB, no $L_c$ | `d2_SM-01_NLC` | diagnostic: cause (4) confirmed on σ | Fit 0.375–0.53 s (logged before the fit; first LIM_INV2 = 1 at 0.534 s): f_INV1 σ +30.88 s⁻¹, 9.82 Hz, ζ −0.447 (R² 0.99995, SNR 146). σ and f inside the M4a region (reading rule met); σ goes from +13.5 to +30.9 against +25.3, f only from 9.54 to 9.82 Hz against 11.30 (band edge 9.8). P_INV1 fit untrusted. No resonance before 0.3 s. |
