# K1: Uji Kelayakan Fusi Narasi Insiden OSHA dengan Data Lapangan (Chamber 2)

Disusun 9 Desember 2026. Eksperimen ini menguji ide menggabungkan narasi laporan cedera berat dengan data sensor atau pengamatan lapangan, untuk kandidat K1 di [03_K3_SLB_mekanisme_realisasi_masalah.md](03_K3_SLB_mekanisme_realisasi_masalah.md) bagian 4.

Data pelanggaran inspeksi OSHA **tidak** dipakai, karena akses API DOL gagal (login.gov, kode LG22). Skrip, data turunan, dan hasil mentah ada di [_kerja_K1/](_kerja_K1/).

## Ringkasan

1. **Sambungan per insiden ke sensor wellsite tidak ada di data publik.** Sambungan yang nyata hanya dua:
   - nomor inspeksi OSHA, ada di 593 dari 2.579 laporan (tidak dipakai di sini);
   - tanggal + koordinat ke data cuaca, ada di 2.563 laporan (dipakai).
2. **Join cuaca valid.** Kasus heat stress jatuh pada hari yang +1,06 °C lebih panas dari hari-hari sekitarnya di lokasi yang sama (p = 2,3e-5). Pada placebo (hari −6), sinyal itu hilang (p = 0,98).
3. **Cuaca tidak menambah kinerja pengklasifikasi laporan.** Kriteria gagal fusi per laporan terpenuhi.
   - Menambah bulan + cuaca ke narasi tidak menaikkan PR-AUC amputasi. Pada uji paling ketat selisihnya −0,013, IK 95% [−0,028; −0,000].
   - Macro-F1 kategori malah turun.
   - Narasi sudah memuat informasi yang dibawa cuaca, misalnya "bekerja di bawah panas".
4. **Inti K1 lolos kedua kriteria gagal.** Pada uji paling ketat (klausa akibat dibuang lalu kata hasil dimasking), TF-IDF + regresi logistik mencapai PR-AUC amputasi 0,835. Base rate 0,313, baseline kata kunci 0,636. Kinerja turun dari 0,977, tetapi tidak runtuh.
5. **Konsekuensi untuk produk.** Data cuaca lebih berguna sebagai **peringatan pra-kerja** (sebelum ada laporan) daripada sebagai fitur pengklasifikasi laporan. Untuk itu desain yang tepat adalah case-crossover, bukan pengklasifikasi. Ini belum dikerjakan (bagian 6).

---

## 1. Cakupan join per sumber

Data: OSHA Severe Injury Reports Jan 2015 sampai Des 2025, subset Primary NAICS 213111 dan 213112, n = 2.579 ([skrip k1_01](_kerja_K1/skrip/k1_01_subset_audit.py)).

| Sumber | Kunci | Tersambung | Status |
|---|---|---|---|
| Cuaca harian ERA5 (Open-Meteo archive) | `Latitude`, `Longitude`, `EventDate` | 2.563 (99,4%) | Dipakai |
| Data inspeksi dan pelanggaran OSHA | `Inspection` | 593 (23,0%) | Tidak dipakai: akses API DOL gagal; tautan bulk lama mati |
| Rig count per county (konteks aktivitas) | county + minggu | belum dicoba | Celah |
| Sensor sumur (mis. Petrobras 3W) | tidak ada kunci | 0 | Tidak bisa digabung per insiden |

Kualitas kunci lokasi:
- Koordinat hanya 2 desimal. Ada 1.735 titik unik; 55 titik dipakai oleh 5 laporan atau lebih. Titik terbanyak (31,99, −102,08) dipakai 33 laporan dan tampaknya pusat kota Midland TX. Artinya sebagian koordinat adalah titik pusat kota, bukan titik wellsite.
- Heuristik alamat: 31,0% alamat berpola lokasi lapangan (CR, FM, HWY, lease, pad); 1,7% berpola kantor atau kawasan industri.
- Untuk suhu harian, galat beberapa puluh km masih bisa diterima. Untuk variabel yang sangat lokal (angin, hujan lokal), tidak.

## 2. Uji kewajaran join cuaca

Logikanya: kalau tanggal dan lokasi benar, kasus heat stress (OIICS 53) seharusnya jatuh pada hari yang lebih panas dari hari-hari di sekitarnya di lokasi yang sama. Kalau "hari kejadian" diganti hari lain (placebo), sinyalnya harus hilang ([skrip k1_03](_kerja_K1/skrip/k1_03_fitur_uji_cuaca.py)).

Anomali Tmax dihitung sebagai Tmax hari kejadian dikurangi rata-rata Tmax ±6 hari di lokasi yang sama.

| Uji | Heat stress (n = 105) | Non-heat (n = 2.458) | p |
|---|---|---|---|
| Anomali Tmax, hari kejadian | median +1,06 °C | median +0,33 °C | Mann-Whitney 0,0073; Wilcoxon heat > 0: 2,3e-5 |
| Anomali Tmax, placebo hari −6 | median −0,38 °C | median −0,09 °C | Mann-Whitney 0,93; Wilcoxon 0,98 |
| Tmax absolut, Jun-Sep, negara bagian yang sama | median 34,6 °C (n = 80) | 32,5 °C (n = 771) | Mann-Whitney 0,00022 |

