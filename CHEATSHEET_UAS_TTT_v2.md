# Ringkasan UAS TTT, versi terfokus (5 materi ujian)

**Format ujian:** 20 pilihan ganda + 5 esai · **75 menit** · **close book** · mulai mundur 30 menit · duduk selang-seling.
**Materi:** (A) Koordinasi Isolasi · (B) Pengujian TT Tidak Merusak · (C) Pembangkitan TT Frekuensi Tinggi (Tesla) · (D) Gejala Korona · (E) Fenomena Petir.

> Kemungkinan besar **1 esai per materi** dan **±4 PG per materi**. Semua materi sama penting, jangan lewatkan satu pun.
> Tanda ⚑ = rumus/angka dari buku acuan (Arismunandar / Kuffel / IEC), bukan terbaca dari slide. Pakai simbol dosen bila berbeda.

---

## 0. Strategi 75 menit

| Menit | Kegiatan |
|---|---|
| 0–2 | Baca semua soal esai dulu, tandai yang paling dikuasai. |
| 2–20 | **20 PG** (≤1 menit/soal). Ragu → tebak + tandai, jangan berhenti. |
| 20–70 | **5 esai × 10 menit.** Mulai dari yang paling dikuasai. |
| 70–75 | Cek satuan, tanda, dan PG yang ditandai. |

**Kerangka esai 10 menit (5 langkah):** Definisi (1 kalimat) → Fungsi/tujuan → Mekanisme + **sketsa** → Rumus + arti simbol (+ hitung bila ada data) → Faktor / kelebihan-kekurangan / contoh nyata.
Sketsa wajib per materi: (A) kurva volt-waktu vs arester, (B) jembatan Schering + diagram fasor δ, (C) rangkaian Tesla 2 tingkat, (D) konduktor dengan zona ionisasi + banjiran elektron, (E) awan bermuatan + lidah petir.

---

## A. KOORDINASI ISOLASI (Bab VII)

### A1. Definisi & tujuan
**Koordinasi isolasi** = penyelarasan **kekuatan isolasi peralatan** dengan **karakteristik alat pelindung (arester)** sehingga isolasi terlindung dari tegangan lebih **secara ekonomis**.
Dua tujuan: **(1) keandalan/perlindungan** (tidak ada kegagalan isolasi peralatan), **(2) ekonomi** (isolasi tidak dibuat berlebihan).
Prinsip: bila terjadi lompatan api, harus terjadi **di tempat yang dikehendaki** (sela/arester), bukan di peralatan mahal (trafo).

### A2. Mekanisme yang harus bisa dijelaskan
1. **Gelombang berjalan.** Surja merambat dengan impedansi surja **Z = √(L/C)** (saluran udara ≈ 400–500 Ω; kabel ≈ 30–60 Ω) dengan kecepatan ≈ **300 m/µs** di udara.
2. **Pantulan di titik peralihan** ⚑: koefisien pantul **Γ = (Z₂ − Z₁)/(Z₂ + Z₁)**, koefisien terus **τ = 2Z₂/(Z₁ + Z₂)**.
   - Ujung terbuka / trafo (Z₂ → ∞): τ = 2 → **tegangan menjadi 2×** (asal "2V").
   - Ujung hubung-singkat (Z₂ = 0): tegangan 0, arus 2×.
   - Saluran udara → kabel (400 → 40 Ω): τ = 80/440 ≈ 0,18, tegangan di kabel hanya ±18%.
3. **Kurva volt-waktu (V-t).** Isolasi butuh waktu untuk tembus: **waktu tunda statistik** (menunggu elektron awal) + **waktu tunda pembentukan** (membangun kanal). Pulsa makin singkat → tegangan tembus makin tinggi → kurva **naik ke kiri**.
4. **Prinsip koordinasi.** Kurva perlindungan arester harus **seluruhnya di bawah** kurva V-t peralatan, dengan **margin**, dan **di atas** tegangan operasi maksimum sistem (agar arester tidak bekerja pada tegangan normal).
5. **Cara kerja arester:**
   - Normal: sela seri terbuka / resistor tak linear bertahanan sangat tinggi → arus ≈ 0 (MOV: arus bocor µA–mA).
   - Surja: sela menyambar, **R tak linear anjlok** → arus surja (kA) ke tanah, tegangan terjepit pada **tegangan sisa (residual)**.
   - Setelah surja: R naik lagi, **arus susulan 50 Hz diputus** (pada nol arus pertama).
   - Karakteristik tak linear: **I = k·Vⁿ** ⚑ (SiC n ≈ 4–6, ZnO n ≈ 25–50, maka ZnO tidak butuh sela seri).
6. **Jarak arester–trafo.** Gelombang memantul di trafo lalu kembali ke arester; makin jauh, makin besar tambahan tegangan ⚑: **V_trafo ≈ V_a + 2·S·D/v** (S = kecuraman kV/µs, D = jarak m, v = 300 m/µs). Maka arester dipasang **sedekat mungkin** dengan trafo.

