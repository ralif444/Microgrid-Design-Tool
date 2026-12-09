# Proposal: closing the ⟦HASIL⟧ markers in draft v3 (1.1.5, 1.4, 1.6, 3.6.8, 3.10.3)

Status: needs-info (the author approves, edits or rejects each item; not yet applied to the draft)

**What has fired:** each ⟦HASIL⟧ marker waits on a result that is now known.

| Trigger | Outcome | Source |
|---|---|---|
| Layer 2 tiers | Every tier of the subset ran, including the optional TS-01 on D2-LR | D-134, D-135 K442 |
| Indicator calibration | 2 PASS, 4 FAIL in six cases; no r_τ or κ separates them; r_in validated at one value (0.00796) only, rule set after the data | D-159, D-161, REPORT §6 |
| Level 2 | Ran, three cases | D-130 (3.10.2 already applied) |
| Cable H1–H6 | 6/6 pass | D-170 K555 (F.6 already applied) |
| Modules tested | Every listed analysis has tests. The 5 requirements without a test are process items or deferred settings, not analyses (coverage matrix) | `docs/regression/coverage_matrix.md` |

## 1. Subbab 1.1.5, paragraph 2

**Current:**
> Validasi memakai model rata-rata PSIM pada seluruh kasus dan model pensakelaran pada subset kasus yang menguji asumsi *inverter* ideal ⟦HASIL: sebutkan tingkat terakhir lapis 2 yang dijalankan⟧.

**Proposed:**
> Validasi memakai model rata-rata PSIM pada seluruh kasus dan model pensakelaran pada subset bertingkat yang menguji asumsi *inverter* ideal, dan seluruh tingkat subset tersebut dijalankan.

**Why:** the trigger fired with the full subset, and "subset bertingkat" matches the term in 1.6 and 3.9.3.

## 2. Subbab 1.4, paragraph 1 (theoretical benefit)

**Current:**
> Tiga indikator pemisahan skala waktu dan satu indikator galat reaktansi diimplementasikan, dan rentang keberlakuannya ditetapkan dari kasus yang lulus validasi antarmodel terhadap PSIM ⟦HASIL: …⟧.

**Proposed:**
> Tiga indikator pemisahan skala waktu dan satu indikator galat reaktansi diimplementasikan dan dilaporkan pada setiap hasil stabilitas. Pada enam kasus kalibrasi terhadap PSIM, tidak ada nilai $r_\tau$ maupun $\kappa$ yang memisahkan kasus lulus dari kasus gagal, sehingga rentang keberlakuan belum dapat ditetapkan dan aplikasi tetap memberi label "keabsahan belum dikalibrasi". Temuan ini menunjukkan bahwa, pada rancangan acuan, rasio skala waktu saja belum cukup untuk menandai batas keberlakuan model tereduksi.

**Why:**
- The original claim of ranges set is now false (review, claims table row 1).
- The last sentence keeps a theoretical contribution, but as a negative finding limited to the six cases. That stays inside KAIDAH 14.
- r_in is not named, because one value gives no range.
- ε_X is not given a range claim.
- This is the one result stated in Bab 1. Manfaat is written after the results anyway, and the alternative is a benefit the thesis cannot deliver.

## 3. Subbab 1.6, paragraph 3

**Current:**
> … serta stabilitas sinyal kecil dan transien ⟦HASIL: sesuaikan dengan modul yang teruji⟧.

**Proposed:**
> … serta stabilitas sinyal kecil dan transien. Seluruh kemampuan tersebut diuji otomatis, sedangkan validasi antarmodel terhadap PSIM mencakup aliran daya serta stabilitas sinyal kecil dan transien.

**Why:**
- The list stays as it is, because every module is built and tested.
- The added sentence separates "tested" from "validated against PSIM". Sensitivity, sweep, scenario and the 2D envelope reuse M1, M2 and M4 but have no PSIM case. Without this sentence, a reader could take the whole list as validated.

## 4. Subbab 3.6.8, paragraph on calibration

**Current:**
> Literatur yang ditinjau tidak menyediakan ambang untuk indikator semacam ini, sehingga rentang keberlakuannya ditetapkan dari selisih mesin terhadap PSIM (Subbab 3.10.4) ⟦HASIL: bila kalibrasi batal, indikator dilaporkan tanpa rentang⟧. Sebelum kalibrasi, keluaran M4 berlabel "keabsahan belum dikalibrasi" dan dibaca sebagai pembanding antarrancangan.

**Proposed:**
> Literatur yang ditinjau tidak menyediakan ambang untuk indikator semacam ini, sehingga rentang keberlakuannya dicari dari selisih mesin terhadap PSIM (Subbab 3.10.4). Selama rentang itu belum ditetapkan, keluaran M4 berlabel "keabsahan belum dikalibrasi" dan dibaca sebagai pembanding antarrancangan.

**Why:**
- Bab 3 is the design, so it states the procedure without the outcome; the outcome is in 4.4.4.
- "dicari" (sought) replaces "ditetapkan" (set), so the sentence stays true now that no range was set.
- "Selama … belum ditetapkan" replaces "Sebelum kalibrasi", because the label stays after calibration.

## 5. Subbab 3.10.3, last paragraph

**Current:**
> Lapis 2 hanya mempersempit kemungkinan tersebut ⟦HASIL: bila lapis 2 batal, …⟧.

**Proposed:**
> Lapis 2 hanya mempersempit kemungkinan tersebut.

**Why:** layer 2 ran, so the fallback is not needed.

## 6. Marker bookkeeping

- **Header of part 1, the ⟦HASIL⟧ legend line:** append "Seluruh pemicu telah diputuskan pada 09-12-2026; tidak ada penanda ⟦HASIL⟧ yang tersisa."
- **Catatan Draf A:** remove the ⟦HASIL⟧ row.
- **Catatan Draf E:** one log row.

**Not touched:** 1.4 paragraph 2 (practical benefit) and the RM/T text. They make no claim the results contradict.
