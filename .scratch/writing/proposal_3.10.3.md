# Proposal: the boundary test in Bab 3 (3.9.3, Tabel 3.12, 3.10.3, 3.10.4) and policy v3

Status: done (all five parts and follow-on C applied to draft v3 on 2026-12-09; equations numbered in text order: (3.26) policy v3, (3.27) pass width)

**Sources:**
- register: D-133 (policy v3), D-135 K443–K445, D-137, D-138, D-146, D-149 K495, D-161;
- `validation/RESULTS_BOUNDARY.md` §0;
- `validation/predictions/boundary_v1.json`;
- `validation/tests/test_boundary_holdout.py`.

**What the text states:** method only. The results (four FAIL, shifts, attribution) go to 4.4.3.

The review (`review_structure_v3.md`, finding 1) found the boundary test reported in Bab 4 with no method in Bab 3. The handoff (§5) asks for a boundary-test family in 3.10.3 / Tabel 3.12 and one sentence in 3.10.4.

## Part 1 — 3.9.3, first sentence (replace)

**Current:**
> Sebelas kasus lapis 1 disusun dalam empat keluarga, ditambah satu kasus diagnostik lapis 2 (Tabel 3.12). Gangguan diberikan pada $t = 1$ s, dan langkah waktu lapis 1 adalah 10 µs.

**Proposed:**
> Sebelas kasus lapis 1 disusun dalam empat keluarga, ditambah satu kasus diagnostik lapis 2 dan satu keluarga uji batas kestabilan (Tabel 3.12). Gangguan diberikan pada $t = 1$ s. Langkah waktu lapis 1 adalah 10 µs, kecuali pada uji batas yang memakai 2,5 µs (Subbab 3.10.3).

## Part 2 — Tabel 3.12, new last row

| Kasus | Keluarga | Rancangan | Gangguan | Akhir (s) | Besaran pembanding | Metrik |
|---|---|---|---|---|---|---|
| BT | Uji batas kestabilan, lapis 1 dan lapis 2 | D2-LR pada $\lambda = 1$; reaktansi reaktor LR1 dan LR2 diskalakan $k_X$ ($R$ tetap); $k_m \in \{1;\ 2;\ 4\}$ | Seperti SM-01 | 3 | Laju pertumbuhan mode dominan pada $f$ INV1 | *Matrix pencil*; tanda $\sigma$ |

## Part 3 — 3.10.3, new paragraphs after the "Galat yang gagal ditelusuri …" paragraph (before "Validasi ini bersifat antarmodel …")

> Kasus SM-01 hanya menguji mode dominan pada titik acuan yang jauh dari batas kestabilan. Batas itu sendiri diuji dengan uji batas kestabilan. Sumbunya adalah faktor $k_X$ pada reaktansi reaktor kopling D2-LR, dengan resistans reaktor tetap, pada tiga nilai $k_m$. Sumbu ini dipilih karena mesin menempatkan satu batas stabil–tidak stabil pada setiap $k_m$, sedangkan pada sapuan $\lambda \times k_m$ tidak ada batas sinyal kecil (Subbab 3.11). Faktor $k_X$ hanya mengubah nilai masukan, tanpa menambah persamaan, variabel keadaan, atau asumsi.
>
> Prediksi ditulis dan dibekukan sebelum simulasi batas pertama dijalankan. Isinya meliputi nilai $k_X$ kritis menurut mesin untuk setiap $k_m$, lebar lulus, aturan pembacaan, aturan bagi dua, dan langkah waktu. Untuk lapis 2, prediksi dihitung dengan mesin yang diberi induktans penghubung $L_c$ dan resistansnya sebagai elemen seri di depan setiap reaktor. Elemen itu hanya ditambahkan pada data uji, sehingga mesin tidak berubah.
>
> Vonis setiap titik ditentukan oleh tanda laju pertumbuhan $\sigma$ hasil *matrix pencil* [85] pada frekuensi INV1, dengan pita mati 0,1 s⁻¹. Hasil pencocokan dipakai bila $R^2 \ge 0{,}99$ dan rasio sinyal-derau paling kecil 10. Titik stabil juga harus tidak mengaktifkan pembatas arus. Pada lapis 2, sinyal lebih dahulu dirata-ratakan satu siklus, yaitu 20 ms. Pencarian dimulai dari 0,8 dan 1,2 kali nilai kritis prediksi. Bila kedua ujung bervonis sama, selang diperlebar 1,5 kali paling banyak tiga kali, tanpa melewati $k_X = 0{,}9$. Selang kemudian dibagi dua hingga lebarnya paling besar 5 % (lapis 1) atau 10 % (lapis 2) dari nilainya. Kedua ujung selang terakhir lapis 1 dijalankan ulang dengan langkah 1,25 µs untuk memastikan langkah waktu tidak mengubah vonis.
>
> Ambang laju peluruhan Tabel 3.14 tidak dipakai per titik, karena di dekat batas $\sigma$ mesin hanya beberapa s⁻¹. Ambang itu dipakai untuk menetapkan lebar lulus pada sumbu $k_X$. Uji lulus bila
>
> $$\left|k_{X,c}^{PSIM} - k_{X,c}^{pred}\right| \le \frac{\epsilon_\sigma}{\left|\partial \sigma / \partial k_X\right|} \tag{3.27}$$
>
> dengan $k_{X,c}^{PSIM}$ titik tengah selang terakhir PSIM, $k_{X,c}^{pred}$ nilai kritis prediksi, $\epsilon_\sigma$ ambang laju peluruhan Tabel 3.14, dan $\partial \sigma / \partial k_X$ kemiringan $\sigma$ mesin di sekitar batas. Persamaan ini merupakan rancangan penulis.
>
> Lapis 2 wajib pada $k_m = 1$ dan pilihan pada $k_m$ lainnya. Bila uji batas gagal, penyebabnya diperiksa dengan model diagnostik luring yang menambahkan dinamika arus saluran dan reaktor dalam kerangka dq [26] pada model *droop* mesin. Model itu hanya dipakai untuk atribusi; mesin, M4a, dan aplikasi tidak berubah. Aturan atribusinya juga dibekukan sebelum dijalankan dan diuji pada dua titik baru yang diprediksi lebih dahulu.

