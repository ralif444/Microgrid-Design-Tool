# Review: structure of the skripsi, Bab I–V (mode: undergraduate)

Status: needs-info (author decides findings 1–3 before drafting)

Reviewed 2026-12-09. Given: the headings and framing text of `Skripsi/Literature Review/Revisi V2/DRAF_TA_Bab1-3_v2.md` (Bab I–III, the newest draft on disk; v3 is not on disk), the planned Bab III edits in `structure.md` part A, and `outline_bab4_bab5.md` (Bab IV–V, with R1 applied, D-168). Structure only: prose, equations and references were not judged, and the existence of references is not checked (that is `citation-check`).

**Verdict: 🔄 Minor revisions · Overall 6.6/10 · Novelty: not re-checked by search this time**

## How it reads

Bab I–III describe a *design-only* thesis: the output is a design specification, Bab IV "Pembahasan Rancangan" holds no implementation or test results, and the PSIM results are put off to a later stage (1.5, 1.6, 3.1, 3.12). Bab IV–V as outlined report a *built and validated* tool: a working app, regression and UAT, PSIM layer 1/2, a boundary test, an indicator calibration and a parametric study with rule R1. A reader of Bab I would therefore not expect Bab IV, and that gap is finding 1.

## Claims against evidence

| Claim | Where | Evidence in the outline | Verdict | Fix |
|---|---|---|---|---|
| Output is a design specification; Bab IV has no implementation or test results | 1.5, 1.6, 3.1, 3.12, Gambar 3.1 | Bab IV reports implementation and tests (H1–H8) | **Contradicted by own outline** | Rewrite as rancang bangun with implementation and validation (finding 1) |
| PSIM test results are a later stage, saran in Bab V | 1.5, 1.6 | Done: REPORT §3–§6 | **Outdated** | Remove from saran; report in Bab IV |
| T1–T6 "merancang …" | 1.3 | Bab IV shows built and tested modules | **Understated** | "Merancang dan mengimplementasikan …, lalu memverifikasi …" for T1–T3, T5; T6 "… dan menjalankan validasi …" |
| T4: best design chosen with R1 | 1.3, 3.10 | H8: k_m 0.25 from 48 candidates | Supported, partly | State "one variable at a time around D2-LR, engine result only" with the claim |
| Manfaat teoretis: assumptions mapped to testable validity indicators | 1.4 | H6: tested, no threshold separates PASS from FAIL | **Partly** | "… indicators that were tested against PSIM; six cases gave no threshold" |
| Manfaat praktis: verification layer downstream of HOMER | 1.4 | Ratings are entered by hand; no HOMER file import exists | **Partly** | "ratings from a techno-economic tool are entered as input" (no import claim) |
| Gap: no tool joins droop PF, constraints/λ, sensitivity, small-signal and transient stability with a PSIM validation framework | 2.10.2 | H1 (whole chain in one app), H4–H6 (framework run) | Supported (within reviewed literature) | Keep the careful wording |
| Out of scope: protection | 1.5 item 2 | Bab IV 4.1.2 shows cable and breaker sizing (Gb 4.4) | **Conflicts** | Finding 4 |
| Profile only as sensitivity scenario, no chronological simulation | 1.5 | Battery check walks a 24-hour profile (Gb 4.5) | **Conflicts, mildly** | Finding 4 |
| Each RM → one Bab IV section 4.1–4.6, RM utama 4.7 | Tabel 3.1 | Outline orders Bab IV by evidence chain, 4.1–4.9 | **Mismatch** | Finding 2 |
| R2, R3 "dibahas pada subbab 4.4" | 3.10 | Not in the outline | **Unsupported** | Finding 5 |

## Findings

1. 🔴 **Bab I–III frame a design-only thesis; Bab IV reports a built and validated one.** 1.5 says "Bab IV memuat pembahasan rancangan … pelaporan hasil pengujian terhadap PSIM diusulkan sebagai tahap lanjutan"; 1.6 says Bab IV "tidak memuat hasil implementasi atau pengujian"; 3.1 and 3.12 evaluate the design by completeness and traceability (K_T, Eq. 3.37) only; Gambar 3.1 ends at "Spesifikasi desain (Bab IV)". This is the proposal framing carried into the skripsi. *Why it matters:* an examiner reads Bab I as the contract; results the method never announced look unplanned, and the strongest work (PSIM, boundary test) has no method home. *Fix:* rewrite 1.3 verbs, 1.5 first paragraph, 1.6 Bab IV/V lines, 3.1 output sentence, Gambar 3.1 (add "implementasi", "pengujian dan validasi", "studi parametrik" before Bab IV), and turn 3.12 into "evaluasi hasil" (K_T becomes the requirement coverage 140/145 of Tabel 4.4).

