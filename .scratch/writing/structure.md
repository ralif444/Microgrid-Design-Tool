# Writing structure: Bab 3 edits, Bab 4 results, 4.7 limitations

> **Superseded 2026-12-09.** Built on draft v2 (15-10) and the seminar manuscript. The author's draft v3 (`Skripsi/naskah/01_draf_v3/`, 05–06-12) is the working text; Bab 4–5 follow `outline_bab4_bab5.md`, references follow `references_audit.md`. Kept for history only.

Status: wontfix (superseded by draft v3)

Drafted 2026-12-07, updated 2026-12-08 after the boundary test and WP-1. One line per item: where, what, source. Section numbers follow the skripsi draft as cited in the council and `.scratch/alignment-skripsi-v2/report.md`; draft v3 is not on disk, so map them when writing. Values come only from the named sources. **Pending** = waits on a PSIM run.

## A. Bab 3 (method): edits only

| Section | Change | Source |
|---|---|---|
| 3.5.5, 3.7.5, 3.8.1 | Workspace areas Model / Check / Studies / Report replace the stepper; badge stays | B2; `.scratch/ui-redesign/thesis-notes.md` |
| 3.7 | Pipeline: canonicalise + hash first, then validation, limits, dependency, engine | B3 |
| 3.7.3 | Add CB, BA, RS to the analysis-type table | B15 |
| 3.x (rules) | Import rule is a pytest test; package is `validation/m5`; 30 s limit stays, offline M4b 900 s | B16, B13, B10 |
| 3.x (cable, profile) | MCB/MCCB split from the user's table; method "D (in duct)"; 24-h profile = one M3b with 24 points | B4, B5, B7 |
| 3.10.1, Tabel 3.13 | I2 = 2·λ_s on D2-LR; I3 engine level only; parameters committed before the run | D-145 K476–K477 |
| 3.10.2 | Three Level-2 literature cases (not "[22] excluded"); disclose the pass rule was set after [45], the inferred readings of [22], the n_q reading of [20] | D-130, K411, K413, K414 |
| 3.10.3, Tabel 3.12 | Add the boundary-test family: predict first, held-out points, bisection on k_X × k_m (λ × k_m has no boundary on D2-LR), verdict on `mode`; the offline A1 diagnostic as a declared test-only aid | D-136–D-138, D-146 |
| 3.10.4 | One sentence: boundary points are never used for calibration | council (b) step 1 |
| 3.11 | Studies run: seven 1D sweeps + λ × k_m (861) + k_X × k_m; the other two 2D sweeps not run; 1D mapping | D-141 K461–K462, D-137 |

## B. Bab 4 (results): skeleton

One table or figure per block, in the order of the evidence chain. Each block: result first, then one paragraph of reading. Every number comes from the source named; writing references `docs/SKRIPSI_M5_{LAYER1,LAYER2,BOUNDARY}_REFERENCE.md` hold the details.

**4.x.1 Application verification** (ready)
- Test suite per seam, coverage matrix (145 requirements, 140 tested, 5 recorded exceptions). Recount at the evidence tag.
- Injection catalogue I1–I8: table of case → expected → result (7 of 7 through the app; I3 at engine level).
- Reproducibility: 935 archived records replayed, all REPRODUCED under the limit they were made with; 563 cited records in the evidence manifest, all REPRODUCED on replay (`docs/regression/2026-12-07/replay_evidence_563.json`). Cross-machine replay: limitation unless run.

**4.x.2 Engine verification** (ready)
- Hand checks and sanity tests (D-63, D-129).
- Level 2 literature: table of case → buses → largest voltage error → pass rule (3 of 3).

**4.x.3 PSIM layer 1** (ready): eleven cases, 20 case–design verdicts, 17 PASS, 1 reported only, 2 FAIL, each FAIL with its cause (`RESULTS_LAYER1.md`).

**4.x.4 PSIM layer 2** (ready): tiers A–D under policy v3 — SS-02 PASS, SM-01 D2-AB FAIL cause (4) $L_c$, DR-01/SM-01 D2-LR FAIL cause (3) PWM ripple, TS-01 PASS; one-cycle-mean diagnostic (`RESULTS_LAYER2.md`).

**4.x.5 Boundary test** (ready)
- Figure: σ against k_X at k_m 1, engine, A1A4 and PSIM; brackets and predicted critical values marked.
- Table: the four cases, predicted against PSIM critical k_X, shift, pass width, verdict: all FAIL, engine optimistic (+25.6 %, +40.6 %, ≥ +70 %, +136 %).
- Cause: A1. Report both verdicts: in-sample "not attributed" (fit bias disclosed), pre-registered out-of-sample BT-6/BT-7 met.
- Layer 2 without $L_c$ (D-163): $L_c$ stabilizes by about 8 s⁻¹, the rest of layer 2 destabilizes by about 4 s⁻¹; the layer-2 boundary is the net.

**4.x.6 Indicator calibration WP-1** (ready)
- Six cases: 2 PASS, 4 FAIL; figure |Δσ| against r_τ and κ. Neither separates PASS from FAIL: no threshold. A1A4 explains the slow-mode gaps; CAL_tau0p02 gap unexplained (time step ruled out, D-161).
- r_in 0.008 at one value (layer 2; rule after the data, disclosed).

**4.x.7 Parametric study (RM5)** (ready)
- λ × k_m: no small-signal boundary; FEASIBLE λ range shrinks with k_m (D-136 K449).
- 1D sweeps: one compact table, variable → limiting constraint → ζ_min range; k_S changes nothing (D-141 K463).
- k_X × k_m: engine critical k_X 0.13–0.53 over k_m 0.25–4 (D-137).

## C. 4.7 Limitations (one sentence each)

1. A1: near weakly damped stability boundaries the engine is optimistic (1.5–13 s⁻¹ in σ), so a design near its limit needs margin; deep in the unstable region (D2-AB) the error has the other sign.
2. The validity indicators r_τ, κ get no threshold from six cases; the app keeps "validity not yet calibrated".
3. Layer 2: PWM ripple and $L_c$ put V and some `mode` rows outside the band; layer 2 is a subset.
4. Common-mode error: PSIM layer 1 shares A2–A6 with the engine.
5. Post-hoc readings, each disclosed: the Level-2 pass rule, the one-cycle mean, the A1 fit-bias note.
6. The boundary test covers one design (D2-LR), one axis family, layer 2 at k_m 1 only; k_m 4 closed at the cap.
7. Cross-machine reproduction: run or not run (state which).

## D. Order of writing

1. Part A (no data needed).
2. Bab 4, all blocks (4.x.1–4.x.7); BTL2NLC result (D-163) goes in 4.x.5. Figure data: `validation/figdata/`.
3. 4.7 limitations.
4. Recount the §5 numbers at the evidence tag (B14).
