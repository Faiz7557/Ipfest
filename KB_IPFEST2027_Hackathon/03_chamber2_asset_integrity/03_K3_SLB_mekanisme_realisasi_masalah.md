# K3 di Operasi Lapangan SLB: Mekanisme, Realisasi, dan Masalah yang Bisa Diselesaikan ML (Chamber 2)

Disusun 9 Desember 2026. Ini sintesis dua catatan riset kerja di folder [_kerja_K3_SLB/](_kerja_K3_SLB/):

- [A_SLB_OSHA_BSEE.md](_kerja_K3_SLB/A_SLB_OSHA_BSEE.md): data keselamatan SLB sendiri 2019-2025, Form 10-K, OSHA Severe Injury Reports, BSEE, NRC, Havtil, dan UK HSE.
- [B_IOGP_Indonesia_dataset.md](_kerja_K3_SLB/B_IOGP_Indonesia_dataset.md): benchmark IOGP dan BLS/NIOSH, konteks Indonesia, dan dataset publik baru.

Sumber lengkap, narasi insiden, dan tabel rinci ada di dua berkas itu. Dokumen ini hanya membawa angka yang dibutuhkan untuk mengambil keputusan.

## Legenda

| Tanda | Arti |
|---|---|
| [dibaca] | Sumber primer dibuka dan angkanya dibaca. |
| [dicek ulang] | Angka dibaca lagi dari sumber oleh orkestrator, terpisah dari subagen. |
| [sekunder] | Dari ringkasan pihak ketiga, misalnya JPT yang mengutip ringkasan eksekutif IOGP, karena PDF IOGP terkunci formulir. |
| [hitungan] | Hitungan sendiri dari angka bersumber. |

## Ringkasan

1. **Hipotesis "K3 SLB buruk" gugur, jadi masalahnya dibingkai ulang.**
   - TRIR SLB 2024 sebesar 0,70 per juta jam, sekitar 14% di bawah rata-rata IOGP (0,81).
   - Tren 2019 ke 2025 turun (1,10 ke 0,64), walau sempat naik lagi pada 2022-2024.
   - Masalahnya karena itu bukan "kinerja K3 buruk", melainkan **pola kegagalan yang tetap berulang meskipun program sudah ada**.
2. **TRIR rendah, FAR tidak.**
   - FAR SLB 2024 sebesar 0,78 per 100 juta jam, praktis sama dengan rata-rata IOGP (0,77).
   - FAR rata-rata 2019-2025 sebesar 0,73 [hitungan], setara level IOGP 2023-2024.
   - Cedera ringan turun, tetapi kematian tidak ikut turun sebanding. Ini pola klasik: indikator recordable tidak menangkap prekursor cedera serius dan fatal (serious injury and fatality, SIF).
   - SLB tidak memublikasikan penyebab 18 fatalitasnya (2019-2025), indikator Tier 1/2, near-miss rate, maupun HiPo rate.
3. **Tiga failure mode dominan untuk operasi wellsite SLB:**
   - FM1: line of fire, terutama tangan terjepit dan tertimpa.
   - FM2: pelepasan energi tekanan atau hidrokarbon (LOPC) dan kegagalan barrier prosedural pada bahaya khas wellsite.
   - FM3: transportasi darat.
4. **Kandidat ML terkuat (K1): klasifikasi potensi SIF dan kategori insiden dari narasi laporan.**
   - Datanya publik, nyata, dan berlabel: 2.579 laporan OSHA untuk NAICS 213111/213112.
   - Kandidat ini menjawab langsung celah pada poin 2.
   - Kandidat paling sejalan dengan rumusan Chamber 2 adalah K3 (early warning anomali tekanan sumur), tetapi datanya hanya proksi.

---

## 1. Kinerja keselamatan SLB dibanding benchmark

### 1.1 SLB per tahun (karyawan + kontraktor)

