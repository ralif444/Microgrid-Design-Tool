# Review: structure of the skripsi, Bab 1–5, on draft v3 (mode: undergraduate)

Status: ready-for-human

**Verdict: 🔄 Minor revisions · Overall 7.2/10 (v2-based round 2: 7.1) · Novelty: not re-checked by search (no search tool this session)**

## What was reviewed

- **Bab 1–3:** the author's draft v3 (`Skripsi/naskah/01_draf_v3/`). The review covered:
  - the headings;
  - 1.2–1.6;
  - Tabel 3.1;
  - 3.10.2;
  - 3.11;
  - Lampiran F.6.
- **Bab 4–5:** `outline_bab4_bab5.md` (re-based 2026-12-09).
- **Evidence added on 2026-12-09:**
  - cable hand cases H1–H6;
  - N−1 on D2-LR;
  - engine timings.

**What this review cannot judge.** This is a structure review, so it does not judge the wording, the figures as drawn, or whether the Bab 4 numbers match the text, because Bab 4 is not written yet.

## How it reads

The thesis builds a local web tool that checks early designs of islanded droop-GFM microgrids. The evidence comes in three parts:
- tests and fault injection show the tool behaves as specified (RM1, RM3);
- hand checks, literature cases and two-layer PSIM runs show how far the engine agrees with a comparison model (RM4);
- an 861-point study on D2-LR shows which parameter drives which limit (RM5).

Read this way, it matches the author's intent. v3 says plainly that the study "does not seek a best design" (3.11). Keeping R1 out (D-169) makes that statement true.

## Holistic comparison with the v2-based structure

| Aspect | v2-based (7.1) | v3 now | Better? |
|---|---|---|---|
| Research questions | 6 RMs; RM1 heavy; R1 answered an optimisation goal | 5 RMs, each with one Bab 4 home (Tabel 3.1); no optimisation claim | Yes: tighter chain, nothing claimed beyond scope |
| Bab 4 order | 9 sections in evidence-chain order | 7 sections in RM order (4.2 → RM1/3, 4.3–4.4 → RM4, 4.5 → RM5) | Yes: a reader can find each answer by RM |
| Supporting checks | Mixed into results | Outside the RM chain, verified in 4.2.5 | Yes |
| Planned evidence with no data | R1 PSIM run | none after today (turnaround engine side, H1–H6, N−1 done); only the PSIM run time is missing | Yes |
| Method home for every result | Boundary test and calibration had one | **Boundary test has none in v3 Bab 3** (finding 1) | No: this is the one regression |
| Terms | Mixed | Locked by KAIDAH ("validasi antarmodel", "rentang keberlakuan") | Yes |

**Net:** v3 is better on coherence and on proportionality of its claims. The score rises only slightly because two Bab 3 sections still describe the state before the results (findings 1–2).

## Claims against evidence

| Claim | Where | Evidence | Verdict | Fix |
|---|---|---|---|---|
| Validity ranges of the indicators are set from cases that pass the validation between models | 1.4, 3.6.8, 3.10.4 | H6: 2 PASS / 4 FAIL; no range separates them | **Overstated** | Use the ⟦HASIL⟧ wording: "the indicators are computed and reported; with six cases no range of r_τ or κ could be set, so the app labels them 'keabsahan belum dikalibrasi'." |
| Engine is checked against analytic solutions, literature cases and PSIM | 1.2 RM4, 1.5 | Level 1 (D-129), level 2 three cases (D-130), layers 1–2, boundary test | Partly | 3.10.2 must say three literature cases ran and disclose K411, K413 and K414 |
| Validation layer 2 runs on a tiered subset | 1.1.5, 1.6 | Tiers A–C (D-134) | Supported | Name "tier C" in the ⟦HASIL⟧ sentence |
| Four measurable properties: correctness, diagnostic discrimination, design turnaround, traceability | 1.1.5, 3.1 | Correctness: H3–H5. Discrimination: I1–I8. Traceability: 935/563 REPRODUCED. Turnaround: engine timings (M1 + M2 + M4a ≈ 0.3 s; 861 points 32.5 s) | Partly | Add PSIM layer-1 run time for the same cases, or state the engine time alone (v3 3.10.1 promises the comparison) |
| Supporting checks verified by hand calculation, six cases each | 3.10.2, F.6 | Battery V1–V6 pass (D-111); cable H1–H6 pass (2026-12-09) | Supported | F.6 says battery cases are on D2-AB; the fixture uses `d2.mgproj.json`. Use the design's current name. |
| Effect of design parameters on feasibility and stability | RM5, 3.11 | 861 points, two runs with equal hashes; N−1 | Supported | — |
| N−1 as a static contingency output | Tabel 2.9, Lampiran C | D2-LR: without INV1, INFEASIBLE (49.726 Hz < 49.75 Hz); without INV2, FEASIBLE | Supported | Name N−1 in 3.11 (it is only in Lampiran C now) |

## Findings

