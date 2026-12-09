# Handoff: Rencana Implementasi Lanjutan di Claude Code

Tanggal: 2026-12-07 (WIB). Untuk sesi Claude Code berikutnya di repo `Microgrid-Design-Tool` (commit dasar `290fb05`). Ini *brainstorm* rencana, bukan keputusan. Setiap paket kerja tetap memerlukan persetujuan penulis dan dicatat di `docs/09_register.md` sebagai D-1xx.

## Baca dulu (jangan disalin ulang)

- `Claude outputs/PUTUSAN_COUNCIL_validasi_tambahan_2026-12-07.md`: putusan council dan koreksi status repo.
- `docs/09_register.md` D-128 sampai D-134: keadaan PSIM lapis 1 dan 2 serta kasus literatur.
- `validation/RESULTS_LAYER1.md` dan `validation/RESULTS_LAYER2.md`.
- `docs/13_psim_modeling.md`: kasus, kebijakan toleransi, dan aturan §6/§9/§10.
- Draf naskah v3: proyek Claude, `drafts/DRAF_BAB1-3_v3_bagian4_bab3b.md` 3.10.2–3.11. Draf ini tidak ada di repo.
- `CLAUDE.md` dan `docs/agents/issue-tracker.md`. Isu dicatat sebagai berkas markdown di `.scratch/<slug>/`.

## Tujuan sesi berikutnya

Menyelesaikan bukti yang tersisa untuk RM4 dan RM5. Paper jurnal bukan bagian dari sesi ini.

## Paket kerja (urutan yang disarankan)

### WP-1. Kalibrasi indikator (3.10.4): prasyarat WP-3
- **Yang dikerjakan:** enam kasus sinyal kecil tambahan lapis 1 pada D2-LR yang sudah ditetapkan di naskah, yaitu τ ∈ {0,01; 0,02; 0,10} s, k_R ∈ {2; 8} (resistans reaktor tetap), dan k_m = 2.
- **Claude Code:**
  - Buat RunRecord dan lembar masukan lewat rantai m5 yang sama seperti lapis 1.
  - Catat prediksi sebelum run, mengikuti pola `validation/predictions/`.
  - Setelah penulis menjalankan PSIM, jalankan perbandingan dan hitung batas "tervalidasi hingga" per indikator. Bisa berupa skrip kecil di `validation/m5/` beserta tesnya.
  - Masukkan rentang ke konfigurasi aplikasi, karena ini perubahan konfigurasi, bukan mesin (3.10.4).
- **Penulis:** menjalankan 6 run PSIM. r_in hanya bisa dikalibrasi kalau ada data SM D2-LR lapis 2, yang sudah tersedia dari tingkat C (D-134). Cek apakah data itu cukup.
- **Keputusan yang dibutuhkan:** langkah waktu PSIM (10 µs atau 2,5 µs), mengingat F2/F4.

### WP-2. Studi parametrik (3.11): prasyarat WP-3
- **Yang dikerjakan:** sapuan λ × k_m sebanyak 729 titik dapat dijalankan sekarang. Sapuan 1D k_R, V*, dan k_S menunggu grid P7 dari penulis (K405).
- **Claude Code:**
  - Skrip sapuan lewat API lokal dengan mesin REAL, yang menyimpan RunRecord dan hash, serta mengecek kewajaran: jumlah titik, kesamaan titik acuan, kemonotonan terhadap λ, dan kesamaan hash saat diulang.
  - Ekstrak k_m kritis per λ, yaitu tempat ζ_min = 0 atau Re(λ_dom) = 0, dari hasil sapuan.
- **Keputusan:** grid P7, dan apakah λ_c dihitung per titik mengingat batas 50 titik di aplikasi.

### WP-3. Uji prediksi batas tertahan (council (b))
- **Sebelum run apa pun, bekukan `validation/predictions/boundary_v1.json` dalam commit bertanggal.** Isinya:
  - 2–3 nilai λ, semuanya ≤ 0,95 λ_ub.
  - k_m kritis mesin per λ.
  - Vonis yang diprediksi pada setiap titik bisection.
  - Kriteria stabil di PSIM: gangguan dan jendela ekstraksi mode sama dengan keluarga SM, dengan aturan kepercayaan §6.
  - Protokol bisection sampai sekitar 5%.
  - Langkah waktu.
- **Claude Code:**
  - Pembangkit lembar masukan per titik bisection.
  - Pencatat hasil yang menghitung pergeseran k_m kritis dalam % dan mencatat nilai indikator di titik tersebut.
  - `validation/RESULTS_BOUNDARY.md` dan entri register.
  - Self-check: titik batas tidak pernah masuk set kalibrasi WP-1. Buat sebagai tes, bukan hanya aturan tertulis.
- **Penulis:** sekitar 10–15 run PSIM lapis 1. Satu run uji kelayakan numerik di 0,95 λ_ub dilakukan dulu.
- **Opsional:** 1–2 run lapis 2 di satu titik batas, dijalankan paralel seperti D-134.

### WP-4. Penyelarasan naskah
- 3.10.2: tingkat 2 sudah selesai dengan tiga kasus ([22] tidak lagi dikecualikan). Ungkapkan bahwa aturan lulus ditetapkan setelah melihat [45] (K413), serta pembacaan yang disimpulkan pada [22] (K414) dan [20] (K411).
- 3.10.3 dan Tabel 3.12: tambah keluarga uji batas.
- 3.10.4: titik batas dikecualikan dari kalibrasi.
- Kebijakan v3 untuk lapis 2 adalah KONFLIK dengan Pers. 4.25 dan perlu dibawa ke pembimbing (K432).
- Bab 4: angka diambil dari berkas hasil, bukan diketik ulang.

### WP-5 (nanti). Paket paper
Peta galat batas, tiga kasus literatur, dan kode terbuka. Mulai setelah WP-1 sampai WP-3 selesai dan jurnal sasaran dipilih. Lihat catatan proyek `publication-targets`.

## Keputusan terbuka untuk penulis (ajukan sekaligus di awal sesi)

1. Langkah waktu PSIM untuk WP-1 dan WP-3.
2. Grid P7 (k_R, V*, k_S).
3. Nilai λ untuk WP-3.
4. Apakah run lapis 2 di titik batas dijalankan.
5. Apakah WP-3 masuk skripsi atau hanya untuk paper.

## Skill yang disarankan untuk sesi berikutnya

- `mattpocock-skills:grilling`: mengunci keputusan 1–5 dan berkas prediksi sebelum run, seperti sesi D-133.
- `mattpocock-skills:tdd`: skrip kalibrasi, pembangkit titik bisection, dan tes pemisahan set.
- `ponytail:ponytail`: menjaga perubahan tetap kecil dan memakai rantai m5 yang sudah ada.
- `mattpocock-skills:code-review` atau `code-review`: sebelum commit.
- `anthropic-skills:gaya-skripsi-dte`: untuk WP-4 penulisan naskah.
- `anthropic-skills:paper-critic`: setelah Bab 4 ada, untuk menilai kesiapan paper.

## Risiko

- PSIM bisa runtuh secara numerik di dekat batas. Uji di 0,95 λ_ub dulu.
- Bias 10 µs (F2) bisa menggeser batas. Tentukan langkah waktu sebelum membekukan prediksi.
- Catatan proyek Claude bisa tertinggal dari repo. Selalu cek `git log` dan register dulu.