## Part 4 — 3.10.3, policy v3 (new paragraph after the paragraph that follows Tabel 3.14)

> Lapis 2 memakai kebijakan toleransi versi 3. Versi ini sama dengan versi 2, ditambah lantai pada penyebut NRMSE, yaitu
>
> $$\mathrm{NRMSE} = \frac{\mathrm{RMSE}}{\max\left(\max_k |p_k - p_{pre}|,\ \epsilon_{abs} + \epsilon_{rel}\,|p_{pre}|\right)} \tag{3.26}$$
>
> untuk $f$, $V$, $P$, $Q$, dan $I$. Lantai ini mencegah simpangan yang lebih kecil daripada riak pensakelaran membuat NRMSE membesar tanpa makna. Versi 3 dikunci dengan hash sebelum hasil lapis 2 mana pun dibuka. Lapis 1 tetap dinilai dengan versi 2. Persamaan (3.26) berbeda dari rumus NRMSE pada proposal, dan perbedaan ini telah disetujui pembimbing. NRMSE tanpa lantai tetap dilaporkan di samping nilai yang dipakai untuk vonis.

## Part 5 — 3.10.4, new sentence at the end

> Seluruh titik uji batas berada pada $k_X \le 0{,}9$, sedangkan keenam kasus kalibrasi memakai reaktor nominal ($k_X = 1$). Karena itu, uji batas tidak ikut menentukan rentang keberlakuan dan berfungsi sebagai uji tertahan.

## What changed and why

| # | Change | Why | Source |
|---|---|---|---|
| 1 | Boundary test as a case family in 3.9.3 and Tabel 3.12 | It ran (30 PSIM points) and is the main RM4 result in 4.4.3, but had no method home (review finding 1) | D-137, D-138, RESULTS_BOUNDARY §0 |
| 2 | Axis, prediction freeze, reading rule, bisection, time step in 3.10.3 | These are the method facts an examiner checks before trusting four FAIL verdicts. All are fixed in the frozen file `boundary_v1.json` | D-138 K454–K457, D-135 K444–K445 |
| 3 | Equation (3.27), pass width | The pass test is the author's rule (K456), so per KAIDAH rule 21 it belongs in Bab 3 and is labelled "rancangan penulis". New equation number, following (3.25). | D-138 K456 |
| 4 | A1 diagnostic named as offline and attribution only | The cause in 4.4.3 rests on it. It must be clear that it adds nothing to the engine (Doc 12 §1, assumptions A1–A6 fixed). | D-146 K483–K486, D-149 K495 |
| 5 | Policy v3 paragraph and Eq. (3.26) | Layer 2 is judged with v3 (D-133), but v3 3.10.3 only describes v2. It is a KONFLIK with the proposal's NRMSE equation, which the supervisor accepted on 2026-12-07 (K443), so the text must state it once. | D-133 K427–K431, D-135 K443 |
| 6 | 3.10.4 held-out sentence | The handoff names it. It separates the boundary test from the six calibration cases, so the boundary test counts as out-of-sample evidence. | D-161 K527 |
| 7 | No result numbers in Bab 3 | Results go to 4.4.3; Bab 3 stays a design | KAIDAH rule 21, v3 Catatan Draf B |

**References:** no new reference is needed. [85] (matrix pencil) and [26] (Pogaku, the dq inverter model, already the source in Lampiran G) are both on the kept list.

**Length:** about 520 words added.

**Equations renumbered:** none. (3.26) policy v3 and (3.27) pass width are new and follow (3.25), in text order.

## Decisions for the author

- **A. Part 4 (policy v3).** It answers the open point in handoff §7.5. Keep it, or move the equation to Lampiran G and keep one sentence in 3.10.3.
- **B. Part 3, last paragraph (A1 diagnostic).** Keep it in 3.10.3, or move it to Lampiran G with one sentence here. Keeping it makes the cause in 4.4.3 traceable from Bab 3.
- **C. Follow-on edits (proposed with this change):**
  - In 3.9.3, the optional large-load transient ran (TS-01 D2-LR, D-135 K442), so the ⟦HASIL⟧ marker becomes: "Seluruh tingkat, termasuk kasus transien opsional TS-01 pada D2-LR, telah dijalankan."
  - Catatan Draf E gets a log row.