1. 🔴 **The boundary test has no method home in Bab 3** (Bab 4 outline 4.4.3; v3 3.10.3 and Tabel 3.12 stop at the case table).
   - Why it matters: the boundary test is the strongest piece of RM4 evidence (all 4 FAIL, the engine optimistic, cause A1). Without a method home, an examiner sees a result with no stated design.
   - It would also undo the "prediction frozen before the run" argument, because the freeze is a method claim.
   - Fix: add a family to 3.10.3 and Tabel 3.12, covering:
     - the axis k_X × k_m on D2-LR;
     - the prediction frozen before any run (D-138);
     - points held out from calibration (D-161);
     - the reading rule;
     - layers 1 and 2.
   - Add one sentence in 3.10.4 that the boundary points are excluded from calibration.
2. 🔴 **3.10.2 is out of date.** It says [22] is excluded and that level 2 is "[PERLU DATA] belum dibangun". The repo ran all three literature cases (D-130).
   - Fix: rewrite it with three cases and the three disclosures:
     - the pass rule was set after the first [45] result (K413);
     - the [22] reading was inferred (K414);
     - the n_q on [20] was interpreted (K411).
   - The handoff names this as step 3.
3. 🟡 **1.4 and 3.6.8 overstate the indicator result** (claims table, row 1). The ⟦HASIL⟧ trigger has fired; apply it.
4. 🟡 **The design-turnaround comparison is half measured.**
   - Engine side measured: `docs/regression/2026-12-09/timing.json`.
   - The PSIM run time for D2-LR M1 and SM-01 was never recorded, and PSIM is not installed on this laptop.
   - Fix: time the two layer-1 runs on the PSIM machine. Or change 3.10.1 to report engine time and the point count only.
5. 🟡 **N−1 is in Bab 4 (4.5.4) but only in Lampiran C of Bab 3.**
   - Fix: one sentence in 3.11: "Satu kontingensi N−1 statis pada D2-LR, satu skenario per *inverter* yang dilepas."
   - The N−1 [PERLU REF] in 2.1.5 is still open.
6. 🟢 **Small naming mismatches:**
   - F.6 places the battery cases on D2-AB, but they run on the D2 catalogue design;
   - Tabel 3.15 still carries three [PERLU DATA: grid] markers that D-141 settled.
7. 🟢 **RM2 → 4.1 only.**
   - 4.1 shows the model is built; its correctness is RM4's.
   - Fix: one sentence in 4.6 that RM2 is answered by 4.1 together with 4.3.

## Questions an examiner will ask

1. Why did the boundary test fail in every case, and what does that mean for using the stability result in design? (4.4.3, A1)
2. The pass rule for literature case [45] was set after its first result. Is level 2 still a fair test? (3.10.2 disclosure)
3. If no validity range could be set, what is the user meant to do with r_τ and κ? (3.6.8, 4.4.4)
4. Losing INV1 breaks the frequency limit on D2-LR. Is the reference design acceptable as an example? (4.5.4)
5. How is "design turnaround" an advantage if PSIM answers a different question? (3.10.1)

## What is strong

- **Predictions frozen before runs:** the boundary-test prediction was frozen before any run, and the cable cases were committed before any run (f61d34f). This method protects every negative result.
- **The RM chain of Tabel 3.1:** with five RMs and seven Bab 4 sections, the chain is now one to one.
- **Results reported as they came out:** 4 FAIL in the boundary test and no calibrated range are reported as results, not hidden. Keep them.

## If you change three things

1. Give the boundary test its method home in 3.10.3, Tabel 3.12 and 3.10.4.
2. Rewrite 3.10.2 with the three literature cases and their disclosures.
3. Apply the fired ⟦HASIL⟧ sentences in 1.4, 3.6.8 and 1.1.5.

## Scorecard

| Dimension | Score | Rationale |
|---|---|---|
| Clarity | 8 `████████░░` | Five RMs, each with one Bab 4 home; terms locked |
| Methodology rigor | 8 `████████░░` | Four-level V&V; frozen predictions; boundary test lacks its Bab 3 text |
| Quantitative soundness | 7 `███████░░░` | 861 points with hash repeat; H1–H6 exact; N−1 on one design only |
| Literature grounding | 7 `███████░░░` | Lean list traced; 2 [PERLU REF] and 2 ⟦CEK⟧ open |
| Novelty | 6 `██████░░░░` | Gap carefully scoped against PowerDynamics.jl [38]; not re-checked by search |
| Reproducibility | 8 `████████░░` | Records, hashes, versions; cross-machine replay not run |
| Impact potential | 7 `███████░░░` | Names the binding limit; the N−1 result shows a real design consequence |
| Argumentation | 7 `███████░░░` | Negative results kept; 1.4 overstated until ⟦HASIL⟧ is applied |
| Structural coherence | 7 `███████░░░` | RM chain one to one; boundary test and 3.10.2 out of step |
| Tone & conventions | 7 `███████░░░` | KAIDAH terms; figure and table numbers pending |
| **Overall** | **7.2** | |

The structure is ready to draft against. Findings 1 and 2 are Bab 3 text fixes with no new runs, and they would lift coherence and argumentation to about 8. The core of the work is the set of results you could have hidden and did not; that is what will carry the defence.