Putusan: join cuaca **lolos**. Catatan sampingan: insiden non-heat juga sedikit lebih sering terjadi pada hari yang lebih panas dari sekitarnya (+0,33 °C). Ini belum diuji lebih lanjut.

## 3. Ketersediaan fitur menurut waktu

| Fitur | Tersedia kapan | Boleh jadi input peringatan dini? |
|---|---|---|
| Prakiraan cuaca, bulan, lokasi kerja | Sebelum pekerjaan dimulai | Ya |
| Cuaca terukur hari itu | Hari kejadian | Ya, untuk peringatan pada hari yang sama |
| Narasi uraian situasi (sebelum klausa akibat) | Saat atau segera setelah kejadian, atau di laporan near miss | Ya |
| Narasi klausa akibat (amputasi, fraktur, rawat inap) | Setelah kejadian | Tidak: ini label |
| Pelanggaran yang dikutip inspektur | Setelah investigasi, berminggu-minggu kemudian | Tidak: hanya untuk label atau analisis barrier |

## 4. Eksperimen ablasi

Desain ([skrip k1_04](_kerja_K1/skrip/k1_04_ablasi.py), hasil mentah [hasil_ablasi.json](_kerja_K1/data/hasil_ablasi.json)):
- **Split waktu:** latih 2015-2022 (n = 2.027), uji 2023-2025 (n = 536). Porsi amputasi: latih 29,7%, uji 31,3%.
- **Model:** TF-IDF kata 1-2 gram + regresi logistik (`class_weight="balanced"`, C = 1). Hiperparameter tetap, tidak di-tuning.
- **Baseline kata kunci:** daftar ditetapkan sebelum melihat data uji.
- **Tiga perlakuan narasi:**
  - asli;
  - masking kata hasil;
  - potong klausa akibat lalu masking (paling ketat; median 80% kata tersisa, 379 narasi tanpa isyarat akibat dibiarkan utuh).
- **Interval kepercayaan:** bootstrap berpasangan 1.000 kali, IK 95%.
- **Tugas kategori:** kategori diambil dari digit pertama kode OIICS. Data uji didominasi contact (347 laporan); overexertion hanya 2 dan other 4, sehingga macro-F1 sangat dipengaruhi kelas kecil.

### 4.1 Hasil pada uji paling ketat (potong klausa akibat + masking)

| Model | PR-AUC amputasi | ROC-AUC | Presisi @10% teratas [hitungan] | Macro-F1 kategori | F1 exposure |
|---|---|---|---|---|---|
| Kata kunci | 0,636 | 0,791 | ~0,85 | 0,400 | 0,500 |
| Teks | **0,835** | 0,918 | ~0,94 | **0,573** | **0,800** |
| Teks + bulan | 0,820 | 0,905 | ~0,93 | 0,534 | 0,609 |
| Teks + bulan + cuaca | 0,822 | 0,906 | ~0,93 | 0,537 | 0,630 |
| Bulan + cuaca saja | 0,319 | 0,474 | ~0,31 | 0,093 | 0,161 |

Presisi @10% dihitung dari recall@10% × jumlah positif uji (~168) / 54 laporan teratas. Recall@10% sendiri tidak informatif karena dibatasi base rate: maksimumnya sekitar 0,32.

| Perbandingan (b − a) | Δ PR-AUC amputasi [IK 95%] | Δ macro-F1 [IK 95%] | Δ F1 exposure [IK 95%] |
|---|---|---|---|
| Teks − kata kunci | +0,197 [+0,142; +0,254] | +0,170 [+0,098; +0,247] | +0,303 [+0,120; +0,491] |
| Teks + bulan + cuaca − teks | −0,013 [−0,028; −0,000] | −0,036 [−0,066; −0,010] | −0,168 [−0,283; −0,065] |
| Teks + bulan + cuaca − teks + bulan | +0,002 [−0,005; +0,008] | +0,004 [−0,019; +0,026] | +0,023 [−0,068; +0,130] |

### 4.2 Efek perlakuan narasi pada model teks

| Perlakuan | PR-AUC amputasi | Macro-F1 kategori |
|---|---|---|
| Asli | 0,977 | 0,606 |
| Masking kata hasil | 0,935 | 0,603 |
| Potong klausa akibat + masking | 0,835 | 0,573 |

Masking saja hanya menurunkan PR-AUC sedikit (0,977 ke 0,935), karena posisi masking ditambah bagian tubuh ("resulting in [MASK] of his left index finger") masih membocorkan label. Uji yang jujur adalah baris ketiga.

### 4.3 Apa yang dipakai model

N-gram dengan bobot positif terbesar untuk amputasi pada narasi yang sudah dipotong ([skrip k1_05](_kerja_K1/skrip/k1_05_fitur_teratas.py)):
- Situasional: finger, caught, hand, pinched, between, ring, thumb, tool, pin, index, belt, setting.
- Sisa bocoran yang perlu ditutup: "partially" dan "mask was". Keduanya kemungkinan potongan uraian akibat yang lolos dari pemotongan.