### A3. Istilah & angka (sering jadi PG)
- **BIL** (Basic Impulse Insulation Level) = ketahanan impuls petir standar **1,2/50 µs** (nilai puncak). **BSL/SIL** = ketahanan surja hubung (250/2500 µs); **SIL ≈ 0,83·BIL**.
- Contoh BIL: **150 kV → 650 (atau 550)**; **230 kV → 1050/900**; **345 kV → 1550/1300**.
- **Pentanahan efektif:** **R₀/X₁ ≤ 1** dan **X₀/X₁ ≤ 3** → tegangan fasa sehat saat gangguan tanah ≤ 80% tegangan antarfasa → **arester 80%** dan BIL boleh diturunkan. Netral diisolasi → **arester 100%**.
- **Syarat arester (5):** (1) melepas surja ke tanah tanpa menimbulkan hubung tanah; (2) **memutus arus susulan**; (3) **tingkat perlindungan rendah** (tegangan sisa < BIL); (4) **kapasitas termis** cukup; (5) tegangan dasar (rating) 50 Hz tidak terlampaui bahkan saat gangguan.
- **Jenis arester:** tabung pelindung (*expulsion*), arester katup/SiC + sela, **MOV/ZnO tanpa sela** (modern). Arus pelepasan nominal tipikal **5 kA (distribusi) / 10 kA (gardu)**.
- **4 jenis tegangan lebih:**

| Jenis | Durasi | p.u. | Penyebab |
|---|---|---|---|
| Bertahan (*sustained*) | lama | 1,0–1,4 | efek Ferranti, regulasi buruk |
| Sementara (*temporary*) | 1–60 s | 1,4–3,0 | gangguan 1 fasa–tanah, lepas beban |
| **Surja hubung** | 10–4000 µs | 1,5–3,5 | buka/tutup PMT, energisasi saluran panjang → **dominan pada TET ≥ 345 kV** |
| **Surja petir** | 0,5–10 µs | 4–6+ | sambaran langsung/induksi → **dominan pada tegangan ≤ 230 kV** |

### A4. Rumus
- **Arus arester:** **I_a = (2V − V_a)/Z**
- **Margin impuls:** **IM = (BIL/K_IA − 1)×100%**, K_IA = tegangan pelepasan pada 10 kA + **30 kV** (jatuh tegangan kawat).
- **Margin surja hubung:** **SSM = (SIL/K_SSA − 1)×100%**.
- Margin minimum lazim ⚑: **≥ 20% (petir)**, **≥ 15% (surja hubung)**.

### A5. Contoh hitungan
1. V = 1000 kV, Z = 400 Ω, V_a = 400 kV → **I_a = (2000 − 400)/400 = 4 kA**.
2. BIL 650 kV, V pelepasan 10 kA = 400 kV → K_IA = 430 kV → **IM = (650/430 − 1)·100 ≈ 51%** → aman.
3. Jarak: S = 1000 kV/µs, D = 15 m → tambahan = 2·1000·15/300 = **100 kV** → di trafo ≈ 500 kV. Margin turun ke 650/500 − 1 = **30%**. Bila D = 45 m → 700 kV > BIL → **trafo gagal**.
4. SIL trafo BIL 650 = 0,83·650 ≈ **540 kV**.

### A6. Kasus nyata
- **GI 150 kV:** arester di terminal trafo + di gentri saluran masuk. Trafo = aset termahal.
- **Distribusi 20 kV:** arester di tiang sebelum trafo; trafo tiang rusak saat musim hujan → arester rusak / pentanahan buruk.
- **SUTET 500 kV:** isolasi ditentukan **surja hubung** → PMT dengan **resistor penutupan** (*pre-insertion*).

---

## B. PENGUJIAN TEGANGAN TINGGI TIDAK MERUSAK (Bab V)

### B1. Definisi & tujuan
Menilai **kondisi/kualitas isolasi tanpa merusaknya** (tegangan uji ≤ tegangan kerja), untuk **pemeliharaan preventif, komisioning (baseline)**, dan mendeteksi **air, kotoran, rongga, dan penuaan**.
Tiga besaran: **(1) rugi-rugi dielektrik, (2) faktor daya dielektrik tan δ, (3) tahanan isolasi (+ indeks polarisasi)**.

### B2. Asal rugi dielektrik & tan δ
- Isolasi = kapasitor tidak sempurna. Arus total **I = I_C + I_R**: I_C (kapasitif, mendahului 90°) + I_R (resistif, sefasa) dari **polarisasi** (elektronik, ionik, dipol, antarmuka) dan **konduksi (bocor)**.
- Sudut fasa φ < 90°. **Sudut rugi δ = 90° − φ**, **tan δ = I_R/I_C**.
- **P = V·I·cos φ = V²·ω·C·tan δ.** Rugi ∝ **V²**, **f**, **C**, **tan δ**.
- Rangkaian ekuivalen ⚑: **paralel tan δ = 1/(ωC_pR_p)**; **seri tan δ = ωC_sR_s**.
- Isolasi sehat: tan δ ≈ **0,1–1%**. Kabel kertas 10–15 kV: **< 1%**.
- **tan δ terhadap tegangan:** datar = sehat; **naik (tip-up) di atas tegangan tertentu = ada rongga** (rongga mulai PD → rugi bertambah). Titik belok ≈ tegangan awal ionisasi.
- **tan δ terhadap suhu:** naik terhadap suhu; kurva paling tinggi dan curam = **isolasi berisi air (kurva E)**.
- Lingkaran setan **kegagalan termal:** rugi → panas → tan δ naik → rugi naik → … → tembus.

