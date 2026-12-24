# 14 — Alignment of Docs 01–11 with the final manuscript

> Doc 14 of the doc set (added 2026-11-01). Source of truth: `Seminar.pdf` (final seminar-proposal manuscript, 28-10-2026). This list records every known difference between the engineering docs (written 17–21 Oct 2026) and the manuscript, and its status. Rule: the manuscript wins; a user decision taken after the manuscript (2026-11-01) wins over the manuscript and is marked KONFLIK (user-decided).

## Ringkasan

Dokumen ini mendaftar semua perbedaan yang diketahui antara dokumen teknis (Doc 01–11, disusun 17–21 Oktober 2026) dan naskah seminar proposal final. Setiap butir memuat dokumen yang terdampak, isi naskah yang berlaku, dan status penyelarasannya. Doc 02, 03, dan 06 serta CLAUDE.md dan aturan agen diselaraskan pada putaran ini karena menjadi dasar Tahap 1.1. Dokumen lain (01, 04, 07, 08, 09, 10, 11, dan ADR) diselaraskan sebelum tahap yang membutuhkannya, dan butirnya tetap tercatat di sini. Satu keputusan pengguna setelah seminar menyimpang dari naskah, yaitu pembatalan larangan persamaan di dokumen rancangan, dan dicatat sebagai konflik yang sudah diputuskan. Fitur tambahan pascaseminar tidak dilebur ke dokumen inti pada putaran ini; fitur itu tetap di Doc 12 sampai Tahap 1.5 direncanakan.

---

## 1. Status legend

| Status | Meaning |
|---|---|
| APPLIED | Changed in the target doc on 2026-11-01. |
| PENDING-1.1 | Must be applied before stage 1.1 starts. |
| PENDING-x.y | Apply before the named stage. |
| NO CHANGE | Checked; doc already matches. |

## 2. Contract and data (Doc 03)