Sumber: SLB Performance Data 2021, 2022, dan 2025, serta Sustainability Report 2024 hlm. 53 [dibaca]. Baris 2023-2025 dicek ulang langsung dari PDF Performance Data 2025 [dicek ulang]. Penyebutnya per 1 juta jam kerja, kecuali FAR (per 100 juta jam) dan AAR (per juta mil). Cakupan jam kontraktor 100%. Data diaudit pihak ketiga (PwC untuk 2019-2021, attest untuk 2024-2025).

| Metrik | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| Fatalitas total (karyawan / kontraktor) | 3 (2/1) | 3 (1/2) | 5 (2/3) | 3 (1/2) | 0 | 3 (2/1) | 1 (0/1) |
| FAR | 0,75 | 0,95 | 1,72 | 0,90 | 0 | 0,78 | 0,27 |
| TRIR (insiden) | 1,10 | 0,73 | 0,75 | 0,59 | 0,59 | 0,70 | 0,64 |
| LTIR | 0,52 | 0,37 | 0,45 | 0,32 | 0,32 | 0,39 | 0,35 |
| Automotive Accident Rate | 0,30 | 0,23 | 0,21 | 0,22 | 0,26 | 0,24 | 0,21 |
| Jam kerja total, juta [hitungan] | ~398 | ~318 | ~292 | ~334 | ~366 | ~384 | ~373 |

Catatan:
- Penurunan tajam 2019 ke 2020 sebagian adalah efek portofolio. Bisnis hydraulic fracturing darat Amerika Utara dijual akhir 2020, dan pandemi menekan jam kerja.
- Label "TRIR" di SLB kadang berarti incident (termasuk penyakit akibat kerja), kadang injury. Versi "as per IOGP" untuk 2025 adalah 0,63.

### 1.2 SLB dibanding benchmark

| Metrik | SLB | Benchmark | Selisih [hitungan] | Tanda benchmark |
|---|---|---|---|---|
| TRIR 2024 (per juta jam) | 0,70 | IOGP 0,81 | SLB 14% lebih rendah | [sekunder] JPT, 2 Jul 2025 |
| FAR 2024 (per 100 juta jam) | 0,78 | IOGP 0,77 | setara | [sekunder] |
| FAR 2025 | 0,27 | IOGP naik 75% dari 2024 (perkiraan kasar ~1,35) | SLB lebih rendah | [dibaca] blog IOGP Juni 2026; nilai absolut [hitungan] |
| FAR rata-rata 2019-2025 | 0,73 (18 / ~2.466 juta jam) | IOGP 2023: 0,82; 2024: 0,77 | setara | [sekunder] |
| Fatalitas per 1.000 recordable, 2019-2025 | 9,9 | tidak ada pembanding | | [hitungan] |
| Porsi amputasi di laporan cedera berat OSHA 2015-2025 | 39% (18/46) | NAICS 213111+213112: 30,1% (n = 2.579) | SLB lebih tinggi | [dicek ulang] skrip dijalankan ulang |
| TRC per 100 FTE, sektor jasa migas AS 2024 | tidak dilaporkan | 213112: 0,8 (sekitar 4,0 per juta jam) | definisi dan populasi berbeda, jangan dibandingkan langsung | [dibaca] BLS SOII |

Benchmark IOGP 2024 berasal dari ringkasan JPT. Ringkasan itu tidak memberi pemisahan company vs contractor untuk FAR atau TRIR.

---

## 2. Pareto failure mode

Tiga lensa dipakai karena setiap sumber menangkap bagian yang berbeda. Persentase antarsumber tidak bisa dijumlahkan karena taksonominya berbeda (OIICS, NIOSH FOG, IOGP).

