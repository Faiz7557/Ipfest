# K1: Modul Rekomendasi Barrier dari Data Penegakan OSHA (Chamber 2)

Disusun 10 Desember 2026. Lanjutan dari:
- [03_K3_SLB_mekanisme_realisasi_masalah.md](03_K3_SLB_mekanisme_realisasi_masalah.md), bagian 4 (K1);
- [04_K1_fusi_narasi_konteks.md](04_K1_fusi_narasi_konteks.md).

Pertanyaannya: bisakah narasi laporan insiden atau near miss dipakai untuk merekomendasikan barrier yang gagal beserta cara pengendaliannya, memakai data penegakan OSHA? Skrip dan data turunan ada di [_kerja_K1/](_kerja_K1/).

## Ringkasan

1. **Data yang dipakai:** arsip DataLumos proyek 100441, "OSHA Enforcement Data". Arsip ini **snapshot 29 Januari 2017**, jadi pelanggaran yang ada hanya sampai awal 2017; SIR 2017-2025 tidak bisa disambungkan.
2. **Join langsung lewat nomor inspeksi tidak bisa.**
   - Nomor `Inspection` di SIR (7 digit) tidak sama dengan `activity_nr` di arsip (9 digit).
   - Semua 24 kecocokan angka yang muncul ternyata palsu: sitasinya bertanggal 1984-1985.
   - **Join fuzzy** (ZIP sama + inspeksi dibuka 0-120 hari setelah kejadian + kemiripan nama perusahaan ≥ 0,6) menyambungkan 94 dari 461 laporan SIR sebelum Oktober 2016. 85 di antaranya inspeksi jenis referral, sesuai alur laporan SIR.
3. **Rekomendasi keluarga barrier dari narasi: gagal.** Tidak ada metode yang mengalahkan baseline "prior sektor". Prior sektor saja sudah tepat pada 60% kasus, dan semua selisih punya IK 95% yang menyentuh 0. Penyebab utamanya: pelanggaran yang dikutip inspektur adalah semua temuan di tempat kerja, bukan hanya penyebab kejadian.
4. **Retrieval sitasi General Duty Clause (GDC): lolos verifier objektif.**
   - Dari 1.171 sitasi GDC sektor migas, narasi SIR menempatkan sitasi kejadiannya sendiri di 10 besar pada 7 dari 14 kasus (hit@10 0,50). Tebakan acak hanya 0,009.
   - Setelah lokasi dan angka dibuang, hit@10 masih 0,36. Sebagian kecocokan berasal dari isi bahaya, tetapi sebagian lagi dari identitas tempat.
5. **Produk yang layak:**
   - Rekomendasi kontrol dibuat dengan **mencari kasus serupa** di pustaka 854 sitasi GDC yang memuat catatan abatement (214 merujuk API RP 54), lalu ditinjau manusia.
   - Bukan lewat pengklasifikasi keluarga barrier.
   - Skor kemiripan rendah (0,08-0,18 pada contoh), jadi produk perlu ambang abstain.

---

## 0. Bedah dig-deeper (ringkas)

**Profesional:** insinyur keselamatan proses yang menyusun pustaka barrier dan analisis bowtie untuk kontraktor jasa sumur. Bidang kedua: information retrieval.

