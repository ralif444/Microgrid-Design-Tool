# Review: structure of the skripsi, Bab I–V, round 2 (mode: undergraduate)

> **Superseded 2026-12-09.** Built on draft v2 (15-10) and the seminar manuscript. The author's draft v3 (`Skripsi/naskah/01_draf_v3/`, 05–06-12) is the working text; Bab 4–5 follow `outline_bab4_bab5.md`, references follow `references_audit.md`. Kept for history only.

Status: wontfix (superseded by draft v3)

Reviewed 2026-12-09 after the alignment. Given: `outline_bab1-3.md` (Bab I–III aligned from draft v2) and `outline_bab4_bab5.md` (Bab IV–V, evidence-chain order, R1 applied, D-168). Structure only: no prose, equations or references were judged, and reference existence is not checked (that is `citation-check`). Novelty was not re-checked by literature search (no search tool for it in this session).

**Verdict: 🔄 Minor revisions · Overall 7.1/10 (round 1: 6.6) · Novelty: not re-checked by search**

**Update after the review (user 2026-12-09):** the UAT is internal only and is not part of the thesis; it is removed from Bab III 3.11 and Bab IV. Finding 1 is resolved: 4.1–4.2 are cut to about 6 pages, the main text keeps four app figures (Gb 4.1–4.4) and the appendix only the screens the text refers to. Tables and figures are renumbered without gaps.

## Round 1 findings, now

| # | Round 1 finding | Now |
|---|---|---|
| 1 | Bab I–III frame a design-only thesis | Resolved in the outline: RM, T, 1.4–1.6, 3.1, Gambar 3.1, 3.12 reframed |
| 2 | Bab IV order breaks Tabel 3.1 | Resolved: evidence-chain order kept, Tabel 3.1 "Hasil" column rewritten, Tabel 4.16 walks back RM1–RM6 |
| 3 | Bab III plan values outdated | Resolved: 3.6.5, 3.8, 3.9, 3.13 carry the values as run |
| 4 | Extensions outside scope | Resolved: 1.5 paragraph, 3.6.6 |
| 5 | R2/R3, hand calculation, UAT method had no place | Resolved: 4.8, 4.3; UAT dropped from the thesis (internal only) |
| 6 | R1 result needs its frame | Partly: limits stated in 4.8; see finding 2 below |
| 7 | Saran drift | Resolved: 5.2 points to 1.5 |
| 8 | No theory home for the software side | Partly: 2.8.x added, sources still [PERLU REF] (finding 4) |
| 9 | Mermaid diagrams | Open: Gambar 3.1 and 3.2 still to draw |

## How it reads

A reader of the aligned structure now expects what Bab IV delivers: a droop-microgrid design aid that is built, tested as software, checked against hand calculations and the literature, compared with PSIM on two layers, probed at its stability boundary, and used for a parametric study that ends in a selected design. The story is consistent from RM to K. The remaining weaknesses are balance and the links between the validation result and the R1 selection.

## Claims against evidence (aligned structure)

| Claim | Where | Evidence | Verdict | Fix |
|---|---|---|---|---|
| Design and implementation with V&V results | 1.2, 1.3, 1.6 | H1–H8 | Supported | — |
| Assumption → indicator mapping tested | 1.4 | H6: tested, no threshold | Supported as reworded | — |
| Ratings from a techno-economic tool as input | 1.4 | Entered by hand | Supported as reworded | — |
| Best design among case studies by R1 | T4, 3.10 | H8: one variable at a time around D2-LR | **Partly** | "best among the 48 one-variable candidates around D2-LR" in T4's answer (4.9.1, K4) |
| Supporting checks add no equation, state or assumption | 1.5, 3.6.6 | Doc 12 §1; ADR-014/015/017 | Supported | — |
| RM3: constraint check, initial sizing, loading margin | 1.2, 4.3 | M2 on D2-LR and D2H; sizing advice only as "Advice ready" | **Partly** | Report the sizing advice values from the D2-LR record in Tabel 4.9a |
| Gap: no tool joins the chain with a PSIM framework | 2.10.2 | H1, H4–H6 | Supported (within reviewed literature) | — |

## Findings

1. ✅ (resolved, see update) 🟡 **RM1 takes about a third of Bab IV.** 4.1 + 4.2 plan 9 of about 31 pages (implementation, walkthrough, tests, injections, reproducibility, UAT), against 2.5 for the parametric study (RM4). An electrical-engineering examiner may read the thesis as a software project with power-systems examples. *Fix:* cap 4.1–4.2 at about 6 pages: walkthrough figures Gb 4.1–4.6 as one 2×3 panel or two pairs, UAT as a one-table summary with the full sheet in the appendix, injections as Tabel 4.5 plus one screenshot pair instead of three.