| Kategori | Fatal, jasa migas AS (BLS CFOI 213112, 2023 / 2024) | Fatal, NIOSH FOG 2014-2019 (n = 470) | Cedera berat SLB (OSHA SIR, n = 46) | Cedera berat industri 213111+213112 (SIR, n = 2.579) | IOGP global |
|---|---|---|---|---|---|
| Transportasi darat | 51% / 53% | 26,8% | 2,2% (forklift) | 4,0% | 2025: land transport masuk 3 aktivitas teratas |
| Contact: caught in/between + struck by | 22% / 23% | 21,7% (+ pressure 1,7%) | 60,9% (26,1 + 23,9 + 10,9) | 59,9% | 2025: line of fire penyebab no. 1 |
| Ledakan, kebakaran, pelepasan | tidak dipublikasikan (sel disensor) | 27,2% | 0% | 7,4% | 2024: 13 dari 32 korban (41%) |
| Jatuh | tidak dipublikasikan | 4,9% | 19,6% | 15,5% | 2025: no. 3 |
| Paparan (panas, kimia, radiasi, listrik) | 11% / 9% | 10,0% | 13,0% | 7,4% | |

Tanda per kolom: CFOI [dicek ulang]; FOG, persentase [dicek ulang]; SIR [dicek ulang, hitungan]; IOGP 2025 [dibaca], IOGP 2024 [sekunder]. Detail angka ada di berkas A bagian 3 dan 6, serta berkas B bagian 1-2.

Pareto 53 insiden SLB yang terlacak (46 laporan SIR ditambah 7 kasus dari BSEE, NRC, Havtil, dan UK HSE) [hitungan, berkas A bagian 6.3]:

| Kategori | Jumlah | Kumulatif |
|---|---|---|
| Caught in/between | 22 | 41,5% |
| Exposure | 9 | 58,5% |
| Struck by dan dropped object | 8 | 73,6% |

Dari ketiga lensa itu, dipilih tiga failure mode:

| Failure mode | Alasan dipilih | Kekuatan bukti untuk SLB |
|---|---|---|
| **FM1. Line of fire (tangan terjepit, tertimpa, dropped object)** | Dominan di semua lensa cedera berat. IOGP 2025 menyebutnya penyebab no. 1. SLB sendiri menulis sekitar 50% cedera pribadi mengenai tangan, lengan, dan jari. | Kuat: data SLB, data OSHA, dan klaim SLB saling cocok. |
| **FM2. Pelepasan tekanan / LOPC dan kegagalan barrier prosedural** | Konsekuensinya paling besar dan paling sejalan dengan rumusan Chamber 2 (gas release, fire, kick). | Sedang. Kejadiannya jarang tetapi berulang dengan pola yang sama (bagian 3). |
| **FM3. Transportasi darat** | Pembunuh no. 1 di kontraktor jasa AS. | Lemah untuk SLB: SLB tidak memublikasikan penyebab fatalitasnya, dan AAR-nya stabil rendah. |

Kandidat yang tidak dipilih:
- **Sumber radioaktif tertinggal di rig floor.** Bahaya ini khas SLB (NRC 2002, UK HSE 2008), tetapi tidak ada dataset untuk melatih model, jadi gugur.
- **Jatuh dari ketinggian.** Peringkat no. 3 di IOGP 2025, tetapi kurang khas wellsite.

---

## 3. Mekanisme yang diklaim vs realisasi

Kutipan mekanisme di bawah diambil dari situs dan laporan SLB [dibaca, berkas A bagian 1.3].

### FM1. Line of fire