N-gram negatif: fell, struck, pressure, fire, leg, ground. Ini masuk akal, karena kejadian jatuh dan tertimpa jarang berujung amputasi.

## 5. Putusan per jenis fusi

| Jenis fusi | Putusan | Alasan |
|---|---|---|
| Per laporan, cuaca sebagai fitur pengklasifikasi | **Tidak layak** | Join valid, tetapi Δ PR-AUC dan Δ macro-F1 tidak positif (IK menyentuh atau di bawah 0). Kriteria gagal terpenuhi. |
| Per laporan, cuaca sebagai peringatan pra-kerja | **Layak diuji, belum dibuktikan** | Sinyal heat stress nyata (bagian 2), tetapi model "bulan + cuaca saja" lemah (F1 exposure 0,161; base rate exposure 6,7%). Data yang hanya berisi insiden tidak bisa memberi risiko per hari tanpa penyebut; perlu desain case-crossover. |
| Per laporan, pelanggaran inspeksi | Belum diuji | Akses data gagal. Kalaupun ada, hanya sah sebagai label atau analisis barrier (bagian 3). |
| Agregat, aktivitas pengeboran per county | Belum diuji | Berguna sebagai penyebut paparan untuk tingkat kejadian, bukan untuk mengklasifikasi laporan. |
| Konsep, narasi dan sensor 3W dalam satu taksonomi bowtie | Tidak diuji sebagai model | Tidak ada kunci penghubung; hanya bisa menjadi arsitektur sistem dengan evaluasi terpisah per modul. |
| **Inti K1: narasi saja** | **Layak** | Lolos kriteria gagal: mengalahkan baseline kata kunci dengan IK yang tidak menyentuh 0, dan tidak runtuh setelah klausa akibat dibuang. |

## 6. Bukti yang melawan dan celah

Bukti yang melawan:
1. **Masih ada sisa bocoran label.** "partially" dan "mask was" ada di fitur teratas, dan 379 narasi tidak terpotong karena tidak punya isyarat akibat. Angka 0,835 kemungkinan masih sedikit terlalu tinggi.
2. **"Finger" bersifat ganda.** Kata ini menggambarkan situasi ("tangan di titik jepit"), tetapi juga lokasi cedera. Pada laporan near miss, yang tidak punya cedera, kata ini tetap ada, tetapi distribusinya bisa berbeda.
3. **Amputasi hanya proksi SIF.** Fatalitas tidak ada di SIR. Kejadian fatal terbesar di sektor ini (kendaraan, ledakan) justru jarang berujung amputasi, jadi model bisa meremehkan potensi SIF dari kategori itu.
4. **Data AS, bahasa Inggris, cedera berat saja.** Belum diuji pada laporan near miss atau laporan Indonesia.
5. **Kategori kecil.** Overexertion (2) dan other (4) di data uji membuat macro-F1 tidak stabil.

Celah:
- Data pelanggaran inspeksi: perlu akses DOL (login.gov) atau arsip DataLumos yang diunduh manual.
- Desain case-crossover untuk risiko heat per °C (odds ratio per kenaikan suhu): belum dikerjakan. Ini langkah berikutnya kalau modul peringatan pra-kerja mau diangkat.
- Model transformer belum dicoba. Angka TF-IDF di bagian 4.1 menjadi baseline yang harus dikalahkan.
- Uji transfer ke domain lain (ConstructCIE, 530 narasi) belum dikerjakan.
- Hasil skor untuk 46 laporan SLB belum dihitung terpisah.

## Reproduksi

Unduhan mentah disimpan di scratchpad sesi (bisa terhapus). Data turunan dan skrip ada di `_kerja_K1/`. Lingkungan: Python 3.13, scikit-learn 1.9.1, scipy 1.18.1.

```
python -I _kerja_K1/skrip/k1_01_subset_audit.py <January2015toDecember2025.csv> _kerja_K1/data/sir_213111_213112.csv
python -I _kerja_K1/skrip/k1_02_ambil_cuaca.py _kerja_K1/data/sir_213111_213112.csv <cuaca.jsonl>
python -I _kerja_K1/skrip/k1_03_fitur_uji_cuaca.py _kerja_K1/data/sir_213111_213112.csv <cuaca.jsonl> _kerja_K1/data/fitur_cuaca.csv
python -I _kerja_K1/skrip/k1_04_ablasi.py _kerja_K1/data/sir_213111_213112.csv _kerja_K1/data/fitur_cuaca.csv _kerja_K1/data/hasil_ablasi.json
python -I _kerja_K1/skrip/k1_05_fitur_teratas.py _kerja_K1/data/sir_213111_213112.csv
```

Sumber data:
- CSV SIR: https://www.osha.gov/sites/default/files/January2015toDecember2025.zip
- Cuaca: Open-Meteo Historical Weather API (data ERA5, CC BY 4.0), https://open-meteo.com/en/docs/historical-weather-api. Jendela ±6 hari dipilih supaya tiap permintaan dihitung satu panggilan.