2. 🟡 **R1 selects on the quantity the boundary test says is least reliable.** On the λ_c plateau (k_m ≤ 0.7, all 3.019) the tie is broken by ζ_min, and 4.6 shows the engine is optimistic in σ near weakly damped boundaries. The selected point (ζ_min 0.476) lies far from that region, which protects the choice, but the outline does not say so. *Fix:* in 4.8 one sentence: the winner and its runners-up all have ζ_min ≥ 0.27, far from the region where the engine error was measured; and add the PSIM run of k_m 0.25 (SS-01-type steady state plus SM-01 small-signal) if time allows, as 5.2 item 7 already names.

3. 🟡 **RM2 and RM5 evidence is split across 4.3–4.7.** The layer-1 and layer-2 tables mix M1 (steady-state) and M4 (dynamic) rows; Tabel 3.1 points to "rows of 4.4/4.5". A reader answering RM5 must assemble it. *Fix:* add a column "Modul (M1/M4)" to Tabel 4.10 and 4.11, and open 4.9.1 with Tabel 4.16 so each RM's evidence is gathered in one place.

4. 🟡 **New theory subsections have no sources yet.** 2.8.x (software verification and reproducibility), 2.9.x (pre-registered prediction and held-out points) and the optional 2.8.y (battery) are marked [PERLU REF]. A theory section without sources is worse than none. *Fix:* find two to four sources each before drafting; if none fit, drop 2.8.y and fold 2.9.x into 3.11 as method justification.

5. 🟢 **RM3's sizing result has no number in the outline.** The outline has no value for it yet. *Fix:* report the inverter-plan advice for D2-LR (unit count and rating) from its RunRecord in Tabel 4.9a.

6. 🟢 **The reactor remedy is a result without a home.** The coupling-reactor sizing (internal test UAT-06) turns the unstable D2-AB into a stable design (1.387 % of base impedance, ζ_min 0.218). It links D2-AB and D2-LR, the two designs the validation leans on. *Fix:* one paragraph in 4.1.2 or 4.3, or name D2-LR's origin in 3.8.4.

7. 🟢 **Housekeeping.** The "3.a–3.j" figure ids need final numbering; Gambar 3.1 and 3.2 still to draw; author fields in 1.5 and 3.13 (period, PSIM version and licence, computer).

## Questions an examiner will ask

1. The engine fails all four boundary cases; why trust its ζ_min to break the R1 tie?
2. Is k_m 0.25 a good design, or only the best of one-at-a-time changes? What about combinations?
3. What does a user do with "validity not yet calibrated"?
4. How much of this is electrical engineering and how much software engineering?
5. Why PUIL 2011 when PUIL 2020 is mandatory?

## What is strong

- One consistent story from RM to K, with each research question answered by a named section and a named conclusion.
- The validation design: predictions frozen before runs, held-out boundary points, per-case verdicts, every FAIL attributed, negative results reported as findings.
- R1 stated before the sweeps and applied as stated, with runners-up and screened-out points.
- Reproducibility: hashes, replay of the cited records, figure data generated from records.

## If you change three things

1. Trim RM1 in Bab IV to about 6 pages, rest to the appendix (finding 1).
2. Tie the R1 selection to the boundary-test result in one sentence, and run PSIM on k_m 0.25 if time allows (finding 2).
3. Source or drop the new Bab II subsections before drafting (finding 4).

## Scorecard (structure only)

| Dimension | Score | Rationale |
|---|---|---|
| Clarity | 7 `███████░░░` | Clear chapter roles, RM/T/K labels and section map; some evidence split across sections |
| Methodology rigor | 8 `████████░░` | Four-level hierarchy, boundary test and calibration all have a method home; R1 stated beforehand |
| Quantitative soundness | 7 `███████░░░` | Per-case metrics, repeated sweeps with equal hashes; R1 on one-variable candidates only |
| Literature grounding | 7 `███████░░░` | 49 reviewed papers and gap table; new subsections unsourced |
| Novelty | 6 `██████░░░░` | Gap carefully scoped; not re-checked by search |
| Reproducibility | 8 `████████░░` | Versions filled, records and hashes; a few author fields open |
| Impact potential | 7 `███████░░░` | A design aid that names its binding limit and a selected design with its margin |
| Argumentation | 7 `███████░░░` | Limitations specific; R1–validation link not yet stated |
| Structural coherence | 7 `███████░░░` | RM → section → K holds; RM1 share heavy |
| Tone & conventions | 7 `███████░░░` | Consistent labels and units; figure numbering pending |
| **Overall** | **7.1** | |

The structure now carries the work honestly: what Bab I promises, Bab IV delivers and Bab V concludes. The three changes above are about weight and one missing link, not about the evidence itself.
