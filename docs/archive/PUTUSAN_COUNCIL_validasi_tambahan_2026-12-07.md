# Putusan Idea Council: Kasus Literatur dan Uji Batas Tertahan

Tanggal: 2026-12-07 (WIB). Sumber: utas proyek "Pilih jurnal Sinta 1 / Scopus Q untuk paper skripsi". Status: **rencana, belum disetujui penulis**.

## 0. Koreksi setelah memeriksa repo (penting)

Council dijalankan dengan anggapan bahwa kasus literatur tingkat 2 belum dibangun. Anggapan itu keliru karena catatan proyek tertinggal dari repo. Keadaan repo pada commit `290fb05`:

- **Tingkat 2 sudah selesai (D-130, `engine/tests/test_literature.py`).** [20] Abdelaziz 2013 6 bus, [45] Bayat 2022 7 bus, dan [22] Hameed 2019 33 bus semuanya lulus dengan galat tegangan paling besar sekitar 0,0001 p.u. Aturan lulusnya "10 × kesesuaian paper sendiri atau 10 × digit tercetak terakhir". Aturan itu ditetapkan setelah melihat hasil pertama [45], dan hal ini sudah diungkapkan di register.
- **PSIM lapis 1 ditutup (D-131, D-132).** Hasilnya 17 PASS, 1 hanya dilaporkan, dan 2 FAIL (F1, F3), dengan `m5.verify_layer1` 35/35.
- **PSIM lapis 2 tingkat A–C selesai (D-133, D-134)** dengan kebijakan v3.
- **Kalibrasi indikator (3.10.4) belum dijalankan.** Enam kasus tambahan D2-LR (τ, k_R, k_m = 2) tidak ada di `validation/records`.
- **Studi parametrik 861 titik belum dijalankan.** Grid P7 untuk k_R, V*, dan k_S masih menunggu penulis.

Dengan demikian, bagian (a) di bawah sudah terpenuhi. Yang tersisa hanya dua catatan naskah. Bagian (b) tetap relevan.

## 1. Putusan

**`revise`.** Kedua tambahan bisa masuk skripsi tanpa rumusan masalah, persamaan, atau asumsi baru. Bagian (b) harus memakai set tertahan (*held-out*), bukan titik yang juga dipakai untuk kalibrasi.

## 2. Rencana v2

**(a) Kasus literatur tingkat 2.** Sudah selesai di D-130. Yang tersisa ada di naskah:
1. Draf v3 3.10.2 masih menyebut [22] dikecualikan dan tingkat 2 belum dibangun. Perbarui dengan tiga kasus yang lulus.
2. Ungkapkan di 3.10.2 atau 4.3 bahwa aturan lulus ditetapkan setelah melihat hasil pertama [45], sesuai K413. Sertakan juga dua pembacaan yang disimpulkan, bukan tercetak, pada [22] (K414) dan tafsiran n_q puncak/RMS pada [20] (K411).

**(b) Uji prediksi batas pada titik tertahan.** Ini pengganti "peta galat".
1. Kalibrasi tetap 11 + 6 kasus (3.10.4). Titik batas tidak pernah dipakai untuk kalibrasi.
2. Pilih 2–3 nilai λ, semuanya ≤ 95% λ_ub D2-LR. Ambil k_m kritis untuk setiap λ dari sapuan λ × k_m mesin.
3. Sebelum run PSIM, bekukan berkas prediksi bertanggal yang berisi λ, k_m kritis mesin, vonis yang diprediksi, kriteria stabil di PSIM (gangguan dan ekstraksi mode sama dengan keluarga SM), dan protokol bisection.
4. Jalankan PSIM lapis 1 dengan bisection k_m sampai sekitar 5%, kira-kira 4–5 run per λ.
5. Laporkan pergeseran k_m kritis dalam % dan apakah indikator menandai titik tersebut.
6. Klaimnya hanya "konsistensi antarmodel di bawah A1–A6 bersama". Satu atau dua run lapis 2 di satu titik batas bersifat opsional.

## 3. Hubungan dengan skripsi

- Tidak ada rumusan masalah baru. (a) adalah RM4 tingkat 2. (b) menjadi keluarga kasus tertahan untuk RM4 yang memakai keluaran sapuan RM5.
- Perubahan naskah:
  - 3.10.2: tiga kasus, pengungkapan aturan lulus.
  - 3.10.3 dan Tabel 3.12: keluarga uji batas dengan aturan "prediksi dulu".
  - 3.10.4: satu kalimat bahwa titik batas dikecualikan dari kalibrasi.
  - 4.3 dan 4.4: subbab hasil.
  - 4.7: keterbatasan *inner loop* dan filter LC.

## 4. Serangan dan putusan

| Serangan | Putusan | Status |
|---|---|---|
| (b) berputar-putar: kalibrasi dan uji di titik yang sama, PSIM lapis 1 memakai asumsi yang sama (fatal, 6/6 penelaah) | upheld | fixed: set tertahan, klaim dipersempit |
| Beberapa titik tidak cukup untuk "peta"; satu titik hanya memberi vonis (major) | upheld | fixed: bisection k_m kritis |
| Galat membesar di dekat titik *nose* (major) | upheld | fixed: λ ≤ 95% λ_ub |
| [45] dan [20] mungkin di luar A1–A6 (major) | upheld | **sudah terjawab di repo**: data dibaca dari PDF, beban Z dikonversi ke PQ, X pada ω nominal (D-130) |
| Kriteria tingkat 2 tidak benar-benar ditetapkan di awal (major) | upheld | **tetap berlaku**: aturan ditetapkan setelah melihat [45], sudah diungkapkan. Cukup diakui di naskah |
| Jadwal tanpa ruang cadangan (major) | upheld | sebagian terjawab: lapis 1 dan 2 sudah selesai. Sisa pekerjaan kalibrasi, studi parametrik, dan (b) |
| R3: tanpa kriteria stabil di PSIM dan bisection wajib, galat tidak terukur (major) | upheld | fixed: keduanya wajib dan dibekukan sebelum run |
| R3: iterasi luar beban impedans konstan sama dengan model beban baru (major) | mitigated | hanya di uji, mesin tetap PQ konstan (K410). Sebut di naskah |

**Dissent:** dua penelaah menilai run lapis 2 di titik batas adalah satu-satunya bukti yang melampaui asumsi bersama dan menolak menjadikannya opsional. Sekarang lapis 2 sudah berjalan paralel (D-134), jadi biayanya mungkin lebih kecil dari perkiraan council.

## 5. Risiko terbuka dan pengecekan termurah

1. **Langkah waktu PSIM untuk uji batas.** F2/F4 menunjukkan bahwa 10 µs menggeser Q dan V terminal. Tentukan 10 µs atau 2,5 µs sebelum membekukan prediksi, dengan satu run pembanding di satu titik.
2. **PSIM bisa runtuh secara numerik di dekat batas.** Uji dulu satu run pada λ = 0,95 λ_ub.
3. **Grid P7 (k_R, V*, k_S) belum ada**, sehingga studi parametrik 861 titik belum bisa dijalankan. Sapuan λ × k_m tidak bergantung pada P7 dan bisa dijalankan lebih dulu.
