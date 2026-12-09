# Proposal: revision of 3.10.2 Verifikasi Perhitungan (draft v3, part 4)

Status: done (applied to draft v3 on 2026-12-09 as proposed: decision A (a), decision B (a), follow-on edits C made; the A4 sentence corrected to [22] and [45], following Tabel 1.1)

**Sources:**
- register: D-49 K31, D-64, D-129, D-130 (K410–K414), D-111, D-170 (K555);
- `validation/REPORT.md` §1–§2;
- `engine/tests/test_m1.py`, `test_m4a.py`, `test_sanity.py`, `test_literature.py`.

**Scope of the text:** the proposed text states method only. The numbers go to 4.3, so they are not written here.

## Proposed text

### 3.10.2 Verifikasi Perhitungan

Verifikasi perhitungan berlangsung pada dua tingkat. Tingkat 1 membandingkan mesin dengan solusi bentuk tertutup dan hitung manual. Kasus utamanya terdiri atas dua *inverter* 10 kVA dengan saluran reaktif murni $X = 0{,}1$ Ω, tegangan fasa 230 V, 50 Hz, beban 5 kW berfaktor daya satu per bus, $m_1 = m_2 = 2\pi(0{,}5)/10^4$ rad/(s·W), dan $\tau = 0{,}05$ s. Kasus ini dipilih karena frekuensi tunak, batas $\lambda_{ub}$ (3.16), dan mode sudut relatif (3.22) dapat dihitung tanpa perangkat lunak. Kasus ini simetris, sehingga daya reaktif setiap *inverter* nol dan frekuensi tunak tidak bergantung pada $n_q$. Karena itu, pengujian memakai $n_q = 5 \times 10^{-4}$ V/VAR sebagai pengganti $n_q \to 0$ tanpa mengubah nilai acuan. Saluran pada kasus ini reaktif murni, sehingga indikator yang memerlukan resistans saluran tidak diperiksa di sini. Hitung manual kedua dilakukan pada rancangan D2, yang memeriksa frekuensi tunak dan pembagian daya aktif dua *inverter* dengan *rating* berbeda. Tingkat 1 dilengkapi dua uji kewajaran: kemonotonan terhadap pembebanan, yaitu seluruh tegangan bus dan frekuensi turun serta pembebanan setiap *inverter* naik pada beban 0,5–3,0 kali nominal, dan kemunculan nilai eigen M4a sebagai pasangan konjugat kompleks. Kriteria lulusnya adalah galat relatif paling besar $10^{-6}$ untuk besaran iteratif dan kecocokan pada presisi cetak untuk besaran bentuk tertutup.

Tingkat 2 membandingkan M1 dengan hasil aliran daya yang dipublikasikan. Kasus dipilih bila data saluran, beban, koefisien *droop*, dan hasil acuannya tercetak lengkap atau dapat diperoleh dari sumber yang dirujuk paper tersebut, dan bila kasusnya seimbang di dalam A1–A6. Tiga kasus memenuhi kriteria ini, yaitu sistem 6 bus pada [20], sistem 7 bus 0,4 kV Kasus 1 pada [45], dan sistem 33 bus Uji 3 pada [22]. Data saluran dan beban sistem 33 bus diambil dari sumber aslinya [N25], karena [22] hanya merujuk ke sumber tersebut. Beban impedans konstan pada [20] dan [45] direproduksi dengan iterasi luar di sekitar M1: beban diubah menjadi daya konstan sebesar daya yang diserapnya pada tegangan hasil, lalu diulang hingga titik tetap, tanpa mengubah mesin. Beban pada [22] sudah berupa daya konstan.

Tiga putusan pada tingkat 2 diambil penulis dan diungkapkan di sini karena memengaruhi pembacaan hasilnya.

1. Pada [20], tegangan acuan *droop* didefinisikan terhadap nilai puncak, sehingga penguatan $n_q$ dalam besaran efektif adalah $n_q/\sqrt{2}$.
2. Pada [22], dua nilai tidak tercetak dan disimpulkan dari tabel hasilnya, yaitu daya dasar 500 kVA dan daya nominal pembangkit nol pada Uji 3.
3. Kriteria lulus ditetapkan setelah hasil pertama [45] terlihat, bukan sebelum pengujian. Kriterianya berbasis orde besaran: selisih paling besar sepuluh kali kesesuaian antara aliran daya dan simulasi yang dilaporkan paper itu sendiri, atau sepuluh kali digit terakhir yang tercetak bila paper tidak melaporkannya.