| Mekanisme yang diklaim SLB | Realisasi yang teramati | Jarak |
|---|---|---|
| Program Hands Clear (2025) dalam SLB Injury Prevention Program, dengan "8 Hands Safety Commitments" | SLB sendiri menulis sekitar 50% cedera pribadi mengenai tangan, lengan, dan jari. Porsi amputasi di laporan cedera berat SLB di AS 39%, lebih tinggi dari industri (30,1%) [dicek ulang]. | Program yang menyasar tangan justru muncul karena masalah ini tetap dominan. Efek program belum terukur publik. |
| Kampanye Life-Saving Rules, termasuk Line of Fire; "4 Pillars of Mechanical Lifting"; pelatihan dropped object; global machinery register (lebih dari 6.000 mesin) | 12 kejadian caught in dan 11 struck by (OIICS, termasuk benda jatuh) di SIR 2015-2025 [dicek ulang]. Contoh polanya: rig-down cement head, treating iron, plug catcher, dan wellhead dengan forklift. | Kontrolnya administratif dan perilaku. Tidak ada pemantauan kepatuhan yang dilaporkan secara terukur. |
| "AI-based computer vision" di rig untuk memperingatkan kondisi berisiko (SR24 hlm. 23) | Tidak ada metrik cakupan atau efeknya. | Klaim tanpa angka. Juga berarti deteksi line of fire dengan kamera sudah menjadi wilayah SLB sendiri (risiko kebaruan rendah, lihat K2). |

### FM2. Pelepasan tekanan / LOPC dan barrier prosedural

| Mekanisme yang diklaim SLB | Realisasi yang teramati | Jarak |
|---|---|---|
| Menghapus "zero-tolerance events"; manajemen bahan berbahaya dan sumber radiasi; audit penuh dalam tiga tahun | Indikator Tier 1/2 API RP 754 tidak dipublikasikan. Yang ada hanya kejadian tumpahan lebih dari 1 bbl: 5 (2022), 7 (2023), 7 (2024), yang tidak turun. Jumlah ZTE juga tidak dipublikasikan. | Tidak ada indikator process safety publik. Tren tumpahan tidak membaik. |
| Komunikasi bahaya dan manajemen perubahan dalam sistem manajemen (ISO 45001) | Gullfaks C, Jan 2023 (Havtil): coiled tubing patah akibat H2S dari reaksi kimia yang dipompa; pekerja dek terpapar H2S. Ada ketidaksesuaian untuk SLB soal informasi kompatibilitas kimia yang tidak sampai ke pengguna [dibaca, halaman ringkasan]. | Barrier informasi gagal di antarmuka antarorganisasi. |
| Prosedur pressure control dan bleed-off | Mentone TX, 2018 (SIR): crown valve meletup saat melepas tekanan, dua pekerja cedera. | Pelepasan energi tersimpan; kejadiannya tercatat sebagai cedera biasa, bukan kejadian process safety. |
| Prosedur sumber radioaktif (survei, pengembalian ke kontainer) | NRC 2002: sumber Cs-137 tertinggal 56 jam, catatan survei dipalsukan, 13 orang melampaui batas dosis. UK HSE 2008: pola yang sama di Ensco 101. | Barrier prosedural bisa dilewati tanpa terdeteksi. Kasusnya lama, tetapi polanya sama dengan Gullfaks C: kontrol hanya ada di kertas. |
| Peran sebagai kontraktor perforasi | Blowout ST 220 / Hercules 265 (2013): SLB memasok TCP gun dan packer. BSEE menempatkan penyebab utama pada operator dan kontraktor rig [dibaca]. | Bukti melawan: SLB bukan penyebab utama. |

### FM3. Transportasi darat

| Mekanisme yang diklaim SLB | Realisasi yang teramati | Jarak |
|---|---|---|
| Global Journey Management Center sebagai "control tower"; penilaian risiko rute, otorisasi pra-perjalanan, penilaian kelelahan; video telematics berbasis AI di seluruh armada (lebih dari 25.000 kendaraan) | AAR 0,21 sampai 0,30 per juta mil, nyaris datar 2020-2025 (0,23 ke 0,21). Penyebab fatalitas tidak dipublikasikan, jadi porsi transportasi dalam 18 fatalitas tidak diketahui. | Kinerjanya sudah baik dan stabil; tambahan teknologi tidak terlihat mengubah angka. Ruang kontribusi tim mahasiswa kecil. |