| # | Item | Manuscript | Status |
|---|---|---|---|
| A1 | PS parameters: m_inv (≥ 0, required), n (integer ≥ 1, required), r ∈ {0, 1} (required; r = 1 only if n ≥ 2), t_aut_h (integer 1–24, optional), eta_dc (0 < η ≤ 1, optional), dod (0 < DoD ≤ 1, optional). Violations → INPUT_INVALID. | 4.2.2, Eq. 4.2–4.4, 4.13 | APPLIED |
| A2 | PS output: S_L, S_inv, unit rating rounded up to 0.1 kVA, total installed; storage energy staged (E_ac → E_dc → E_nom, furthest stage whose parameters exist, named in the basis); computed only with LoadProfile and t_aut; warning when profile peak > ΣP_k. | 4.2.2 | APPLIED |
| A3 | SizingAdvice input_hash covers Loads, LoadProfile and PS parameters (RunRecord canonicalisation). | 4.2.2 | APPLIED |
| A4 | Inverter gets `tau_p_s`, `tau_q_s` (s), no default; required when M4a/M4b is requested, missing → INPUT_INVALID. Schema version bump. | 4.2.6, Tabel 4.10 | APPLIED |
| A5 | Inverter gets `p_setpoint_kw`, `q_setpoint_kvar` (P*, Q*) for reference steps on P* and Q*. | 4.2.6, 4.2.8 | APPLIED |
| A6 | DesignConstraints: no numeric defaults; every limit optional; an empty limit is reported "not evaluated" so an unchecked design never looks feasible. | 4.2.4, Tabel 4.9, A.1 #16 | APPLIED |
| A7 | M2 parameters m_inv, m_line (≥ 0, no default; for SizingCheck) and t_aut_h, eta_dc, dod (optional; storage stage); M2 output adds λ_c, λ_s with resolution (grid step 0.05, bisection to 0.005), λ_ub check, power-balance check, per-constraint normalised margin (Eq. 4.18), `not_evaluated` list, SizingCheck fields S_req, headroom, I_req and storage energies. | 4.2.4, Eq. 4.10–4.16 | APPLIED |
| A8 | M1 output adds ε_X (validity indicator, A4). | Tabel 4.6 | APPLIED |
| A9 | M3a step: relative or absolute, no default, exactly one required. | 4.2.5, Eq. 4.17 | APPLIED |
| A10 | M3b/M3d axis may be a shared scale factor over a set of elements (ratio between units kept); λ axis scales P and Q of all loads at fixed PF. | Tabel 4.10, Eq. 4.14 | APPLIED |
| A11 | Per sweep point: status, limiting constraint, key metrics including λ_c, ζ_min, Re λ_dom, losses, indicators; optional eigenvalues per point (root locus); M4a at every admissible point when requested. | 4.2.9, Tabel 4.10; Doc 12 §8 | APPLIED |
| A12 | M3a–M3d return FEASIBLE when the request completes; per-point/per-scenario Status lives in the payload. M3 does not return SOLVER_FAILED at request level. | 4.3.2 | APPLIED |
| A13 | M4a parameters: optional `tau_in_s`; outputs: stability class STABLE / MARGINAL / UNSTABLE (replaces `is_stable`), ζ_min, participation factors (only when the eigenvector matrix is well conditioned), indicators r_τ, κ, r_in, ε_X with evaluated flag and reason, label "validity not calibrated". | 4.2.6, 4.2.7, Eq. 4.20–4.21, 4.23 | APPLIED |
| A14 | M4b: reference step on P*, Q*, V* or ω*; load step/scaling permanent or finite duration; LOAD_SCALING on one or all buses; output adds transient class (RECOVERED_STABLE, CRITERIA_VIOLATED, UNSTABLE as FEASIBLE; simulation failure → SOLVER_FAILED; invalid configuration → INPUT_INVALID), Q trajectories, max RoCoF (descriptive). | 4.2.6 | APPLIED |
| A15 | Allowed Status per analysis type: PS {FEASIBLE}; M1 {FEASIBLE, SOLVER_FAILED, PHYSICALLY_INADMISSIBLE}; M2 {FEASIBLE, INFEASIBLE}; M3a–d {FEASIBLE}; M4a/M4b {FEASIBLE, SOLVER_FAILED}; all types also INPUT_INVALID and UNAVAILABLE. Any other → UNAVAILABLE / ENGINE_ERROR. | 4.3.2 | APPLIED |
| A16 | `warnings` on every result (e.g. ENGINE_KIND_FAKE, PROFILE_PEAK_ABOVE_LOADS, RATING_MARGIN_SHORT). | 4.3.2, 4.2.2, 4.2.4 | APPLIED (Doc 03 §5.2 + Doc 06 §3.2) |
| A17 | Server derives r_ohm, x_ohm and both hashes and overwrites client values. | 4.3.5 | NO CHANGE (already in Doc 03 §3.3, Doc 06 §3.1) |
| A18 | RunRecord 17 fields; six canonicalisation rules; REPRODUCED iff status and result_hash equal; replay_of_record_id. | 4.3.5, Tabel D.2 | NO CHANGE |
| A19 | solver_config defaults: max_iterations 50; mismatch tolerance 10⁻³ W and 10⁻³ VAR; condition-number limit 10¹² (engine-internal). | 4.2.3 | APPLIED |
| A20 | Equations allowed in design docs (DR-08 cancelled). | — | KONFLIK (user-decided 2026-11-01; manuscript Tabel A.3 #8 says no equations); APPLIED to Doc 02, 03, 06 headers |

## 3. API (Doc 06)

| # | Item | Manuscript | Status |
|---|---|---|---|
| B1 | 15 endpoints unchanged. | 4.3.6 | NO CHANGE |
| B2 | 413 body limit initial 10 MiB (reviewed at WP 1.7.1). | 4.3.6 | APPLIED |
| B3 | MetaInfo limits initial values: TIME_BUDGET_S 30, SWEEP_CAP 1000, MARGIN_WARN 0.05, BODY_LIMIT_MIB 10; SCENARIO_CAP, M3A_PARAMETER_CAP, M4B_DURATION_CAP_S stay null until fixed; MetaInfo carries `indicator_threshold_version` (null until stage 1.6). | 4.1.3, 4.3.6, 4.2.7 | APPLIED |
| B4 | §4 per-analysis table: PS and M2 parameters, M4a `tau_in_s`, M3 status set {FEASIBLE}. | A1, A7, A12, A13 | APPLIED |
| B5 | `ENGINE_KIND_FAKE` warning on every Fake result (was [ASSUMPTION]). | 4.3.2 | APPLIED |
| B6 | Unsupported analysis type in a phase → UNAVAILABLE / NOT_APPLICABLE (not 404) when the route exists. | 4.5.1 | APPLIED |
| B7 | Contract suite: nine behaviours on both adapters, plus a defective Fake profile. | 4.3.2, 4.5.1 | APPLIED (Doc 08 §4.2, 2026-11-01) |

## 4. Requirements (Doc 02)

| # | Item | Manuscript | Status |
|---|---|---|---|
| C1 | FR-06/FR-07: PS parameters and staged storage energy. | A.1 #6–7, 4.2.2 | APPLIED |
| C2 | FR-16: no numeric defaults; empty limit "not evaluated". | A.1 #16 | APPLIED |
| C3 | FR-23: add ε_X. FR-24/25: not-evaluated constraints never counted as satisfied. | Tabel 4.6, 4.2.4 | APPLIED |
| C4 | FR-33: stability class; FR-34: four-kind catalogue, transient class. | A.1 #33–34 | APPLIED |
| C5 | Conventions: TIME_BUDGET 30 s, SWEEP_CAP 1 000, MARGIN_WARN 0.05 as initial values. | 4.1.3 | APPLIED |
| C6 | NFR-13: browser decided — latest stable Google Chrome. | A.2 #7 | APPLIED |
| C7 | DR-08 cancelled. | A20 | APPLIED (KONFLIK noted) |
| C8 | Counts stay 60 FR (38/21/1), 18 NFR, 9 DR; the manuscript tables print no IDs, the mapping is by content and order of Tabel A.1–A.3. | Lampiran A | NO CHANGE |

## 5. Other docs (not edited in this round)

| # | Doc | Item | Manuscript | Status |
|---|---|---|---|---|
| D1 | 01 brief | Project objectives and RM/T: final RM (5 + main) and Bloom levels replace RM-P/T-P wording. | 1.2–1.3 | NO CHANGE (checked 2026-12-23): Doc 01 states product objectives only and holds no RM-P/T-P wording |
| D2 | 04 architecture | 16 components of the local process incl. re-run orchestrator (added to break the RunRecord-service ↔ pipeline cycle); only the execution guard imports the Engine Port; import-linter + dependency-cruiser. | 4.3.1–4.3.2, Gbr 4.4b | APPLIED (2026-11-01) |
| D3 | 04 / ADRs | Ten decisions with margins and revisit triggers (Tabel 4.11): 10 MiB triggers for storage and stateless backend; 100 ms edit trigger for client state; 30 s trigger for execution model. | 4.4.2 | APPLIED (Doc 04 §10, ADR "Revisit when" lines, 2026-11-01) |
| D4 | 07 UI | 17 routes (10 Must, 6 Should, 1 Could); stability/transient class wording; indicator label "validity not calibrated" (now "validity not yet calibrated" / "keabsahan belum dikalibrasi", D-127); constraints "not evaluated" display; PS parameter form (6 fields). | 4.3.7, 4.2 | APPLIED (2026-11-01, entry 1.2) |
| D5 | 08 verification | Seven test seams (Tabel 4.12); nine contract behaviours; defective Fake profile; DoD ten conditions; canonicalisation tests in WP 1.1.4; four-level engine V&V hierarchy; M5 procedure now in Doc 13. | 4.5.1–4.5.3 | APPLIED (2026-11-01) |
| D6 | 09 register | Close items resolved by the manuscript (time budget, sweep cap, margin warn, browser, defaults policy, disturbance catalogue); add Doc 12/13 open points. | 4.1.3 | APPLIED (Doc 09 §10, appended, 2026-11-01) |
| D7 | 10 roadmap | Phases P0–P4 → stages 1.1–1.7 with gates of Tabel 4.15, durations (1.1: 1–2 weeks; 1.2: 4–6; 1.5: 3–5; 1.7: 2–3), 39 work packages (Tabel B.1), six gate rules. | 4.5.5–4.5.6, Lampiran B | APPLIED (2026-11-01; gate rules G3–G6 [PERLU VERIFIKASI]) |
| D8 | 11 traceability | Map docs to final manuscript chapters (Bab 1–5) instead of proposal Bab I–III. | — | CLOSED 2026-12-23 without remapping: Doc 11 is the proposal-stage writing map and is kept outside the public repository (Doc 9 D-171) |
| D9 | CLAUDE.md | Entry point names Doc 12–14 and Seminar.pdf; no-maths guardrail removed. | — | APPLIED |
| D10 | _agent_rules_docset.md | Addendum C (no equations) cancelled; Addendum A sources updated. | — | APPLIED |
| D11 | 07 / 03 / 06 | Merge of Doc 12 extensions (FR-61–FR-85, S-18, endpoint 16). | Doc 12 | PARTIAL: catalogue, BatteryBank and sharing merged; X10 CB, BA and catalogue import specified in Doc 12 only (Doc 6 notes endpoint 16 only) |
| D12 | Prototype `App.zip` | Validation package (cases, designs, tolerance policy, PSIM guide) is reusable prior art for stage 1.6; app code is reference only. | 4.3.8 | NO CHANGE (noted in Doc 13) |
| D13 | 12 extensions | X10 cable and overload-protection sizing (Doc 12 §3.13) adds a protection-related feature, while the manuscript lists protection as out of scope. | out-of-scope list | USER-DECIDED 2026-11-16: the user gave the go-ahead; the flag is on by default (`MGAPP_FEATURE_CABLE_SIZING=0` turns it off). Supervisor approval of the scope change recorded 2026-11-19 (Doc 9 K-07 RESOLVED, D-117; D-100 K258, D-114) |
| D14 | 12 extensions | X10 uses PUIL 2011 as its technical baseline, while Permen ESDM 7/2021 lists PUIL 2020. | — | USER-DECIDED 2026-11-16: PUIL 2011 stays the baseline for now (Doc 9 K-08, D-100 K259, D-114) |
| D15 | 07 / ADR-016 | UI frame: the diagram workspace (areas Model, Check, Studies, Report) replaces the eight-step stepper; the redesign plan (`.scratch/ui-redesign/plan-workspace.md`) wins over the manuscript's UI description where they differ, including removing the stepper. Engine badge, stale-M1 rule (FR-38, FR-40, FR-93), the engine, data model and assumptions A1–A6 are unchanged. | 4.3.7 (stepper on every screen, 17 routes) | KONFLIK (user-decided 2026-11-14); ADR-016 option B; thesis text 4.3.7 to follow |
| D16 | 07 / ADR-016 | The Project overview (S-02) and Design constraints (S-06) screens are retired: the workspace inspector edits the same fields ("Project and system", "Design limits"), and `/project/` and `/constraints/` redirect there. Loads (S-03) and Network (S-05) stay as table views reached from the workspace. No field, check or data changes. | 4.3.7 (S-02 and S-06 as own screens) | KONFLIK (user-decided 2026-11-14, audit decision 4); thesis text 4.3.7 to follow |
| D17 | 07 / 12 | UI/UX audit 2026-11-15 (user decisions 1–3): Sizing owns t_aut, η_dc and DoD and a new BatteryBank pre-fills from it (DoD from the module first); codes shown after words; inspector labels above inputs. Study inputs kept across navigation (memory only) and the Catalogue kept in the browser (localStorage). No field, contract, file format, engine or assumption change. | 4.3.7 (not checked against the manuscript text for these details) | USER-DECIDED 2026-11-15; Doc 07 change log 2026-11-15 |
| D18 | 12 extensions | The app ships a read-only base catalogue (38 entries read from manufacturer documents on 2026-11-16; 40 since 2026-11-19: two NSX100B MCCB, D-118; 43 with three BLOCK reactors, D-119; 44 with the Schneider VW3A4556 choke, D-120) beside the user's own entries; Doc 12 §3.3 said the app ships no vendor data (D-59 K107). Vendor datasheets are not thesis citations. | — (application data, not model) | USER-DECIDED 2026-11-16 (Doc 9 D-114); base catalogue v2 on 2026-11-19 (D-115) |
| D19 | 13 validation | The reference designs D1, D2, D2S, D2H are rebuilt from base-catalogue products (TRUMPF 50 / 75 kVA, N2XY 4×16 mm² cable): D2 ratings 75 + 50 kVA instead of 70 + 45 kVA, equal per-unit droop 1 % / 10 %, loads scaled to keep the rating %, cable lines keeping the prototype |Z|. The manuscript's Tabel 4.7 / 4.13 values are the prototype values. | 4.3.8, Tabel 4.7, 4.13 | KONFLIK (user-decided 2026-11-19, Doc 9 D-116); thesis tables to follow |
| D20 | 12 extensions / ADR-017 | Coupling reactor (series RL between an inverter and its bus) as a design element: Line kind REACTOR, Catalogue kind REACTOR, reactor sizing advice RS, reference design D2-LR and the re-based D2S / D2H. The manuscript lists no reactor component. No model equation, state or assumption is added (the reactor is an RL line). | 4.3.8 (reference designs), component list | KONFLIK (user-decided 2026-11-19, spec Q5); supervisor approval recorded 2026-11-19 (Doc 9 D-120); thesis text to follow |
| D21 | 13 validation | Layer 2 of the PSIM validation runs only a tiered subset that tests A2 (tiers A–D: SS-02 D2-LR, SM-01 D2-AB, DR-01 D2-LR, SM-01 D2-LR, SM-01-NLC D2-AB if needed, TS-01 D2-LR optional) with shortened PSIM run ends; layer 1 still runs all eleven cases. | 4.5.3 ("setiap kasus dibandingkan pada dua lapis PSIM") | KONFLIK (user-decided 2026-12-05, supervisor accepts a subset; Doc 9 D-128, Doc 13 §5); thesis text 4.5.3 to follow |
| D22 | 07 / 12 / 13 | Alignment with the skripsi draft v2 (Bab 1–3), `.scratch/alignment-skripsi-v2/report.md`: code changed for the indicator label ("keabsahan belum dikalibrasi", "rentang keberlakuan"), the PHYSICALLY_INADMISSIBLE next step and the report warnings list; every other difference (stepper, hashing order, MCB/MCCB threshold from the user table, method D in duct, B1 in the client, 24-h profile as one M3b, `validation/m5` instead of `mgval`, counts) goes to the thesis text. | draft v2 3.4–3.12, Lampiran C–G | USER-DECIDED 2026-12-03 (Doc 9 D-127); report §E lists the text changes |
| D23 | 13 validation | NRMSE resolution floor (policy v3): for layer 2, Eq. 4.25 divides the RMSE by max(excursion, steady tolerance of the same quantity at p_pre) instead of the excursion alone; raw Eq. 4.25 NRMSE reported beside it. The manuscript defines p_floor only in Eq. 4.24 (steady). Layer-1 verdicts stay under v2. | KONFLIK (user-decided 2026-12-06, grill session; Doc 9 D-133, Doc 13 §6); accepted by the supervisor (user 2026-12-07, Doc 9 D-135); thesis 4.5.3 to state the deviation |
| D24 | 13 validation | Parametric study and boundary test. The study runs the seven 1D sweeps and λ × k_m (861 points, Tabel 4.7 grids); the manuscript's other two 2D sweeps are not run. λ × k_m has no small-signal boundary on D2-LR, so the boundary test runs on reactor reactance k_X × k_m, an axis not in Tabel 4.7 that adds no equation, state or assumption. The cause of the layer-1 shift is attributed to A1 by an offline, test-only model with line dynamics; the model stays quasi-static. | 3.10.3, 3.11, Tabel 3.12, Tabel 4.7 | USER-DECIDED 2026-12-07 (Doc 9 D-136, D-137, D-141 K461, D-146); thesis to state the axis change and report the λ × k_m result as a finding |

## Log

| Date | Change |
|---|---|
| 2026-11-01 | Created; Doc 02, 03, 06, CLAUDE.md and agent rules aligned in the same session. |
| 2026-11-01 | Paket 0 of stage 1.1 (repo): D2, D3, D5, D6, D7 and B7 applied in the repository copies of Doc 04, 05_adr, 08, 09, 10. |
| 2026-11-09 | D13 and D14 added (cable round X10-0, Doc 9 D-100). |
| 2026-11-14 | D15 added: the user decided the workspace plan wins over manuscript 4.3.7 for the UI, stepper removal included. |
| 2026-11-15 | D16 added: S-02 and S-06 retired into the workspace inspector (audit 2026-11-14 decision 4, Phase 7). |
| 2026-11-15 | D17 added: UI/UX audit 2026-11-15 decisions and the two browser-side keeps (PR #12). |
| 2026-11-16 | D13 and D14 user-decided (cable and breaker sizing on by default, PUIL 2011 baseline); D18 added: base catalogue shipped (D-114). |
| 2026-11-19 | D19 added: validation designs tailored to the base catalogue (D-116). |
| 2026-11-19 | K-07 approved by the supervisor (Doc 9 D-117); `feature_cable_sizing` on by default (D-114); base catalogue now 40 entries (D-118); language switch EN/ID done (D-117 K353). D11 set to PARTIAL, D18 updated. |
| 2026-11-19 | D19 note: the catalogue D2 family is small-signal unstable in the engine (cable R/X 19.6); user keeps the cable and validates the instability (Doc 9 D-118, Doc 13 §4, §5). |
| 2026-12-05 | D21 added: layer-2 PSIM subset (D-128). D22 added: skripsi draft v2 alignment (D-127); D4 label note. |
| 2026-12-06 | D23 added: NRMSE resolution floor, policy v3 for layer 2 (D-133). |
| 2026-12-07 | D23: supervisor accepted policy v3 (D-135). |
| 2026-12-08 | D24 added: parametric study scope, boundary-test axis and the offline A1 diagnostic (D-136, D-137, D-141, D-146). |
| 2026-12-23 | D1 checked, no change needed; D8 closed: Doc 11 leaves the public repository (Doc 9 D-171). |