2. 🔴 **Bab IV order does not follow Tabel 3.1.** Tabel 3.1 promises one Bab IV section per RM (4.1 = RM1 … 4.6 = RM6, 4.7 = RM utama); the outline orders by evidence chain (implementation, app verification, engine verification, layer 1, layer 2, boundary, calibration, parametric, discussion). *Why it matters:* the one-to-one RM → result → K chain is the backbone the draft itself sets (3.12 consistency check four). *Fix, recommended:* order Bab IV by RM and let the evidence sit where it answers: 4.1 RM1 (app, walkthrough, tests, injections, reproducibility, UAT); 4.2 RM2 M1 (hand checks, literature cases, steady-state PSIM rows); 4.3 RM3 M2 (constraint check, λ_c/λ_s, sizing on D2-LR and D2H); 4.4 RM4 (parametric study, R1, R2/R3 note); 4.5 RM5 M4 (small-signal and transient PSIM rows, boundary test, indicator calibration); 4.6 RM6 M5 (framework as run: layers, policies v2/v3, attribution F1–F4, changes against the plan); 4.7 discussion and limitations. *Alternative:* keep the evidence-chain order and rewrite Tabel 3.1's "Hasil" column to it, with Tabel 4.16 mapping back. The first needs no change to Bab III and keeps K1–K6 clean.