Pola lintas failure mode: kontrol SLB banyak berupa program, aturan, dan kampanye, sedangkan yang dipublikasikan hanya indikator lagging (TRIR, LTIR, FAR). Indikator leading yang SLB klaim ada (near miss, HiPo, Stop Work) tidak pernah diberi angka publik. Indeks SASB di SR24 bahkan merujuk near-miss frequency ke hlm. 53, padahal halaman itu tidak memuat angka near miss [dibaca].

---

## 4. Kandidat problem statement ML

Aturan seleksi: kandidat tanpa dataset publik gugur. Urutan di bawah dari yang paling didukung temuan.

### K1. Klasifikasi potensi SIF dan kategori insiden dari narasi laporan (NLP)

- **Masalah.** TRIR SLB lebih baik dari rata-rata IOGP, tetapi FAR-nya setara rata-rata. Laporan recordable dan near miss menumpuk tanpa penanda mana yang berpotensi menjadi SIF. Investigasi HiPo diklaim ada, tetapi hasilnya tidak terukur publik. Ditjen Migas juga menyebut 50% fatalitas hulu 2025 terjadi saat inspeksi dan pemeliharaan, area yang laporannya berupa teks.
- **Input dan output.** Input: narasi teks laporan insiden atau near miss. Output:
  - kategori IOGP (caught in, struck by, fall, fire/explosion, exposure, transport);
  - skor potensi SIF;
  - pemetaan ke Life-Saving Rule yang dilanggar.
- **Data:**
  - Latih dan uji: OSHA Severe Injury Reports 2015-2025, subset NAICS 213111+213112 (2.579 laporan, nyata). Labelnya kode event OIICS, amputasi, rawat inap, nature, dan bagian tubuh. Data lengkap SIR (semua industri) bisa dipakai untuk pre-training.
  - Uji eksternal: ConstructCIE (530 narasi, 4 kelas, domain konstruksi).
  - Studi kasus: 46 laporan SLB (`_kerja_K3_SLB/data/sir_slb_rows.csv`).
  - Taksonomi label: dataset IOGP Life-Saving Rules versi 2018 (SmartQHSE, CC BY 4.0).
- **Metrik:**
  - macro-F1 kategori insiden;
  - recall dan PR-AUC untuk kelas amputasi (proksi SIF);
  - kalibrasi (Brier score);
  - performa pada 46 laporan SLB yang dipisah dari data latih.
- **Baseline wajib:** pencocokan kata kunci dan TF-IDF + regresi logistik, sebelum memakai model transformer.
- **Kriteria gagal:**
  - Model tidak mengalahkan baseline TF-IDF.
  - Kinerja runtuh setelah kata hasil (amputated, fracture, hospitalized) dimasking dari narasi. Masking ini wajib supaya label tidak bocor.
- **Keterbatasan:**
  - Amputasi hanya proksi SIF.
  - SIR hanya memuat cedera berat di negara bagian federal OSHA, tanpa fatalitas.
  - Bahasa Inggris AS, bukan laporan Indonesia.

### K2. Zona line of fire dinamis untuk tangan dan tubuh (computer vision)

- **Masalah.** FM1 adalah failure mode paling konsisten pada SLB: tangan terjepit dan tertimpa saat rig-up/rig-down, saat menangani treating iron, dan saat mengangkat beban.
- **Input dan output.** Input: video CCTV area kerja ditambah status operasi (bertekanan atau sedang mengangkat). Output: peringatan saat tangan atau tubuh masuk zona bahaya. Zona hanya aktif ketika status operasinya berbahaya.
- **Data:**
  - SH17: 8.099 citra, 17 kelas termasuk Hands dan Gloves (sudah di katalog KB).
  - SynthSite: video sintetis pekerja di zona jatuh beban gantung, dengan label worker_in_fz.
  - Construction Site Safety (Roboflow, CC BY 4.0, dari cuplikan).