### B3. Jembatan Schering (pasti keluar)
Lengan: **Z₁ = C_x (+R_x) spesimen**, **Z₂ = C₂ standar** (tanpa rugi, ±100 pF, gas N₂/CO₂ bertekanan), **Z₃ = R₃**, **Z₄ = R₄ ∥ C₄**. Detektor nol (galvanometer getar/osiloskop) di antara titik pertemuan sisi TR.
Setimbang Z₁Z₄ = Z₂Z₃ →
- **C_x = C₂·R₄/R₃**
- **tan δ = ω·C₄·R₄**
- (R_x = R₃·C₄/C₂ untuk model seri ⚑)
- **Trik R₄ = 318,32 Ω (= 1000/π):** ωR₄ = 10⁵ pada 50 Hz → **tan δ = C₄ (µF)** langsung terbaca (C₄ = 0,01 µF → tan δ = 0,001).
- Lengan R₃, R₄ berada di **sisi tegangan rendah** (dekat tanah) → aman disetel operator. Sela pelindung paralel R₃ dan R₄ untuk proteksi bila spesimen tembus.
- **Berperisai (shielded) / Wagner earth:** menghilangkan **kapasitansi liar** ke tanah → hasil presisi.

### B4. Tahanan isolasi & Indeks Polarisasi
- Uji DC dengan **megger** (500 V / 1 kV / 2,5 kV / 5 kV ⚑).
- 3 komponen arus: **(1) arus pengisian kapasitif** (hilang dalam detik); **(2) arus absorpsi/polarisasi** (turun pelan, menit); **(3) arus bocor konduksi** (konstan, permukaan + volume).
- Kering → arus absorpsi dominan → R naik terhadap waktu → **PI tinggi**. Basah/kotor → arus bocor dominan → R datar → **PI rendah**.
- **PI = R(10 menit)/R(1 menit)**: **> 1,5 untuk kelas A**, **> 2,5 untuk kelas B** (slide). Panduan umum ⚑ (IEEE 43): < 1 berbahaya, 1–2 meragukan, 2–4 baik, > 4 sangat baik.
- **DAR** ⚑ = R(60 s)/R(30 s), versi cepat PI.
- **R minimum** ⚑: mesin **R = V/(1000 + P/100) MΩ**; trafo **R = V/(P + 1000) MΩ** (V volt, P kW/kVA).
- **Suhu:** R **turun tajam** bila suhu naik → hasil **wajib dikoreksi ke suhu acuan** (40 °C mesin / 20 °C ⚑): **R₁ = f·R₂, f = 10^(A(T₂ − T₁))**. Patokan kasar ⚑: R **setengahnya tiap kenaikan ±10 °C**.
- Galvanometer: **R_x = K_G/(M_x·D_x)**, **K_G = R_S·M_S·D_S** (R_S = 10 MΩ).

### B5. Contoh hitungan
1. Bushing C = 2 nF, 20 kV, 50 Hz, tan δ = 1% → **P = (2·10⁴)²·314·2·10⁻⁹·0,01 ≈ 2,5 W**. tan δ 5% → 12,6 W.
2. Schering: C₂ = 100 pF, R₃ = 1000 Ω, R₄ = 318,32 Ω, C₄ = 0,05 µF → **C_x = 31,8 pF**, **tan δ = 0,005 (0,5%)**.
3. Motor 6,6 kV: R₁ = 200 MΩ, R₁₀ = 500 MΩ → **PI = 2,5 (baik)**. R₁₀ = 240 MΩ → PI = 1,2 → **keringkan dulu**.
4. R min trafo 20 kV, 630 kVA ⚑: 20.000/(630 + 1000) ≈ **12,3 MΩ**.

### B6. Kasus nyata
- PLN mengukur **tan δ bushing trafo & CT** berkala; **tren** naik → ganti sebelum meledak.
- **Motor pasca banjir:** megger + PI dulu, keringkan bila PI rendah.
- **Komisioning:** nilai awal sebagai baseline pembanding.

---

## C. PEMBANGKITAN TT FREKUENSI TINGGI: KUMPARAN TESLA (Bab IV)

### C1. Definisi & keperluan
**Kumparan Tesla** = **trafo resonansi berinti udara** dengan dua rangkaian LC yang ditala sama, menghasilkan **tegangan sangat tinggi (ratusan kV) berfrekuensi tinggi (± puluhan–ratusan kHz)** dalam bentuk **osilasi teredam**.
**Keperluan utama: menguji isolator (porselen)** terhadap cacat: retak, rongga, porositas. Juga menyimulasikan tegangan lebih berfrekuensi tinggi akibat surja hubung.

### C2. Cara kerja (urutan untuk esai + sketsa)
Rangkaian: sumber AC → trafo penaik → **C₁** → **sela percik G** → **L₁** (primer, sedikit lilitan) ⟷ kopling udara ⟷ **L₂** (sekunder, banyak lilitan) dengan **C₂** (kapasitansi terminal/beban + liar).
1. Trafo penaik mengisi **C₁** hingga tegangan tembus sela G.
2. G menyambar → **C₁–L₁ berosilasi** pada **f = 1/(2π√(L₁C₁))**.
3. Rangkaian sekunder ditala: **L₁C₁ = L₂C₂** → resonansi. Energi berpindah bolak-balik primer ⇄ sekunder lewat **induktansi bersama M** (kopling **k = M/√(L₁L₂)**).
4. **Kekekalan energi:** ½C₁V₁² ≈ ½C₂V₂² → **V₂ = η·V₁·√(C₁/C₂) = η·V₁·√(L₂/L₁)** ⚑.
5. Osilasi **teredam** (rugi di sela percik, tahanan, radiasi) → sela padam → C₁ diisi lagi → ulang (beberapa kali per periode 50 Hz).
- Karena kopling, muncul **dua frekuensi** ⚑: **f₁,₂ = f₀/√(1 ± k)** → gelombang berdenyut (*beat*). Transfer energi maksimum ke sekunder bila **k tertentu (±0,6)** ⚑ saat sela padam tepat ketika energi primer habis.

