# Outline: Bab I–III aligned to the Bab IV–V outline

> **Superseded 2026-12-09.** Built on draft v2 (15-10) and the seminar manuscript. The author's draft v3 (`Skripsi/naskah/01_draf_v3/`, 05–06-12) is the working text; Bab 4–5 follow `outline_bab4_bab5.md`, references follow `references_audit.md`. Kept for history only.

Status: wontfix (superseded by draft v3)

Drafted 2026-12-09. Base: draft v2 (`Skripsi/Literature Review/Revisi V2/DRAF_TA_Bab1-3_v2.md`, 2026-10-15), the newest skripsi Bab I–III on disk. Target: `outline_bab4_bab5.md` (evidence-chain order, decided 2026-12-09). The detailed text changes already listed in `structure.md` part A and `.scratch/alignment-skripsi-v2/naskah_changes.md` (B2–B16, I2, I3) stay valid and are referenced here, not repeated. Structure only; no prose drafted. Every value comes from the record named.

**Keep** = section stays as in v2 · **Change** = same place, new content or framing · **New** = section added.

## The one framing change

v2 is written as a design-only thesis: the output is a design specification, Bab IV discusses the design, and PSIM results are put off to a later stage (1.5, 1.6, 3.1, 3.12, Gambar 3.1). The work delivered a built tool, its verification and validation, and a parametric study with rule R1. From here on, the research type stays *rancang bangun* (design and development), and its output is **the design, the implemented tool, and the results of its verification and validation**. Every Change row below follows from this.

## Bab I Pendahuluan

| Section | Status | Content after alignment | Source |
|---|---|---|---|
| 1.1.1–1.1.6 Latar belakang | Keep | Problem, remote areas, causes, available solutions, need for a design aid, gap. 1.1.5 may add one sentence that the tool is built and tested, not only specified. | v2 |
| 1.2 Rumusan masalah | Change | Main question: "Bagaimana rancangan **dan implementasi** alat bantu … beserta **hasil** verifikasi dan validasinya?" RM1: needs, workflow, architecture **and how the implementation is verified**. RM2, RM3, RM5: "… dirancang, diimplementasikan, dan diverifikasi". RM4: keep (influence of parameters, best design by a rule stated beforehand). RM6: "… dirancang, dan sejauh mana model sesuai dengan PSIM, beserta penyebab selisihnya". | Bab IV H1–H8 |
| 1.3 Tujuan | Change | T1 merumuskan **dan mengimplementasikan** … serta memverifikasinya; T2, T3, T5 merancang **dan mengimplementasikan** …; T4 unchanged; T6 merancang **dan menjalankan** validasi M5 terhadap PSIM lapis 1 dan 2. The "Keluaran penelitian" paragraph: design, implemented app with engine, test and validation results, evidence package. | as above |
| 1.4 Manfaat | Change | Teoretis: the assumption → indicator mapping **tested** against PSIM; six cases give no threshold yet, which is itself the finding (H6). Praktis: ratings from a techno-economic tool such as HOMER are **entered** as input (no file import is claimed); the tool checks them before detailed circuit simulation. | REPORT §6; D-159 |
| 1.5 Ruang lingkup dan batasan | Change | Para 1: rancang bangun with implementation, verification and offline PSIM validation; period ⟨author⟩; computational only, Windows 11 PC; representative test configurations (reference designs), no real site. Para 2 (subject): keep. **New para:** app-side supporting checks (cable and overload-device selection from user-supplied PUIL 2011 tables, coupling-reactor sizing, battery adequacy over a 24-point load profile) add no equation, state or assumption to the model (Doc 12 §1). Tabel 1.1 A1–A6: keep. Out-of-scope list: item 2 "proteksi" → "studi proteksi (koordinasi, hubung singkat)"; "tanpa simulasi kronologis" stays, with the note that the battery check walks the 24 profile points as independent steady states. | `docs/LIMITATIONS.md` S1–S5, A7–A9; D-100; ADR-014, ADR-015, ADR-017 |
| 1.6 Sistematika penulisan | Change | Bab IV "Hasil dan Pembahasan": implementation, verification of the app and the engine, PSIM validation, boundary test, indicator calibration, parametric study with R1, discussion and limitations. Bab V: K1–K6 answering RM1–RM6, saran from the limitations and the out-of-scope list. Drop "PSIM reporting" as saran. | outline_bab4_bab5 |

## Bab II Dasar teori