- **Metrik:** mAP50 per kelas (Hands, Person); recall orang-dalam-zona; jumlah alarm palsu per jam video.
- **Kriteria gagal:** performa turun tajam dari data sintetis ke citra nyata, atau alarm palsu terlalu banyak untuk dipakai di lapangan.
- **Risiko:**
  - Tidak ada video wellsite berlabel yang publik.
  - SLB sudah mengklaim memakai computer vision di rig.
  - KB sudah mencatat bahwa deteksi unsafe act dengan CCTV saja tergolong komoditas. Diferensiasi harus datang dari logika zona yang terikat status tekanan atau pengangkatan.

### K3. Early warning anomali tekanan dan kondisi sumur sebelum LOPC

- **Masalah.** FM2 adalah konsekuensi terbesar dan paling sejalan dengan Chamber 2. Contohnya pelepasan tekanan saat bleed-off, patahnya coiled tubing, dan kick setelah perforasi (ST 220). SLB tidak memublikasikan indikator Tier 1/2, dan IOGP mencatat jumlah Tier 1 PSE 2025 tidak turun.
- **Input dan output.** Input: deret waktu tekanan, suhu, dan status katup. Output: deteksi dini kejadian abnormal beserta lead time-nya.
- **Data:**
  - Petrobras 3W v2.0.0: nyata, berlabel ahli, CC BY 4.0 (sudah di katalog KB).
  - UK HSE Offshore Hydrocarbon Releases 1992-2016 (XLSX, Open Government Licence v3.0) untuk frekuensi dan klasifikasi keparahan pelepasan. Isinya belum dibuka.
  - Utah FORGE 2024: data pressure pumping lapangan, tanpa label kejadian, sumur geotermal.
- **Metrik:** F1 tingkat kejadian; lead time deteksi; alarm palsu per hari.
- **Kriteria gagal:** kejadian di 3W (sumur produksi) tidak analog dengan kegagalan treating line atau coiled tubing. Ini gap domain yang harus dinyatakan terbuka.

### Ditimbang lalu tidak dipilih

| Kandidat | Alasan |
|---|---|
| Deteksi kantuk dan distraksi pengemudi (DMD, UTA-RLDD) | SLB sudah punya GJMC dan video telematics AI, dan AAR-nya stabil. Lisensi DMD CC BY-NC-ND; UTA-RLDD bukan mengemudi nyata. |
| Pelacakan sumber radioaktif | Tidak ada dataset, jadi gugur. |

Rekomendasi:
- **K1** paling didukung temuan riset ini: datanya nyata, berlabel, dan murah dikerjakan.
- **K3** paling dekat dengan kata kunci booklet.
- Abstrak bisa memakai K1 sebagai inti. K3 sebaiknya tidak dicampur ke K1 supaya scope tidak melebar.

---

## 5. Bukti yang melawan kesimpulan