### C3. Mengapa frekuensi tinggi untuk uji isolator?
- Pada f tinggi, **arus kapasitif (I = ωCV)** melalui bahan besar → **pemanasan dielektrik** (P ∝ f) terkonsentrasi di titik cacat (retak, rongga) → cacat **panas, terbakar, atau tembus** → terdeteksi.
- Isolator sehat: peluahan **merambat di permukaan** (lompatan api permukaan) dan **tidak menembus** badan isolator.
- Pada f tinggi, **tegangan lompatan api lebih rendah** dari 50 Hz dan korona lebih kuat ⚑ → uji lebih berat dalam waktu singkat.

### C4. Kelebihan & kekurangan (versi slide)
- **Kelebihan:** transfer daya tanpa kabel (nirkabel), pengisian nirkabel, tanpa kabel daya/baterai; tegangan sangat tinggi dari peralatan relatif ringan (**tanpa inti besi**, tidak ada kejenuhan); isolasi tidak perlu minyak.
- **Kekurangan:** sirkuit rumit, mahal, kapasitor perata besar menyimpan energi berbahaya, induktor khusus, butuh catu 3 fasa; tegangan keluaran tidak murni sinus (teredam) dan **sulit diukur/diatur**; menimbulkan **interferensi radio**.

### C5. Contoh hitungan
- C₁ = 10 nF, C₂ = 20 pF, V₁ = 20 kV → V₂ = 20·√500 = 20·22,4 ≈ **447 kV** (η = 1). Dengan η = 0,7 → ≈ 313 kV.
- f₀ = 100 kHz dengan C₁ = 10 nF → **L₁ = 1/((2πf)²C₁) ≈ 253 µH**; L₂ = L₁C₁/C₂ ≈ **0,127 H**. Cek: √(L₂/L₁) = √500 ✔.
- k = 0,6 ⚑ → f₁ = f₀/√1,6 ≈ 79 kHz, f₂ = f₀/√0,4 ≈ 158 kHz.

### C6. Aplikasi
Uji isolator porselen produksi massal; dasar **wireless charging** (kopling induktif resonan); peraga petir buatan, plasma, pemantik (*igniter*).

---

## D. GEJALA KORONA (Bab 9)

### D1. Definisi
**Korona** = **peluahan sebagian (lokal)** di udara sekitar permukaan konduktor ketika **kuat medan permukaan > kekuatan dielektrik udara (≈ 30 kV/cm puncak = 21,1 kV/cm rms)**, pada **medan tak seragam**. Gejala: **cahaya ungu kebiruan**, **desis/dengung**, **bau ozon**, **rugi daya**, **interferensi radio/TV**.

### D2. Mekanisme (urutan esai)
1. **Elektron awal** selalu ada (sinar kosmik, radioaktivitas alam).
2. **Percepatan** oleh medan: energi **eV = ½mv²**.
3. **Ionisasi tumbukan:** energi ≥ energi ionisasi → molekul melepas elektron → 2 elektron + 1 ion positif.
4. **Banjiran elektron (avalanche):** **n = n₀e^(αx)**, **I = I₀e^(αd)** (α = koefisien ionisasi pertama Townsend).
5. **Fotoionisasi:** molekul tereksitasi memancarkan foton; **hν ≥ eV_i** → ionisasi molekul lain (bila < eV_i hanya eksitasi). Menghasilkan **cahaya** dan mempercepat penyebaran.
6. **Townsend:** peluahan mandiri bila **γ(e^(αd) − 1) = 1** (γ = koefisien kedua, emisi elektron sekunder dari katoda). Celah besar: **teori streamer**.
7. **Mengapa hanya "sebagian"?** Medan tinggi hanya di lapisan tipis dekat kawat (medan turun ∝ 1/x). Di luar lapisan itu medan < kekuatan udara → ionisasi tidak menjembatani celah → **korona, bukan lompatan api**. Bila jarak antar konduktor kecil (s/r kecil, medan hampir seragam), langsung terjadi lompatan api tanpa korona.
8. **Hukum Paschen:** tegangan tembus gas = f(**p·d**). Dasar faktor δ.
- Korona **positif** vs **negatif** ⚑: positif → bentuk berkas/streamer, lebih bising (RI lebih besar); negatif → pulsa teratur kecil (**pulsa Trichel**), titik-titik bercahaya merah-ungu sepanjang kawat. Pada AC keduanya bergantian setiap setengah periode.