| Section | Status | Content after alignment | Source |
|---|---|---|---|
| 2.1–2.6 | Keep | Microgrid and GFM, droop, reduced-order models, droop power flow, constraints and λ margins, stability. Check that every symbol Bab IV uses is defined here: k_m, k_n, k_X, k_R, τ, r_τ, κ, r_in, ε_X, λ_c, λ_s, ζ_min. | v2 |
| 2.4.5 Referensi kasus uji | Change | The three Level-2 literature cases as used: Abdelaziz 2013 six-bus, Bayat 2022 seven-bus Case 1, Hameed 2019 33-bus Test 3 (manuscript numbers [20], [45], [22]; new list [20], [21], [22], see `references_audit.md`). | D-130; structure.md A 3.10.2 |
| 2.7 Standar dan acuan | Change | Add 2.7.x PUIL 2011 (SNI 0225:2011) as the table basis of the cable and overload-device check, and why PUIL 2011 although PUIL 2020 is the mandatory edition. | K-08; D-100 K259 |
| 2.8 Alat bantu desain | Change | Add 2.8.x on verification and reproducibility practice for engineering software (test seams, fault injection, result hashing and replay), so Bab IV 4.1–4.2 has a theory home. Needs sources: [PERLU REF], register S-07. | S-07 |
| 2.8.y Kecukupan baterai (short) | New, optional | Battery bank energy from modules, power part, autonomy over a profile, only as far as the app uses it. Sources from the battery feature docs, checked first. Skip if 1.5 names the battery check as a supporting feature only. | `docs/BESS_FEATURE_GUIDELINES.md` (sources to verify) |
| 2.9 Praktik validasi | Change | Add 2.9.x: prediction stated before the comparison and held-out test points (the boundary-test logic), and why a pass rule set after seeing data must be disclosed. Sources: [PERLU REF]. | D-136 – D-138 |
| 2.10 Studi literatur, 2.10.2 celah | Keep | The gap stays as worded (scoped to the reviewed literature); Bab IV H1 and H4–H6 now support it. | v2 line 660 |
| 2.11 Kerangka pemikiran | Change | Extend the chain past "design" to implementation → verification → validation → parametric study and selection → limits of validity. | outline_bab4_bab5 |
| 2.12 Definisi operasional | Change | Add: PASS/FAIL per tolerance policy v2/v3; critical k_X (bracket from bisection); "validity not yet calibrated"; candidate for R1 (one sweep point at λ = 1); REPRODUCED. | REPORT §1–§6; D-168 K550 |

## Bab III Metodologi