3. 🟡 **Bab III still describes plan values that changed.** Tabel 3.10 lists D2 with 70/45 kVA inverters and no D2-LR/D2-AB/D2-LF (the outline's case is D2-LR, catalogue 75/50 kVA); Tabel 3.7 sweep ranges are "[PERLU DATA]" (now Tabel 4.7 grids, D-141); Tabel 3.14 names TOL-POLICY-V1 and PSIM step 10⁻⁵ s (used: policies v2/v3, 2.5 and 1.25 µs reruns); 3.9 says M5 runs "untuk rancangan terpilih" (no PSIM run of k_m 0.25 exists). `structure.md` part A covers none of these four. *Fix:* add them to part A, each with its record (D-116/D-118–D-120, D-141, D-123/D-133, D-161, D-168), or report them in 4.9.2 "Perubahan terhadap rancangan" and keep Bab III as planned with a forward pointer. Do one of the two consistently.

4. 🟡 **Extensions sit outside the stated scope.** 1.5 puts "proteksi" out of scope and allows only inverter kVA and BESS energy from autonomy hours as sizing, yet Bab IV shows cable and breaker sizing (Gb 4.4), coupling-reactor sizing and a 24-hour battery walk (Gb 4.5). *Fix:* one paragraph in 1.5 naming the app-side extensions (cable and overload-device selection from PUIL 2011 tables, reactor sizing, battery adequacy) as supporting features without new model equations (Doc 12 §1), and move Gb 4.4 to the appendix; or drop them from the main text.

5. 🟡 **Promised items with no place.** R2 and R3 "dibahas pada subbab 4.4" (3.10); hand-calculation example "disajikan lengkap … pada Bab IV" (3.12) appears only as a one-row table; the UAT reported in 4.2.4 has no method in Bab III. *Fix:* a half-page in the RM4 section on why R1 over R2/R3 (R3 needs a rating sweep; k_S changed nothing, D-141 K463); a worked hand calculation of D2 M1 (49.87736 Hz) in the RM2 section; one paragraph and the case table of `docs/UAT_SCRIPT.md` in 3.11.

6. 🟡 **The R1 result needs its frame next to it.** Candidates are one-variable-at-a-time variations of D2-LR, the winner moves the binding limit from frequency to bus voltage, and the engine is optimistic near weakly damped boundaries (4.6). *Fix:* present R1 after the boundary test or forward-reference it, and state the three limits of D-168 K552 in the same paragraph; if time allows, one PSIM SS + SM run of k_m 0.25 closes the L9 promise.

7. 🟢 **Bab V saran list drifts from 1.5.** 1.5 says the out-of-scope items "dicatat sebagai saran pada Bab V", and 1.6 lists PSIM reporting as saran. The outline's 5.2 lists six suggestions from the limitations but not the 1.5 items. *Fix:* 5.2 = limitations-driven items, then one sentence pointing to the 1.5 out-of-scope list; drop the PSIM saran.

8. 🟢 **Bab II has no home for the software side Bab IV leans on.** Bab IV 4.1 reports architecture, Engine Port, tests and reproducibility; Bab II 2.8 covers design tools, not software verification theory (register S-07 still open). *Fix:* a short 2.8.x on verification and reproducibility practice in scientific software, with sources; or keep Bab IV 4.1 descriptive and cite Bab III 3.4/3.13 only.

9. 🟢 **Diagrams are Mermaid placeholders** (Gambar 3.1, 3.2, 3.3). The drawn versions exist in `docs/figures/` (validation-chain, request-pipeline, analysis-types). *Fix:* swap them in, and update Gambar 3.1 per finding 1.

## Questions an examiner will ask

1. Bab I says the output is a design; why does Bab IV report an implemented app and PSIM results, and where is that method?
2. The engine fails all four boundary cases; why should a designer trust its λ_c and ζ_min ranking in the parametric study?
3. R1 picks k_m 0.25; would PSIM agree, and does a smaller P–f droop hurt power sharing or anything R1 does not measure?
4. What does the validity indicator tell the user if no threshold exists?
5. Why are cable and breaker sizing in a thesis that puts protection out of scope?

## What is strong

- The evidence chain: pre-registered predictions, held-out boundary points, per-case verdicts with no aggregate score, and every FAIL with a stated cause. Protect this; it is what lifts the work above a "tool demo".
- Honest negative results (boundary 4/4 FAIL, no indicator threshold) reported with their reading, and a limitations list that matches them.
- Traceability and reproducibility: hashes, replay of 563 cited records, 140/145 requirements tested; few undergraduate theses can show this.
- R1 stated before the sweep and applied as stated, with runners-up reported.

## If you change three things

1. Reframe Bab I–III from design-only to design, implementation and validation (finding 1).
2. Order Bab IV by RM1–RM6 so Tabel 3.1 holds (finding 2).
3. Update the Bab III plan values or route them to 4.9.2, one way only (finding 3).

## Scorecard (structure only)

| Dimension | Score | Rationale |
|---|---|---|
| Clarity | 7 `███████░░░` | Clear chapter roles and RM/T/K labels; Bab IV title and 1.6 description contradict the outline |
| Methodology rigor | 7 `███████░░░` | Four-level test hierarchy, pre-registration, R1 stated beforehand; UAT and boundary-test method missing from Bab III |
| Quantitative soundness | 7 `███████░░░` | Per-case metrics, multiple designs, repeated sweeps with equal hashes; R1 on one-at-a-time candidates only |
| Literature grounding | 7 `███████░░░` | 49 reviewed papers, structured ledger, gap table; software-verification theory thin (S-07) |
| Novelty | 6 `██████░░░░` | Gap claim carefully scoped to reviewed literature; not re-checked by search in this review |
| Reproducibility | 8 `████████░░` | Hashes, replay, figure data from records; Bab III still has [PERLU DATA] and ⟨ISI⟩ fields |
| Impact potential | 6 `██████░░░░` | Practical role (check before detailed simulation) stated; HOMER link overstated |
| Argumentation | 7 `███████░░░` | Limitations strong and specific; 1.4 benefits overreach the indicator result |
| Structural coherence | 4 `████░░░░░░` | Bab I–III promise a design-only thesis; Bab IV order breaks Tabel 3.1; R2/R3 and UAT have no place |
| Tone & conventions | 7 `███████░░░` | Consistent labels and units; Mermaid figures to replace |
| **Overall** | **6.6** | |

The hard part is already done: the results are rigorous, and the problems are almost all in how Bab I–III announce them. Fix the framing and the Bab IV order, and the structure will carry the evidence it now holds.