### D3. Tegangan kritis (Peek) ⚑
- **δ = 3,92·b/(273 + t)** (b cmHg) = **0,386·b/(273 + t)** (b mmHg). Standar: 76 cmHg, 25 °C → δ = 1 (Peek).
- **Disruptif** (mulai ionisasi, **belum terlihat**): **V_d = 21,1·δ·m₀·r·ln(s/r)** kV rms fasa–netral.
- **Visual** (cahaya terlihat, **> V_d**): **V_v = 21,1·δ·m_v·r·(1 + 0,3/√(δr))·ln(s/r)**.
- **m₀ (ketidakteraturan):** licin 1; kasar/lapuk 0,92–0,98; serabut (*stranded*) 0,8–0,87. **m_v:** 0,72 (korona lokal), 0,82 (korona merata) ⚑.
- **Rugi Peek:** **P = (241/δ)(f + 25)·√(r/s)·(V − V_d)²·10⁻⁵ kW/km/fasa**. Rugi **∝ (V − V_d)²**, naik terhadap f, turun bila δ naik.

### D4. Faktor yang memengaruhi (4, slide)
1. **Kondisi permukaan** (kotor, kasar, serabut → m kecil → korona lebih awal; daerah industri berpolusi parah).
2. **Jarak antarkonduktor** s (s besar → medan permukaan turun → korona berkurang; tapi efek ln, kecil).
3. **Keadaan atmosfer** (hujan, kabut, salju, δ rendah/dataran tinggi → korona lebih mudah).
4. **Tingkat tegangan** (mulai ±30 kV, makin besar seiring tegangan).
+ **Jari-jari konduktor r** (paling berpengaruh).

### D5. Akibat
- **Rugi daya** (terutama saat hujan, bisa berkali lipat).
- **Interferensi radio/TV (RI/TVI)**, terutama pita AM.
- **Bising** (*audible noise*), **ozon & NOx → asam nitrat** yang mengorosi konduktor/isolator.
- **Arus korona tak sinus → harmonisa (ketiga)** ⚑.
- **Efek baik:** korona **meredam/menurunkan kecuraman gelombang berjalan** (surja petir) ⚑, membantu proteksi.

### D6. Cara mengurangi
**Diameter konduktor diperbesar** (ACSR, konduktor berongga), **konduktor berkas (bundle) 2/3/4**, **permukaan licin/bersih**, **jarak antarfasa diperbesar**, **cincin korona (*grading ring*)** di ujung isolator dan peralatan GI.

### D7. Contoh hitungan
1. r = 1 cm, s = 400 cm, δ = 1, m₀ = 0,85 → **V_d = 21,1·0,85·1·ln400 ≈ 107 kV fasa (≈ 186 kV antarfasa)**.
2. Visual, m_v = 0,72: 21,1·0,72·1·1,3·5,99 ≈ **118 kV fasa** (> V_d ✔).
3. Rugi pada V = 127 kV fasa (saluran 220 kV), f = 50: 241·75·0,05·(127 − 107)²·10⁻⁵ ≈ **3,6 kW/km/fasa**.
- Saluran 150 kV (fasa 87 kV) → tanpa korona saat cerah; saat hujan m efektif turun → korona. SUTET 500 kV (fasa 289 kV) → perlu **berkas 4 konduktor**.

### D8. Manfaat korona (sering PG)
**Presipitator elektrostatis (ESP)** di PLTU; **generator ozon** (pengolahan air); perlakuan permukaan plastik; **mesin fotokopi/printer laser**; fotografi Kirlian; penghancur polutan organik.

---

## E. FENOMENA PETIR (+ pentanahan pendukung)

### E1. Proses terjadinya (urutan esai + sketsa)
1. **Awan kumulonimbus:** udara panas lembap naik kuat (*updraught*) hingga ±15 km.
2. **Pemisahan muatan:** tumbukan **kristal es** dan **butiran es (hail/graupel)**. **Kristal es (+)** ringan → **atas**; **hail (−)** → **tengah/bawah (±6 km)**; kantong (+) kecil di dasar awan. Tanah di bawah terinduksi **(+)**.
3. **Medan awal:** 0,5–10 kV/cm → ionisasi mulai.
4. **Lidah petir bertingkat (*stepped leader*):** muatan (−) turun **±50 m per langkah**, jeda **±50 µs**, kanal ±5 cm, bercabang.
5. **Lidah penyambut (*upward streamer*)** dari objek tinggi (menara, pohon, finial) → bertemu → **titik sambar**. Jarak saat bertemu = **jarak sambar (*striking distance*)**.
6. **Sambaran balik (*return stroke*):** arus puncak puluhan kA (median ±30 kA ⚑), kanal **20.000–30.000 °C**, udara memuai eksplosif → **guntur**.
7. **Sambaran susulan (*subsequent*)** lewat kanal yang sama (*dart leader*), jeda puluhan ms, 3–4 kali rata-rata ⚑.

### E2. Fakta & parameter
- **±90% sambaran awan–tanah = negatif ke bawah.** Jenis lain: negatif ke atas, positif ke bawah, positif ke atas (dari objek sangat tinggi). Sebagian besar peluahan terjadi **di dalam awan/antarawan**.
- **Gelombang uji:** arus petir **10/350 µs** (sambaran langsung, arester kelas B/Tipe 1); **8/20 µs** (surja induksi, kelas C/Tipe 2); tegangan **1,2/50 µs**.
- **Tingkat proteksi IEC 61024-1/62305:** I = **200 kA**, II = 150 kA, III–IV = 100 kA. ⚑ Level I: Q ≈ 300 C, W/R ≈ 10 MJ/Ω; radius **bola bergulir** I/II/III/IV = **20/30/45/60 m**.
- **Hari guruh (IKL, isokeraunic level)** = jumlah hari per tahun terdengar guntur. Indonesia sangat tinggi; **Bogor** termasuk tertinggi di dunia. Kerapatan sambaran ⚑ **N_g ≈ 0,04·T_d^1,25** sambaran/km²/tahun.
- **Klaim asuransi akibat tegangan lebih/surja = 31%** (porsi terbesar, slide).