| Bagian | Isi |
|---|---|
| Yang dilakukan pro | Membedakan pelanggaran *penyebab* kejadian dari temuan inspeksi lain (pencatatan, sanitasi, state-plan). Menilai rekomendasi dengan verifier dari kejadian yang sama, bukan dengan penilaian sendiri. |
| Bahan mentah | Tabel `osha_inspection`, `osha_violation`, dan `osha_violation_gen_duty_std` di arsip, bukan ringkasan penalti seperti Violation Tracker. |
| Metode | Join fuzzy entitas (ZIP + jendela tanggal + kemiripan nama); retrieval TF-IDF + kosinus; evaluasi leave-one-out; bootstrap terhadap baseline prior. |
| Verifier | Sitasi GDC dari inspeksi kejadian yang sama harus ditemukan oleh narasinya. Keluarga barrier yang benar-benar dikutip inspektur. |
| Kriteria gagal | Rekomendasi tidak mengalahkan prior sektor; kecocokan retrieval hilang setelah lokasi dan angka dibuang. |
| Kesalahan amatir | Menganggap semua pelanggaran sebagai penyebab; melatih pengklasifikasi dengan 53 label; menyambung lewat nomor yang kebetulan sama. |
| Asumsi tersembunyi | Bahwa kutipan inspektur 2007-2016 di AS mewakili barrier yang relevan sekarang. Bahwa catatan abatement adalah kontrol yang terbukti: sebenarnya hanya usulan "feasible" dari inspektur. |
| Yang dibuang | Knowledge graph penuh, generator LLM, dan pemetaan standar state-plan. |

Prompt hasil bedah: *"Dari arsip penegakan OSHA, ambil inspeksi dan pelanggaran sektor NAICS 213111/213112 dan teks GDC-nya. Sambungkan laporan SIR lewat join fuzzy dan periksa kecocokan palsu. Uji (A) apakah narasi menemukan sitasi GDC kejadiannya sendiri di antara semua sitasi sektor, dengan dan tanpa lokasi/angka; (B) apakah rekomendasi keluarga barrier dari narasi mengalahkan prior sektor (hit@3, bootstrap). Bangun pustaka abatement dan contoh keluaran. Laporkan juga hasil yang gagal."*

---

## 1. Isi arsip dan kualitas sambungan

Arsip asli 1,28 GB (24,4 GB setelah diekstrak, 24 berkas). Data dibaca secara streaming ([k1_07](_kerja_K1/skrip/k1_07_inspeksi_migas.py)).

| Item | Angka |
|---|---|
| Inspeksi di arsip | 4.506.061 (data dimuat terakhir 2017-01-29) |
| Inspeksi sektor jasa migas (NAICS 213111/213112, atau SIC 1381/1389 tanpa NAICS) | 7.162 (2000-an 3.096; 2010-an 4.061) |
| Inspeksi sektor dengan ≥1 pelanggaran aktif | 3.827 |
| Pelanggaran aktif sektor | 13.749 |
| Sitasi GDC sektor | 1.171 dari 898 inspeksi; 854 memuat bagian abatement, 214 merujuk API RP 54 |
| Tabel accident di arsip | Hanya 774 baris (2011-2016), sebatas sampel |

Join SIR ke inspeksi ([k1_08](_kerja_K1/skrip/k1_08_barrier.py), hasil [sir_x_pelanggaran.csv](_kerja_K1/data/sir_x_pelanggaran.csv)):

| Langkah | Hasil |
|---|---|
| Join langsung `Inspection` = `activity_nr` ([k1_06](_kerja_K1/skrip/k1_06_join_pelanggaran.py)) | 24 kecocokan, **semuanya palsu**: sitasi 1984-1985, 30-40 tahun sebelum kejadian |
| SIR yang bisa disambung (kejadian sebelum Okt 2016) | 461 |
| Tersambung lewat join fuzzy | 94; jarak median 6 hari dari kejadian ke inspeksi; 85 berjenis referral (C) |
| Tersambung dan punya pelanggaran aktif | 56 |
| Punya keluarga barrier relevan (tanpa pencatatan/sanitasi/state-plan/lainnya) | 53 |
| Punya sitasi GDC | 14 |

## 2. Profil barrier sektor 2007-2016

Standar dikelompokkan ke keluarga barrier, dan dipetakan ke IOGP Life-Saving Rules bila ada padanannya ([profil_barrier_sektor.csv](_kerja_K1/data/profil_barrier_sektor.csv)).

Pelanggaran Serious/Willful/Repeat dari inspeksi akibat kecelakaan (jenis A/M), n = 955:

| Keluarga barrier | n | % |
|---|---|---|
| General Duty Clause 5(a)(1) | 197 | 20,6% |
| Bahan kimia, H2S, pernapasan, PSM | 114 | 11,9% |
| Kelistrikan | 112 | 11,7% |
| Standar state-plan (tak dipetakan) | 106 | 11,1% |
| Bekerja di ketinggian / permukaan kerja | 79 | 8,3% |
| APD | 77 | 8,1% |
| Pengangkatan & alat angkut | 61 | 6,4% |
| Ruang terbatas | 39 | 4,1% |
| Pekerjaan panas / las | 34 | 3,6% |
| Pelindung mesin / titik jepit | 30 | 3,1% |
| Isolasi energi (LOTO) | 27 | 2,8% |

Dua implikasi:
- **GDC paling sering dikutip pada inspeksi kecelakaan.** Bahaya khas wellsite (tubular, guy wire, winch, tekanan) tidak punya standar OSHA spesifik, sehingga inspektur menulis uraian bahaya bebas. Teks inilah bahan utama pustaka abatement.
- **Pelindung mesin dan LOTO kecil di data penegakan (≤ 3%),** padahal caught in/struck by mendominasi cedera berat (lihat dokumen 03). Mekanisme ini sering dikutip lewat GDC, tidak lewat standar mesin.

## 3. Uji A: retrieval sitasi GDC kejadian yang sama

Narasi SIR dipakai sebagai query terhadap semua 1.171 sitasi GDC (TF-IDF 1-2 gram + kosinus). Peringkat sitasi milik inspeksi kejadian yang sama dicatat ([k1_10](_kerja_K1/skrip/k1_10_rekomendasi.py)).

| Varian | Peringkat 14 kasus | Median | MRR | hit@10 | hit@50 |
|---|---|---|---|---|---|
| Teks penuh | 1, 1, 1, 1, 2, 2, 5, 28, 82, 93, 185, 232, 746, 1148 | 16 | 0,376 | 0,50 | 0,57 |
| Bahaya + abatement saja (lokasi dan angka dibuang) | 1, 1, 1, 1, 2, 27, 126, 217, 248, 400, 665, 1135, 1143, 1147 | 171 | 0,326 | 0,36 | 0,43 |
| Tebakan acak | | ~585 | | ~0,009 | ~0,046 |

Putusan: **lolos**. Lima kasus tetap berperingkat 1-2 tanpa lokasi dan angka, artinya isi bahaya saja sudah cukup mencocokkan. Tetapi median memburuk dari 16 ke 171, jadi separuh keberhasilan versi teks penuh datang dari kecocokan nama tempat atau angka. n = 14 sangat kecil.

## 4. Uji B: rekomendasi keluarga barrier (top-3)

Label: keluarga barrier yang dikutip pada inspeksi tersambung (n = 53). Akurasi kategori prediksi K1 pada 53 laporan ini 0,64.

| Metode | hit@3 | recall@3 | Selisih hit@3 vs prior [IK 95%] |
|---|---|---|---|
| Prior sektor: GDC, kimia/H2S/PSM, kelistrikan | 0,60 | 0,51 | |
| Aturan × kategori benar (batas atas) | 0,64 | 0,55 | +0,04 [−0,15; +0,25] |
| Aturan × kategori prediksi K1 | 0,58 | 0,49 | −0,02 [−0,21; +0,19] |
| kNN narasi (leave-one-out, k = 5) | 0,57 | 0,45 | −0,04 [−0,21; +0,13] |

Putusan: **gagal**. Bahkan aturan dengan kategori yang benar tidak terbukti lebih baik dari prior. Labelnya bising: inspektur mengutip APD, kimia, dan kelistrikan di hampir semua inspeksi, terlepas dari jenis kejadiannya. Jangan klaim "model merekomendasikan barrier yang gagal" di abstrak.

## 5. Pustaka abatement dan contoh keluaran

[pustaka_abatement.csv](_kerja_K1/data/pustaka_abatement.csv) berisi 1.171 sitasi yang sudah dipecah menjadi tiga bagian: bahaya, kejadian, dan abatement. Tiap sitasi diberi tag kelas bahaya berbasis kata kunci:

| Kelas bahaya | n |
|---|---|
| Kendaraan / alat angkut | 562 (terlalu besar karena kata "load" juga terhitung) |
| Struck-by / tertimpa | 469 |
| Jatuh | 464 |
| Tekanan / pelepasan energi | 287 |
| Kebakaran / ledakan | 272 |
| Terjepit / caught | 214 |
| H2S / gas beracun | 37 |

Contoh keluaran untuk laporan 2024, di luar evaluasi ([contoh_rekomendasi.txt](_kerja_K1/data/contoh_rekomendasi.txt)):
- **Tepat sasaran:** "CRT tube tergelincir saat rig-down di catwalk" menemukan sitasi 2011 "struck by tubulars rolling off of the catwalk without pipe stop pins".
- **Meleset:** "memperbaiki artificial lift, membuka katup" menemukan sitasi tentang lift hidrolik bengkel. Kata "lift" ambigu.
- **Sebagian:** "torque wrench hidrolik melepas tekanan" menemukan sitasi soal torque clamp dan perkakas pemutar.

## 6. Rancangan implementasi yang didukung bukti

1. **Klasifikasi K1:** kategori kejadian dan skor potensi SIF dari narasi (dokumen 04; PR-AUC amputasi 0,835 pada uji ketat).
2. **Pencarian kasus serupa:** 3 sitasi GDC teratas beserta catatan abatement-nya. Rekomendasi ditahan bila skor kemiripan di bawah ambang. Ambang belum dikalibrasi; perlu set validasi.
3. **Daftar periksa barrier per kategori** (tabel RULE di k1_10). Ini disajikan sebagai daftar periksa untuk pakar HSE, bukan prediksi model, karena uji B gagal.
4. **Tinjauan manusia wajib.** Abatement adalah usulan inspektur yang "feasible", bukan kontrol yang sudah divalidasi. Rujukan API RP 54 perlu dicek ke versi standar yang berlaku.

## 7. Bukti yang melawan dan celah

- **n kecil:** 14 kasus untuk uji A, 53 untuk uji B. IK lebar.
- **Data lama:** snapshot berhenti Januari 2017; pustaka GDC mencerminkan praktik 2000-2016. Tidak ada data pelanggaran SIR 2017-2025.
- **Parsing belum sempurna:** boilerplate GDC berformat "OSH ACT ... Section (5)(a)(1)" belum terkupas, sehingga sebagian bagian "bahaya" masih berisi kalimat baku. Tagger kelas bahaya berbasis kata kunci, kasar.
- **Join fuzzy bisa salah sambung:** 9 dari 94 kecocokan punya kemiripan nama < 1; 4 berjenis inspeksi terencana (H), yang mungkin tidak terkait kejadian.
- **Belum dicoba:** embedding semantik (mis. sentence embedding) untuk mengatasi ambiguitas kata seperti "lift"; kalibrasi ambang abstain.
- **Arsip DataLumos:** lisensi dan syarat pakai belum dibaca (halamannya menolak akses otomatis). Cek sebelum dikutip di abstrak.

## Reproduksi

Arsip diekstrak ke folder `100441-V2/` di root repo (tidak di-commit, 23 GB). Lingkungan: Python 3.13, scikit-learn 1.9.1.

```
python -I _kerja_K1/skrip/k1_07_inspeksi_migas.py <folder 100441-V2> _kerja_K1/data
python -I _kerja_K1/skrip/k1_08_barrier.py _kerja_K1/data/inspeksi_migas.csv _kerja_K1/data/pelanggaran_migas.csv _kerja_K1/data/sir_213111_213112.csv _kerja_K1/data
python -I _kerja_K1/skrip/k1_09_teks_gdc.py <folder 100441-V2> _kerja_K1/data/inspeksi_migas.csv _kerja_K1/data/gdc_migas.csv
python -I _kerja_K1/skrip/k1_10_rekomendasi.py _kerja_K1/data _kerja_K1/data
```

`k1_06` (join langsung per nomor) disimpan untuk mendokumentasikan kegagalan join langsung; skrip itu membaca zip asli.