Karena [22] dan [45] memperbarui reaktansi terhadap frekuensi sedangkan mesin tidak (A4), tingkat 2 dibaca sebagai pemeriksaan formulasi M1, bukan validasi model.

Pemeriksaan baterai dan penghantar diverifikasi dengan hitung manual karena aturannya berupa aljabar deterministik. Masing-masing diuji dengan enam kasus yang dirinci pada Lampiran F. Kasus baterai dijalankan pada rancangan D2 dengan data modul fiktif. Nilai harapan kasus penghantar dihitung dari tabel PUIL 2011 yang ditranskripsi pengguna dan dicatat sebelum layanan dijalankan. Saran reaktor tidak diverifikasi tersendiri karena seluruh keputusannya diambil dari M1 dan M4a. Hasil pemeriksaan pendukung dilaporkan bersama verifikasi aplikasi pada Subbab 4.2 sebagai bukti kebenaran implementasi, bukan sebagai jawaban rumusan masalah keempat.

## What changed and why

| # | Change | Why | Source |
|---|---|---|---|
| 1 | "$n_q \to 0$" replaced by the stated $n_q = 5 \times 10^{-4}$, with the reason | The test does not use $n_q \to 0$; the symmetric case makes $f$ independent of $n_q$, so the reference values stand | D-49 K31, `test_m1.py` |
| 2 | Second hand check named as D2 (frequency and power sharing) | v3 named a reactor hand check on D2-LR (current, losses, Q of the INV1 reactor) that does not exist in the repo; the D2 hand check does (49.87736 Hz, 15.4113 kW, 9.6321 kW). See decision A | D-64, REPORT §1 |
| 3 | Sanity tests added (monotonicity, conjugate pairs) | Run since v3 was written; part of level 1 | D-129 |
| 4 | Level 2: three cases instead of two; [22] no longer excluded | All three ran and pass; the [22] line data came from its cited source | D-130 K410, K414 |
| 5 | New reference [N25] Baran and Wu 1989 | The 33-bus line and load data are taken from it, so under KAIDAH rule 22 (source of numbers used) it must be cited. Verified on Crossref 2026-12-09: *IEEE Trans. Power Del.*, vol. 4, no. 2, pp. 1401–1407, Apr. 1989, doi: 10.1109/61.25627, no correction notice. See decision B | D-130 K414 |
| 6 | Three disclosures as a numbered list | The handoff (§5) and the structure review (finding 2) require them; disclosing that the pass rule was set after the first look keeps level 2 defensible | D-130 K411, K413, K414 |
| 7 | "Harapan … ditetapkan sebelum dijalankan" removed | Not true for the pass rule (K413). Keeping it would contradict disclosure 3 | D-130 K413 |
| 8 | [PERLU DATA] and ⟦HASIL⟧ markers removed | The cases ran and the cable tables exist | D-130, D-170 K555 |
| 9 | Battery cases: "D2" instead of "D2-AB" | The fixture uses `d2.mgproj.json` | `tests/fixtures/FAKE_battery_TEST_ONLY.json` |
| 10 | Cable expected values "dicatat sebelum layanan dijalankan" | True for H1–H6 (committed f61d34f before the run); it also strengthens the claim | D-170 K555 |

**Length:** about 410 words, against 330 in v3. No sentence exceeds 35 words.

**Wording check:** no transition is used as an automatic opener, and no claim is stronger than "pemeriksaan formulasi" (KAIDAH 2, 14).

## Decisions for the author

- **A. The reactor hand check v3 promised:**
  - (a) Drop it, as proposed above.
  - (b) Run it now: hand-compute the INV1 reactor current, losses and Q from the D2-LR M1 record, then compare with the engine. This is about 15 minutes of work.
- **B. [N25] Baran and Wu:**
  - (a) Add it, as proposed above. The list goes to 69 with Permen ESDM, or 68 without.
  - (b) Write "data from the source cited by [22]" without a citation. This is weaker, because the numbers used then have no source.
- **C. Follow-on edits that this revision forces:**
  - Lampiran F.6 must say "D2" for the battery cases.
  - Catatan Draf A must drop the level-2 [PERLU DATA] row.