### E3. Dampak & rumus

| Kasus | Mekanisme | Rumus |
|---|---|---|
| Sambaran langsung ke bangunan | panas, logam meleleh, kebakaran, gaya mekanis | **W/R = ∫i²dt** (energi spesifik); **Q = ∫i dt** (muatan) |
| Sambaran langsung ke kawat fasa | arus terbagi dua ke kedua arah → gelombang berjalan | **U = Z_w·I/2**, Z_w ≈ 400–500 Ω |
| Sambaran ke menara/kawat tanah | potensial menara naik → **lompatan balik (*back flashover*)** | **U = i·R_kaki menara** |
| Sambaran ke bangunan berpenangkal | **kenaikan potensial tanah** dibawa ke instalasi | **U = i·R_pentanahan** → **ikatan ekipotensial** |
| Sambaran dekat / kabel sejajar | **kopling induktif** ke loop kabel | **u = M·(di/dt)_maks** |
| Switching motor, trafo, las | energi induktif kembali ke jaringan | surja hubung |

- **Kegagalan perisai (*shielding failure*)** = petir lolos dari kawat tanah dan langsung kena kawat fasa. Arus kritis ⚑ **I_c = 2·V_50%/Z**: isolator 650 kV, Z = 400 Ω → **I_c ≈ 3,3 kA**, sehingga hampir semua sambaran langsung ke fasa menimbulkan lompatan.
- **Pembagian arus (IEC 61312):** **50% ke tanah**, 50% lewat instalasi logam (±10% masing-masing ke pipa air, gas, minyak, pembuangan, catu daya; ≤ 5% atau 5 kA ke saluran data).
- **Zona Proteksi Petir (LPZ 0A → 0B → 1 → 2):** tiap batas zona diberi perisai + arester: **kelas B (< 4 kV) → C (< 2,5 kV) → D (< 1,5 kV)**, semua diikat ke **rel ekipotensial (PAS)**.

### E4. Proteksi
- **Eksternal:** **penangkap/finial** (metode sudut proteksi, bola bergulir, jala) + **konduktor turun** + **elektroda pentanahan**.
- **Internal:** **ikatan ekipotensial** + **arester bertingkat (SPD) B/C/D** + perisai (LPZ).
- **Saluran transmisi:** **kawat tanah (OHGW)** di puncak menara (sudut perisai), **tahanan kaki menara rendah (≤ 10 Ω)**, **counterpoise** di tanah berbatu, arester saluran.

### E5. Contoh hitungan
1. I = 20 kA ke kawat fasa, Z = 400 Ω → **U = 4 MV** → isolator BIL 650 kV pasti lompat → perlu OHGW.
2. i = 50 kA, R = 5 Ω → **U = 250 kV** kenaikan potensial tanah.
3. M = 0,5 µH, di/dt = 40 kA/µs → **u = 20 kV** pada loop kabel.
4. Lompatan balik: i = 30 kA, R_kaki = 20 Ω → U_menara = **600 kV** ≈ BIL isolator → turunkan R ke 5 Ω → 150 kV, aman.
5. T_d = 200 hari ⚑ → N_g ≈ 0,04·200^1,25 ≈ **30 sambaran/km²/tahun**.

### E6. Pentanahan (pendukung, bila disinggung di esai petir)
- Tujuan: **keselamatan manusia (tegangan langkah & sentuh)**, **jalur arus gangguan/petir**, **proteksi peralatan**. Target slide **< 0,5 Ω** (GI); menara ≤ 10 Ω.
- ρ tanah dipengaruhi **jenis tanah, kelembapan (elektrolit), suhu**. Ukur ρ: **Wenner 4 titik ρ = 2πaR** ⚑; tahanan: **metode jatuh tegangan (3 titik)**.
- Batang tunggal ⚑ **R = (ρ/2πL)[ln(4L/a) − 1]**. Perkecil R: **lebih dalam, paralel (jarak ≥ 2× panjang), grid/mesh, bahan elektrolit (bentonit)**.

---

## F. 40 "jebakan" pilihan ganda (hafal cepat)

**Koordinasi isolasi**
1. Gelombang di ujung terbuka → tegangan **2×**, arus 0.
2. Z saluran udara **400–500 Ω**; kabel jauh lebih kecil (30–60 Ω).
3. Kurva V-t **naik** ketika waktu makin singkat.
4. Arester harus **di bawah** kurva V-t peralatan dan **di atas** tegangan operasi maks.
5. Arester dipasang **sedekat mungkin** dengan trafo (bukan dekat sumber).
6. Surja hubung dominan pada **TET (≥ 345 kV)**; petir dominan di bawahnya.
7. Pentanahan efektif: **R₀/X₁ ≤ 1, X₀/X₁ ≤ 3** → arester **80%**.
8. **SIL ≈ 0,83 BIL**; K_IA ditambah **30 kV**.
9. Gelombang standar BIL = **1,2/50 µs**.
10. Arester ZnO **tanpa sela seri**; SiC **perlu sela seri**.