1. **SLB lebih baik dari rata-rata pada sebagian besar metrik.** TRIR 14% di bawah IOGP 2024, FAR 2025 jauh di bawah IOGP, dan AAR stabil rendah. SLB menerima penghargaan Energy Workforce & Technology Council 2024 dan 2025 (klaim SLB) [dibaca].
2. **"FAR setara IOGP" bertumpu pada angka kecil.** Fatalitas SLB berkisar 0 sampai 5 per tahun. FAR 2022-2025 saja sebesar 0,48 [hitungan], lebih baik dari IOGP. Kesimpulan "kematian tidak ikut turun" bisa berubah tergantung jendela tahun yang dipilih.
3. **Jejak SIR SLB kecil.** 46 dari 2.579 laporan industri (sekitar 1,8%) dalam 11 tahun. Tidak ada satu pun berkategori kebakaran atau ledakan, padahal di industri 7,4%. Penalti OSHA sekitar US$152.800 dalam 10 rekaman (2015-2026, Violation Tracker, sekunder).
4. **Data SIR tidak mewakili operasi SLB global.** Cakupannya hanya negara bagian federal OSHA. Puncak 2018-2019 terkait bisnis frac darat AS yang sudah dijual. Sekitar 14 dari 46 laporan berasal dari bengkel atau pabrik, bukan wellsite.
5. **Pada insiden terbesar yang ditemukan (ST 220), SLB bukan penyebab utama.**
6. **AS bukan Indonesia.** Porsi transportasi 51-53% mencerminkan cekungan serpih AS. Di Indonesia, 50% fatalitas hulu 2025 terjadi saat inspeksi dan pemeliharaan (Ditjen Migas). Tidak ditemukan insiden HSE SLB di Indonesia (ini bukan bukti ketiadaan).
7. **Perbedaan definisi.** TRC BLS (per 100 FTE), TRIR IOGP (per juta jam), dan TRIR SLB (insiden vs injury) tidak setara penuh. Taksonomi OIICS, NIOSH FOG, dan IOGP juga berbeda.

---

## 6. Celah data yang belum tertutup

| Celah | Akibat | Cara menutup |
|---|---|---|
| Laporan IOGP 2024s/2025s, 2024m (kendaraan), dan 2024sf/2025sf (narasi fatal) terkunci formulir yang meminta data pribadi | Tidak ada pemisahan company vs contractor maupun distribusi per kategori dari sumber primer | User mengunduh sendiri lewat formulir IOGP. Narasi fatal IOGP juga bahan uji K1 terbaik untuk domain migas. |
| OSHA establishment search diblokir CAPTCHA | Jumlah inspeksi, standar dikutip, dan denda per tahun untuk Schlumberger Technology Corp tidak didapat | Dibuka manual di browser oleh user. |
| Penyebab 18 fatalitas SLB 2019-2025 | Porsi transportasi vs line of fire di SLB tidak diketahui | Tidak dipublikasikan SLB. Bisa ditanyakan ke pihak SLB saat technical meeting. |
| Indikator Tier 1/2, near miss, HiPo, Stop Work SLB | Kesimpulan FM2 bertumpu pada kasus, bukan tren | Tidak dipublikasikan. |
| Statistik kecelakaan Ditjen Migas/SKK Migas 2021-2024 per kategori, termasuk porsi kontraktor | Konteks Indonesia hanya 2019-2020 dan 2025 | Statistik Migas (PDF) dibuka manual. |
| BAPETEN (situs menolak fetch otomatis) | Kejadian sumber radioaktif well logging di Indonesia tidak diketahui | Dicek manual. |
| PDF penuh Havtil Gullfaks C; isi XLSX UK HSE HCR | Rincian FM2 dan skema data K3 belum pasti | Dibuka sebelum K3 dipilih. |
| Video wellsite berlabel line of fire; data tekanan treating line migas berlabel kejadian | K2 dan K3 bergantung pada data proksi | Tidak ditemukan dataset publik. |

## Reproduksi

- Hitungan SIR: `python -I _kerja_K3_SLB/skrip/sir_slb_owned.py _kerja_K3_SLB/data/sir_slb_rows.csv <January2015toDecember2025.csv>`. CSV penuh diunduh dari https://www.osha.gov/sites/default/files/January2015toDecember2025.zip.
- Angka yang dicek ulang orkestrator (9 Des 2026):
  - BLS CFOI Table A-1 2023 dan 2024;
  - persentase NIOSH FOG (MMWR SS 72(8));
  - MMWR 73(5) (2.101 laporan, contact 60,9%);
  - baris keselamatan SLB Performance Data 2025;
  - hasil skrip SIR;
  - angka IOGP 2024 lewat JPT.
- Hitungan dari Tabel 6 NIOSH (n per kategori) dan angka IOGP 2024 hanya terbaca lewat ringkasan alat baca, bukan teks verbatim.