| Section | Status | Content after alignment | Source |
|---|---|---|---|
| 3.1 Jenis dan desain | Change | Output sentence per the framing change. Gambar 3.1 redrawn: literature → requirements → models and options → design → **implementation (stages 1.1–1.5)** → **verification and validation (1.6)** → **parametric study and R1** → evaluation → Bab IV. Tabel 3.1 "Hasil" column: RM1 → 4.1, 4.2; RM2 → 4.3 + steady-state rows of 4.4/4.5; RM3 → 4.3; RM4 → 4.8; RM5 → 4.6, 4.7 + dynamic rows of 4.4/4.5; RM6 → 4.4, 4.5; RM utama → 4.9. | outline_bab4_bab5 |
| 3.2 Diagram alir | Change | Keep the parameter loop; L9 runs PSIM on the **validation cases**; the R1-selected design has no PSIM run (stated as a limit). Draw.io version replaces Mermaid. | D-168 K552 |
| 3.3 Studi literatur | Keep | — | v2 |
| 3.4 Perumusan kebutuhan | Change | Requirement set as built: 145 requirements with MoSCoW priority, the coverage matrix as the traceability instrument. Architecture: system context, layers with the Engine Port, request pipeline, data model, analysis types, information architecture (Gambar 3.a–3.f). B2, B3, B15, B16. | `docs/regression/coverage_matrix.md`; naskah_changes |
| 3.5 Sistem, asumsi, konvensi | Keep | A1–A6 unchanged. | v2 |
| 3.6.1–3.6.4 M1–M4 | Keep | Equations unchanged; B7, B10 notes. | naskah_changes |
| 3.6.5 M5 | Change | Tolerance policy v1 → v2 (layer 1) and v3 (layer 2), with dates; comparison start 0.5 ms / 0.55 s; declared numerical aids; the A1 diagnostic as a test-only offline model. | D-121, D-123, D-131, D-133, D-134, D-146 |
| 3.6.6 Fitur pendukung | New | One short subsection: cable and overload-device check (Gambar 3.i), battery adequacy (Gambar 3.j), reactor sizing; no new model equation. B4, B5. | ADR-014, ADR-015, ADR-017 |
| 3.7 Pemilihan opsi | Keep | — | v2 |
| 3.8 Variabel dan studi kasus | Change | Tabel 3.7 ranges = the sweep grids actually run (λ 0.50–4.50 step 0.05; k_m, k_n {0.25 … 4}; τ 0.01–0.20 s; k_R {0.5 … 16}; V* 0.98–1.05; k_S 0.6–1.6). Tabel 3.10 = the catalogue reference designs D1, D2-LR, D2-AB, D2-LF, D2S, D2H (75/50 kVA, N2XY 4×16), D2-LR as the main case. Variabel kontrol: study limits of the guided example, named as settings, not standards. | D-136, D-141; D-116, D-118 – D-120 |
| 3.9 Prosedur | Change | L1–L11 as run: seven 1D sweeps (132 points), λ × k_m (729), k_X × k_m (549), each run twice with equal hashes; PSIM time step 10 µs with 2.5 / 1.25 µs reruns for F2/F4; durations as run. | D-136, D-137, D-141 K463; REPORT §7 |
| 3.10 Kriteria R1 | Change | Keep R1 as stated; add the candidate set (six design-variable sweeps at λ = 1, λ sweep excluded), the tie band (one λ grid step, 0.05), and screen (d) not applicable (no TS disturbance declared). R2/R3: point to the discussion in Bab IV 4.8. | D-168 K550 |
| 3.11 Perancangan pengujian | Change | Add, in the order of Bab IV: app verification (test suites per seam, injection catalogue I1–I8 with I2/I3 per naskah_changes, replay of RunRecords); Level 2 literature cases with the pass rule disclosed as set after [45]; layer 2 as a tiered subset; **boundary test** (prediction frozen first, held-out points, bisection on k_X × k_m); **indicator calibration WP-1** (six cases, boundary points never used for calibration). Gambar 3.3 = `validation-chain.png`. | structure.md A 3.10.1 – 3.10.4 |
| 3.12 Metode evaluasi | Change | Rename "Metode evaluasi hasil": requirement coverage (K_T → tested / exception / missing); per-case verdicts with no aggregate score; attribution to causes (1)–(6); hand calculation kept and shown in Bab IV 4.3. | REPORT §7; Doc 13 §9 |
| 3.13 Spesifikasi | Change | Fill: Python 3.13; FastAPI 0.162.0, Pydantic 2.14.2, Uvicorn 0.54.0, NumPy 2.5.4, SciPy 1.18.1; Node 26.7.0, Next.js 16.4.3, React 19.3.1, TypeScript 5.9.3; engine mgengine 0.5.0; Google Chrome (latest stable). Remove pandas and sqlalchemy (not used; no database). Tolerance policy v2/v3; PSIM step as 3.9. PSIM version and licence, computer model, CPU and RAM: ⟨author⟩. Diagrams: draw.io. | `backend/pyproject.toml`, `uv.lock`, `frontend/package.json`; alignment report |
| 3.14 Etika | Keep | AI-use disclosure still waits on the faculty rule (register S-10). | S-10 |

## Figures for Bab I–III (all drawn, `docs/figures/`)

| Gambar | Content | File | Section |
|---|---|---|---|
| 3.1 | Research cycle (to redraw per 3.1) | — (Mermaid in v2; draw.io to make) | 3.1 |
| 3.2 | Research flow with parameter loop | — (Mermaid in v2; draw.io to make) | 3.2 |
| 3.3 | Verification and validation chain | `validation-chain.png` | 3.11 |
| 3.a | System context | `system-context.png` | 3.4 |
| 3.b | Layered architecture, Engine Port | `layered-architecture.png` | 3.4 |
| 3.c | Request pipeline | `request-pipeline.png` | 3.4 |
| 3.d | Data model | `data-model.png` | 3.4 |
| 3.e | Analysis types and dependencies | `analysis-types.png` | 3.4 |
| 3.f | Information architecture | `information-architecture.png` | 3.4 |
| 3.g | Workspace anatomy, annotated | `app/3g_workspace_annotated.png` | 3.4 |
| 3.i | Cable and breaker sizing flow | `cable-sizing-flow.png` | 3.6.6 |
| 3.j | Battery adequacy flow | `battery-flow.png` | 3.6.6 |

Appendix: `analysis-sequence.png` (L.6), `repo-tree.png` (L.7).

## Open for the author

1. Period of the work, PSIM version and licence, computer model, CPU and RAM (1.5, 3.13).
2. Sources for 2.8.x and 2.9.x found and verified (`references_audit.md`); five items there still to confirm. Recommend skipping 2.8.y.
3. Gambar 3.1 and 3.2 still to be drawn.
4. Faculty rule on AI use (3.14, S-10).