**Tak merusak**
11. **δ = 90° − φ**; isolasi ideal tan δ = **0**.
12. tan δ naik terhadap **tegangan** → **rongga**; naik tajam terhadap **suhu** → **air**.
13. Schering: **C_x = C₂R₄/R₃**, **tan δ = ωC₄R₄**, R₄ = **318,32 Ω**.
14. Kapasitor standar Schering: **tanpa rugi, berisi gas bertekanan**.
15. **PI = R₁₀/R₁**; kelas A > **1,5**, kelas B > **2,5**.
16. PI rendah = **basah/kotor**, bukan "isolasi tebal".
17. Arus yang paling cepat hilang = **arus pengisian kapasitif**; yang konstan = **arus bocor**.
18. Suhu naik → tahanan isolasi **turun**.
19. Rugi dielektrik ∝ **V²·f·C·tan δ**.
20. Uji tak merusak memakai tegangan **≤ tegangan kerja**.

**Tesla**
21. Tesla = trafo resonansi **berinti udara**.
22. Syarat resonansi **L₁C₁ = L₂C₂**.
23. **V₂/V₁ = √(C₁/C₂) = √(L₂/L₁)**.
24. Keluaran: **osilasi teredam frekuensi tinggi**.
25. Kegunaan utama: **uji isolator porselen** (cacat/retak).
26. Sela percik ada di sisi **primer**.

**Korona**
27. Kekuatan udara **30 kV/cm puncak = 21,1 kV/cm rms**.
28. Korona terjadi pada **medan tak seragam**.
29. **V_visual > V_disruptif**.
30. m: licin **1**, serabut **0,8–0,87**.
31. Rugi ∝ **(V − V_d)²**, dan ∝ **(f + 25)**.
32. δ turun (dataran tinggi/panas) → korona **lebih mudah**.
33. Hujan → korona **naik**.
34. Pengurang: **konduktor berkas**, diameter besar.
35. Manfaat: **ESP, ozon, fotokopi**.
36. Sumber elektron awal: **sinar kosmik/radioaktif**.

**Petir**
37. **90% negatif ke bawah**; kristal es **(+) di atas**, hail **(−) di bawah**.
38. Lidah bertingkat **50 m / 50 µs**; kanal **20.000–30.000 °C**.
39. Tingkat proteksi I = **200 kA**; arus langsung **10/350**, induksi **8/20**.
40. **U = ZI/2** (sambaran fasa), **U = iR** (lompatan balik), **u = M di/dt** (induksi); **50% ke tanah**.

---

## G. Latihan pilihan ganda (20 soal, kunci di bawah)

1. Tegangan surja 500 kV tiba di ujung trafo terbuka. Tegangan di terminal trafo ≈ … a) 250 kV b) 500 kV c) 1000 kV d) 0
2. Tujuan koordinasi isolasi yang paling tepat: a) memperbesar BIL b) perlindungan + ekonomi c) menghilangkan petir d) menurunkan Z
3. Pada TET 500 kV, tingkat isolasi terutama ditentukan oleh: a) surja petir b) surja hubung c) tegangan bertahan d) korona
4. Kurva perlindungan arester harus terletak: a) di atas kurva V-t peralatan b) berpotongan c) di bawah dengan margin d) sama
5. Arus arester untuk V = 800 kV, V_a = 300 kV, Z = 500 Ω: a) 1 kA b) 2,6 kA c) 3,2 kA d) 1,6 kA
6. tan δ yang naik terhadap kenaikan tegangan menandakan: a) isolasi sehat b) rongga udara c) suhu rendah d) C besar
7. Pada jembatan Schering, tan δ = a) C₂R₄/R₃ b) ωC₄R₄ c) ωC₂R₃ d) R₃/R₄
8. Indeks polarisasi adalah: a) R₁/R₁₀ b) R₁₀/R₁ c) R₆₀ₛ/R₃₀ₛ d) V/I
9. Motor dengan PI = 1,1 sebaiknya: a) langsung dioperasikan b) dikeringkan dulu c) diuji impuls d) dinaikkan tegangannya
10. Komponen arus uji DC yang konstan terhadap waktu: a) kapasitif b) absorpsi c) bocor d) polarisasi
11. Kumparan Tesla adalah trafo: a) inti besi b) resonansi inti udara c) kaskade d) ukur
12. C₁ = 8 nF, C₂ = 32 pF, V₁ = 10 kV, ideal. V₂ = a) 50 kV b) 158 kV c) 250 kV d) 2,5 MV
13. Kegunaan utama tegangan frekuensi tinggi Tesla: a) uji kabel DC b) uji isolator porselen c) uji minyak d) uji tahanan pentanahan
14. Kuat medan tembus udara (rms) yang dipakai rumus Peek: a) 30 kV/cm b) 21,1 kV/cm c) 10 kV/cm d) 3 kV/cm
15. Cara paling efektif mengurangi korona SUTET: a) memperkecil diameter b) konduktor berkas c) menaikkan tegangan d) memperkecil jarak fasa
16. Faktor m untuk konduktor serabut: a) 1 b) 0,92–0,98 c) 0,8–0,87 d) 0,5
17. Bila tekanan udara turun (dataran tinggi), tegangan kritis korona: a) naik b) turun c) tetap d) nol
18. Sebagian besar sambaran awan–tanah adalah: a) positif ke atas b) negatif ke bawah c) positif ke bawah d) negatif ke atas
19. Petir 40 kA menyambar menara dengan R kaki 15 Ω. Kenaikan potensial menara ≈ a) 60 kV b) 600 kV c) 2,7 kV d) 6 MV
20. Bentuk gelombang arus uji untuk arester kelas B (sambaran langsung): a) 1,2/50 b) 8/20 c) 10/350 d) 250/2500

