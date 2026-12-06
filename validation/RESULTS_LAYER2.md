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

### Not predicted yet

TS-01 D2-LR (tier D, needs the load-aid check at 108.7 kW first).

## 2. Parallel-run pilot (Doc 13 §11 #16; nothing verified yet)

Question: can several PSIM 9.1.4 windows run layer-2 cases at once without corrupting each other's output, and at what wall time? Pilot: Save As copies `PILOT_SS02.psimsch` (in `d2-lr_M1\`) and `PILOT_SM01AB.psimsch` (in `d2_SM-01\`), total time 0.2 s (past the 0.1 s load gate), case files untouched. Two different topologies, so a cross-written export cannot pass as a match. Run each alone, then both at once; export all four.

Pass: each parallel export is byte-identical (sha256) to its solo export, and the two cases differ from each other. Wall time recorded per run.

**Outcome (2026-12-06).** Only the parallel pair was run. Each instance wrote its `.smv` next to its own schematic; `Documents\PSIM\tempgraphfile.smv` was not touched; each export has its own design's columns (23 and 17), 400 rows, a unique sha256 and values near its own M1 point with the droop frozen (D2-LR P +25/+2 W, V −0.53 V; LIM 0). Both ended within about 7 min of the last save (≤ 35 min per simulated second against 29 solo). The solo byte check was skipped (user decision 2026-12-06); parallel runs are accepted on these checks.

## 2a. Attribution of the ripple-limited rows (2026-12-06)

DR-01 V rows (NRMSE, nadir/peak) and the D2-LR `mode` fits (DR-01, SM-01) fail on PWM ripple, not on the response. The user asked for the two candidate causes to be weighed and the more appropriate one recorded.

- **(3) measurement chain, recorded.** The compared PSIM V is the instantaneous $\sqrt{v_a^2+v_b^2+v_c^2}$ at 0.5 ms with no declared averaging (Doc 13 §10 "Signals exported" allows one), so it carries PWM harmonics; harmonics are out of scope (Doc 02 out-of-scope list) and the engine predicts the fundamental only. On the same runs the fundamental agrees: SS-02 0.5 s means V −0.50 V inside ±2.6 V; DR-01 f, P, Q, I pass and V settling passes; the f_INV1 ring-down tracks the engine within 0.03 mHz until it sinks into the ripple (about 1.3 s), which is why the `mode` fit takes a ripple term.
- **(4) A2, the physical source, not taken as primary.** The ripple comes from the PWM bridge the ideal-inverter assumption leaves out, but recording (4) would report as an engine-model miss a quantity the engine does not claim to predict. The A2 effects inside scope are measured where they show: SS-02 steady offset, SM-01 D2-AB growth rate (cause (4), confirmed by SM-01-NLC).
- **Consequence.** No layer-2 evidence on the D2-LR ring-down mode (σ, f, ζ) or on the V transient beyond settling; layer 1 holds that evidence (DR-01 and SM-01 D2-LR mode PASS). A declared one-cycle mean would resolve it in a later run; not applied here (user decision 2026-12-06: attribute as found).

## 3. Verdicts

Policy v3 (D-133, sha256 `35ae6d31…076b`, NRMSE floor for layer 2) is in force for layer 2 from 2026-12-06 22:33; SS-02 and SM-01 D2-AB were rerun under it with the same values (v3 changes only NRMSE).


| Tier | Case | Design | Run | Verdict | Note |
|---|---|---|---|---|---|
| A | SS-02 | D2-LR | `d2-lr_M1` | PASS | 27 PASS, 5 angles reported, 0 FAIL (1.0–1.5 s). PSIM − engine: f +0.00002 Hz, P +15.0/+10.7 W, Q +23.5/−2.0 VAR, V B1–B3 −0.50 to −0.52 V, V INV1T/INV2T −0.004/−0.017 V, I_LN1 +0.031 A, share 60.00/40.00 %, loss_total +0.28 W; LIM 0 throughout. Matches the D2LR_L2 build check (P +16/+10 W, Q +24/+1 VAR, V −0.47 V), as predicted. |
| A | SM-01 | D2-AB | `d2_SM-01` | FAIL, cause (4) | Unstable as predicted, but slower and lower than M4a. Fit 0.5–0.85 s (window logged before the fit; first LIM_INV2 = 1 at 0.8545 s, before the 1 s step): f_INV1 σ +13.54 s⁻¹, 9.54 Hz, ζ −0.220 (R² 0.99997, SNR 196); P_INV1 +13.46, 9.56 Hz, −0.219 (R² 0.9998, SNR 65). Engine +25.31, 11.30 Hz, −0.336; all three outside the layer-2 band. Attributed to cause (4), $L_c$ coupling (user decision 2026-12-06): the direction was predicted before the run, the magnitude was not. Still unstable, so SM-01-NLC is not triggered. |
| B | DR-01 | D2-LR | `d2-lr_DR-01` | FAIL on V only, cause (3) | After D-134 (layer-2 `series` compares from 0.55 s, after the aids; user decision 2026-12-06): f rows PASS (floored NRMSE 0.0014–0.0021, nadir 49.8799 Hz in both, settling PASS); P 0.077/0.105, Q 0.143/0.130, I 0.074/0.097 PASS (limit 0.15). V_B1–B3 and V_INV1T/INV2T NRMSE 0.24–0.28 and V nadir/peak FAIL: PWM ripple in the instantaneous V (std 0.7 V) against an engine V move of 0.54 V; the extremes pick ripple peaks (PSIM 428.7–438.7 V). V settling PASS. `mode` fit picks a 200 Hz ripple term. LIM 0. Before D-134 the window held the start-up (P, Q, I also failed). |
| C | SM-01 | D2-LR | `d2-lr_SM-01` | FAIL, cause (3) | `mode` f_INV1 1–2 s: the PSIM fit (order 134) picks a 1.5 Hz, ζ 0.996 term. The step moves f by 3.3 mHz; the ring-down sinks into the 0.015 mHz rms ripple by about 1.3 s, so most of the window is ripple. On DR-01 the PSIM f_INV1 tracks the engine within 0.03 mHz for 0.25 s after the step. LIM 0. |
| C | SM-01-NLC | D2-AB, no $L_c$ | `d2_SM-01_NLC` | diagnostic: cause (4) confirmed on σ | Fit 0.375–0.53 s (logged before the fit; first LIM_INV2 = 1 at 0.534 s): f_INV1 σ +30.88 s⁻¹, 9.82 Hz, ζ −0.447 (R² 0.99995, SNR 146). σ and f inside the M4a region (reading rule met); σ goes from +13.5 to +30.9 against +25.3, f only from 9.54 to 9.82 Hz against 11.30 (band edge 9.8). P_INV1 fit untrusted. No resonance before 0.3 s. |
