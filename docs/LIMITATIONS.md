# Final limitations list (WP 1.7.6)

One list of what App v1 and its validation do not cover or cannot claim, for the skripsi (4.7) and the advisor demo. Compiled 2026-12-08 from the named records; nothing new is decided here. Validation limitations are copied from `validation/REPORT.md` §9, which wins on any difference.

## 1. Scope (fixed by the manuscript)

| # | Limitation | Source |
|---|---|---|
| S1 | Islanded AC microgrid with droop grid-forming inverters only; no grid-following inverters, VSM, secondary or tertiary control, unbalance, harmonics, automatic optimisation, detailed battery models, techno-economic analysis | Manuscript out-of-scope list; Doc 1 §4 |
| S2 | Model assumptions A1–A6 are fixed; extensions add no equations, states or assumptions | Manuscript; Doc 12 §1 |
| S3 | Local, single user, loopback only, no authentication, no database, no hosted deployment | Doc 1 §4; NFR-02 |
| S4 | Supported browser: Google Chrome, latest stable; E2E also runs on Chromium | NFR-13; `docs/regression/2026-12-08/` |
| S5 | M5 (PSIM validation) runs offline, not in the UI | Manuscript 4.3.8 |

## 2. Engine accuracy and validation

| # | Limitation | Source |
|---|---|---|
| V1 | PSIM is a comparator, not ground truth; an error common to the engine and the matched model cannot be seen; layer 1 shares A2–A6 with the engine | `validation/REPORT.md` §9.1 |
| V2 | A1: near weakly damped stability boundaries the engine is optimistic in σ, by 1.5–13 s⁻¹ against layer 1 and 4.0–6.6 s⁻¹ against layer 2; a design near its stability limit needs margin. Deep in the unstable region the error has the other sign | REPORT §5, §9.2 |
| V3 | Validity indicators r_τ, κ have no threshold (six calibration cases separate nothing); the app shows "validity not yet calibrated" | REPORT §6; D-159 |
| V4 | Layer 2 is a tiered subset; PWM ripple and $L_c$ put V and some mode rows outside the band | REPORT §4, §9.4 |
| V5 | Post-hoc readings, each disclosed: level-2 pass rule, layer-2 0.55 s start, one-cycle mean, A1 fit-bias note | REPORT §9.5 |
| V6 | Boundary test: one design (D2-LR), one axis family, layer 2 at k_m 1 only; k_m 4 shift is a lower bound | REPORT §9.6 |
| V7 | PSIM runs by hand in the GUI; parallel layer-2 runs without a solo byte-identity check | REPORT §9.7 |
| V8 | Exact reproduction holds on the same machine only; on Linux 330 of 563 records differ in floating-point digits, with the same Status and class | REPORT §9.8; D-171 |
| V9 | CAL_tau0p02 gap of +2.8 s⁻¹ to the A1 model is unexplained | D-161b |

## 3. Application

| # | Limitation | Source |
|---|---|---|
| A1 | Design constraints have no defaults; an empty limit is "not evaluated" and never counted as satisfied. The example limits are study settings, not standard values | FR-16; manuscript 4.2.4 |
| A2 | Execution time budget 30 s per request; LAMBDA_C per sweep point costs about 0.38 s, so such sweeps above about 80 points exceed it (cap 50 points) | 1.7.1; D-67 |
| A3 | Caps SCENARIO_CAP and M3A_PARAMETER_CAP are not set (null) | 1.7.1 K138 |
| A4 | Fake Engine results are labelled FAKE and are never engine results | G2; D-48 K20 |
| A5 | Accessibility: contrast computed and 200 % zoom tested; no WCAG conformance claim | 1.7.2; D-68 |
| A6 | Project schema migration (FR-56) untested: only schema version 1 exists | D-66 K135 |
| A7 | Cable and overload sizing is experimental: user-supplied PUIL 2011 tables (not shipped, copyrighted), PUIL 2011 used although PUIL 2020 is the mandatory edition (KONFLIK K-08), protection coordination out of scope (K-07); its settings stay in the session, not the Project (FR-106 exception, D-103 K287); the multicore ≥ 3 cores rule is an agent choice | D-100 – D-104 |
| A8 | Battery check: power part and energy autonomy only; the example's η_dc is a datasheet maximum, so autonomy is an upper estimate | D-109, D-110, D-162 K532 |
| A9 | Coupling-reactor sizing runs on the Real Engine only | ADR-017 |
| A10 | Gate reviews are self-administered by the single developer; the advisor review came after stage 1.4 had started, not at its entry (K73) | Manuscript 4.6.2; D-171 |
| A11 | 5 of 145 requirements have a recorded exception instead of a test (FR-56, NFR-09, NFR-18, FR-106, FR-121) | `docs/regression/coverage_matrix.md` |

## 4. Not claimed

- Standard compliance of any limit, cable or breaker choice.
- A validity range for the indicators.
- Accuracy beyond the per-case verdicts of `validation/REPORT.md` (no aggregate score).
- Results on browsers other than Chrome and Chromium.

## 5. Consistency note

The 49 stale OPEN rows of Doc 9 were reviewed on 2026-12-09 (D-167); their status now stands in Doc 9 §10.1. A-42 (advisor review K73) closed on 2026-12-23 (D-171). Three stay open: S-03, S-07, S-10 (sources for the skripsi text). None changes a limitation listed above.