**Kunci:** 1c · 2b · 3b · 4c · 5b [(1600−300)/500 = 2,6 kA] · 6b · 7b · 8b · 9b · 10c · 11b · 12b [10·√250 ≈ 158 kV] · 13b · 14b · 15b · 16c · 17b · 18b · 19b [40·15 = 600 kV] · 20c

---

## H. Prediksi 5 esai + kerangka jawaban

**1. Koordinasi isolasi.** *"Jelaskan pengertian koordinasi isolasi, cara kerja arester, dan mengapa arester dipasang dekat trafo. Hitung arus arester dan margin perlindungan."*
→ Definisi + 2 tujuan → gelombang berjalan & pantulan 2V (sketsa saluran–trafo) → kurva V-t vs kurva arester (sketsa, tunjukkan margin) → 3 tahap kerja arester + 5 syarat → rumus I_a, IM, V_trafo = V_a + 2SD/v → hitung → contoh GI 150 kV.

**2. Pengujian tak merusak.** *"Jelaskan tan δ dan asal rugi dielektrik, jembatan Schering, serta indeks polarisasi."*
→ Definisi uji tak merusak + tujuan → diagram fasor I_C, I_R, δ → P = V²ωC tan δ → sketsa Schering + C_x, tan δ, trik 318,32 Ω → kurva tan δ vs V (tip-up = rongga) dan vs suhu (air) → 3 komponen arus DC, PI dan kriterianya, koreksi suhu → kasus bushing/motor banjir.

**3. Tesla.** *"Jelaskan prinsip kerja kumparan Tesla dan kegunaannya dalam pengujian."*
→ Definisi → sketsa rangkaian (trafo penaik, C₁, sela, L₁, L₂, C₂) → 5 langkah kerja → L₁C₁ = L₂C₂, f, V₂ = V₁√(C₁/C₂) → mengapa f tinggi menguji porselen (pemanasan di cacat, peluahan permukaan) → kelebihan/kekurangan → hitung.

**4. Korona.** *"Jelaskan mekanisme korona, faktor yang memengaruhi, akibat, dan cara mengurangi."*
→ Definisi → 8 langkah mekanisme (elektron awal → banjiran → fotoionisasi → Townsend → medan tak seragam) + sketsa → V_d dan V_v (Peek), beda keduanya → 4 faktor → akibat (rugi, RI, bising, ozon) + rugi Peek → cara mengurangi → manfaat (ESP, ozon).

**5. Petir.** *"Jelaskan proses terjadinya petir dan dampaknya pada sistem tenaga serta cara perlindungannya."*
→ Sketsa awan (+ atas, − bawah, tanah +) → 7 tahap (stepped leader 50 m/50 µs, return stroke, guntur) → fakta 90% negatif → dampak: sambaran langsung U = ZI/2, lompatan balik U = iR, induksi M di/dt, kenaikan potensial tanah → proteksi: OHGW, R kaki menara rendah, arester, LPZ B/C/D, ekipotensial → kasus Indonesia (hari guruh tinggi).

---

## I. Lembar rumus final (tulis ulang dari ingatan sebelum masuk ruang)

| Materi | Rumus |
|---|---|
| Koordinasi | Z = √(L/C); Γ = (Z₂−Z₁)/(Z₂+Z₁); τ = 2Z₂/(Z₁+Z₂); I_a = (2V − V_a)/Z; IM = (BIL/K_IA − 1)·100%; SSM = (SIL/K_SSA − 1)·100%; SIL = 0,83 BIL; V_t = V_a + 2SD/v |
| Tak merusak | δ = 90° − φ; tan δ = I_R/I_C; P = V²ωC tan δ; C_x = C₂R₄/R₃; tan δ = ωC₄R₄; PI = R₁₀/R₁; R_min = V/(P+1000) MΩ; f = 10^(A(T₂−T₁)) |
| Tesla | f = 1/(2π√LC); L₁C₁ = L₂C₂; V₂ = ηV₁√(C₁/C₂) = ηV₁√(L₂/L₁); k = M/√(L₁L₂); f₁,₂ = f₀/√(1±k) |
| Korona | n = n₀e^(αx); eV = ½mv²; hν ≥ eV_i; γ(e^(αd) − 1) = 1; δ = 3,92b/(273+t); V_d = 21,1δm r ln(s/r); V_v = 21,1δm_v r(1+0,3/√(δr))ln(s/r); P = (241/δ)(f+25)√(r/s)(V−V_d)²·10⁻⁵ |
| Petir | U = ZI/2; U = iR; u = M di/dt; W/R = ∫i²dt; Q = ∫i dt; I_c = 2V₅₀/Z; ρ = 2πaR; R = (ρ/2πL)[ln(4L/a) − 1] |
