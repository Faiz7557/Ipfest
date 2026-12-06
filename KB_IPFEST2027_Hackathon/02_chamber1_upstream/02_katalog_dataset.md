# Katalog Dataset Terbuka untuk ML Upstream Migas (Chamber 1, IPFEST 2027 Hackathon)

Tanggal verifikasi: 2026-12-06. Semua status akses di bawah adalah hasil kunjungan langsung ke landing page pada tanggal tersebut, kecuali yang ditandai **[BELUM TERVERIFIKASI]**.

Catatan metode (penting untuk pembaca):
- Tidak ada file dataset yang diunduh. Ukuran file diambil dari dokumentasi/landing page.
- Kuota WebSearch sempat habis di tengah pekerjaan, sehingga sebagian besar penemuan dataset memakai URL yang sudah dikenal ditambah katalog bawaan repositori (Zenodo API, Hugging Face API, GDR search). Ini membatasi kelengkapan untuk kategori "stuck pipe / kick / ESP / gas lift".
- Halaman Kaggle hanya mengembalikan judul (konten dirender JavaScript), jadi metadata Kaggle (lisensi, ukuran) umumnya **tidak bisa diverifikasi** dari sesi ini.
- Skala kesiapan: **A = ready to use today** (unduh langsung, tabular/LAS bersih), **B = needs registration**, **C = needs heavy preprocessing**, **D = restricted / tidak terjangkau**.

Konteks case: Chamber 1 meminta model ML untuk well log interpretation dan reservoir characterization, drilling optimizer (ROP, NPT), atau production forecasting and optimization — [booklet preliminary case, file lokal](../00_lomba_dan_case/sumber_asli/booklet_preliminary_case.txt). Abstrak dikumpulkan sebelum 5 Januari 2027 23:59 WIB (sumber sama).

---

## 1. Dataset apa yang tersedia untuk well log interpretation dan reservoir characterization?

### Takeaway
Tiga sumber paling siap pakai adalah FORCE 2020 (118 sumur, CC BY 4.0, 170 MB di Zenodo), SPWLA PDDA 2020/2021/2023 (subset Volve yang sudah dibersihkan di GitHub), dan arsip LAS Kansas Geological Survey (~28.900 file LAS, unduh langsung). Volve sendiri per Desember 2026 hanya bisa diambil lewat Databricks Marketplace (perlu akun), tetapi ada mirror log 16,3 GB di Hugging Face.

### Cited Findings

#### 1.1 Equinor Volve Data Village (induk semua subset Volve)
- **Pemilik/penerbit:** Equinor ASA (dan mitra lisensi Volve). — [Equinor Volve data sharing](https://www.equinor.com/energy/volve-data-sharing)
- **Landing page:** https://www.equinor.com/energy/volve-data-sharing (resolve, 2026-12-06).
- **Perubahan akses (PENTING):** portal lama `https://data.equinor.com/dataset/Volve` sekarang **301 Moved Permanently** ke `https://www.equinor.com/energy/data-sharing`. — [data.equinor.com redirect](https://data.equinor.com/dataset/Volve)
- **Cara akses per Des 2026:** lewat **Databricks Marketplace**, provider "Equinor ASA": `https://marketplace.databricks.com/provider/006d1a44-e5d8-4d20-8bd7-e9a311106007/Equinor-ASA`. — [Equinor Volve data sharing](https://www.equinor.com/energy/volve-data-sharing). Halaman Marketplace itu sendiri dirender JavaScript sehingga isinya tidak terbaca oleh alat saya (hanya judul "Databricks Marketplace"). — [Databricks Marketplace](https://marketplace.databricks.com/provider/006d1a44-e5d8-4d20-8bd7-e9a311106007/Equinor-ASA)
- **Langkah akses menurut User Guide (PDF 6 halaman, metadata dibuat 12 Januari 2026):** klik "Get Access"/"Get Instant Access" di halaman dataset, pilih usage options, "Wait for the data to appear in your Catalog (may take up to one hour)"; jika belum login sistem meminta "Log in / Sign-up ... you can sign-up using your university or company account". — [Equinor open data – User Guide (PDF)](https://equinoropendata.blob.core.windows.net/userguides/Equinor%20open%20data%20-%20User%20Guide.pdf)
- **DOI:** tidak ada di landing page. — [Equinor Volve data sharing](https://www.equinor.com/energy/volve-data-sharing)
- **Lisensi:** "Equinor Open Data Licence"; akademisi, mahasiswa dan peneliti boleh memakai "without any need for further written permission from us". Teks lisensi lengkap tidak termuat di halaman yang terbaca. — [Equinor Volve data sharing](https://www.equinor.com/energy/volve-data-sharing). Ringkasan pihak ketiga: lisensi mengizinkan sharing dan adaptasi dengan atribusi tetapi melarang penjualan. — [HF oskrgab/petrodb-raw-volve](https://huggingface.co/datasets/oskrgab/petrodb-raw-volve)
- **Ukuran/format:** "about 40,000 files"; halaman tidak memberi total GB maupun rincian per kategori. — [Equinor Volve data sharing](https://www.equinor.com/energy/volve-data-sharing)
- **Isi:** "all subsurface and production data" lapangan Volve; produksi 2008–2016; rilis diumumkan 14 Juni 2018. — [Equinor Volve data sharing](https://www.equinor.com/energy/volve-data-sharing); [press release 14 Jun 2018](https://www.equinor.com/news/archive/14jun2018-disclosing-volve-data)
- **Geografi/geologi:** Norwegian continental shelf, North Sea. — [Equinor Volve data sharing](https://www.equinor.com/energy/volve-data-sharing)
- **Tugas ML:** sonic log synthesis, estimasi VSH/PHIF/SW, ROP modelling, production forecasting (lihat subset di bawah).
- **Dataset Equinor lain di halaman yang sama:** Northern Lights (CCS) log data, Huldra Plant 3D models, dll. — [Equinor data sharing](https://www.equinor.com/energy/data-sharing)
- **Versi siap pakai:** lihat 1.2, 1.5, 2.1, 3.1.
- **Sitasi APA (usulan):** Equinor. (2018). *Volve field data set* [Data set]. Equinor ASA. https://www.equinor.com/energy/volve-data-sharing
- **Kesiapan:** **B + C** untuk data mentah (akun Databricks, lalu parsing LAS/DLIS/WITSML); **A** untuk subset turunan.

#### 1.2 Mirror Volve well log di Hugging Face — `oskrgab/petrodb-raw-volve`
- **URL:** https://huggingface.co/datasets/oskrgab/petrodb-raw-volve — [HF dataset card](https://huggingface.co/datasets/oskrgab/petrodb-raw-volve)
- **Isi:** repositori file mentah (bukan tabel) berisi source file well log Volve per wellbore (mis. `15_9-F-1`), subfolder mud log, LWD/EWL, composite, petrophysical interpretation; format LAS dan DLIS, plus TIF/PDF biostratigrafi, inventory Excel, CSV wellbore register; total ~16,3 GB. — [HF dataset card](https://huggingface.co/datasets/oskrgab/petrodb-raw-volve)
- **Versi tabel:** pipeline PetroDB membuat tabel Parquet dan menerbitkannya di dataset `oskrgab/petrodb` di bawah `volve/`. — [HF dataset card](https://huggingface.co/datasets/oskrgab/petrodb-raw-volve)
- **Lisensi:** Equinor Open Data Licence; snapshot wellbore register di bawah NLOD. — [HF dataset card](https://huggingface.co/datasets/oskrgab/petrodb-raw-volve)
- **Statistik:** 3.984 downloads, last modified 2026-11-15. — [HF API search "volve"](https://huggingface.co/api/datasets?search=volve&limit=50)
- **Isu:** nama folder/file mengandung spasi dan ampersand; dataset viewer dimatikan. — [HF dataset card](https://huggingface.co/datasets/oskrgab/petrodb-raw-volve)
- **Kesiapan:** **A/C** (unduh langsung tanpa Databricks, tetapi masih LAS/DLIS mentah).

#### 1.3 FORCE 2020 Well Log Lithology Competition
- **Pemilik/penerbit:** FORCE (forum industri Norwegia) / Bormann, Aursand, Dilib, Manral, Dischington. — [Zenodo 4351156](https://zenodo.org/records/4351156)
- **Landing & unduhan:** Zenodo https://zenodo.org/records/4351156; GitHub https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition (data di `lithology_competition/data` plus Google Drive berisi LAS, CSV, file Petrel-ready, prediksi dan model peserta). — [Zenodo 4351156](https://zenodo.org/records/4351156); [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- **DOI:** 10.5281/zenodo.4351156. — [Zenodo 4351156](https://zenodo.org/records/4351156)
- **Lisensi:** Creative Commons Attribution 4.0 International (CC BY 4.0) di Zenodo. Halaman README GitHub sendiri tidak memuat teks lisensi. — [Zenodo 4351156](https://zenodo.org/records/4351156); [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- **Akses:** direct download, tanpa registrasi. — [Zenodo 4351156](https://zenodo.org/records/4351156)
- **Ukuran/format:** total 170,1 MB; `LAS_files_Force_2020_all_wells_train_test_blind_hidden_final.zip` 169,8 MB (LAS); `lithology scoring matrix cost function.xlsx` 14,6 kB; `NPD_Casing_depth_most_wells.xlsx` 27,1 kB; `NPD_Lithostratigraphy_groups_all_wells.xlsx` 80,8 kB; `NPD_Lithostratigraphy_member_formations_all_wells.xlsx` 168,5 kB. — [Zenodo 4351156](https://zenodo.org/records/4351156)
- **Isi:** well log dari 118 sumur; label lithofacies/lithology diinterpretasi manual oleh geoscientist (dikreditkan ke Explocrowd); input kompetisi adalah well log, NPD lithostratigraphy dan posisi X/Y sumur. — [Zenodo 4351156](https://zenodo.org/records/4351156); [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- **Geografi:** lepas pantai Norwegia (halaman Zenodo menulis "Norwegian Sea"). — [Zenodo 4351156](https://zenodo.org/records/4351156)
- **Tugas ML:** multi-class lithology classification dengan penalty matrix; juga missing-log imputation dan generalisasi antar-sumur. — [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- **Isu kualitas:** log "lightly cleaned and partially despiked"; skor bergantung pada penalty matrix; terjadi shake-up besar antara leaderboard dan hidden test (contoh: satu peserta turun dari -0,5121 ke -0,9441), indikasi distribution shift antar-sumur. — [Zenodo 4351156](https://zenodo.org/records/4351156); [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- **Kontes/hasil:** 329 tim mendaftar, 148 submit ke leaderboard, 13 submission runnable dinilai; juara 1 Olawale Ibrahim (skor -0,4690). — [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition). Tercatat juga sebagai challenge "FORCE: Machine Predicted Lithology" (completed) di ThinkOnward. — [ThinkOnward challenges](https://thinkonward.com/app/c/challenges)
- **Link mati/terblokir:** halaman hasil di `sodir.no/en/force/...` mengembalikan HTTP 403 untuk fetch otomatis. — [sodir.no FORCE](https://www.sodir.no/en/force/Previous-events/results-of-the-FORCE-2020-lithology-machine-learning-competition/)
- **Sitasi APA:** Bormann, P., Aursand, P., Dilib, F., Manral, S., & Dischington, P. (2020). *FORCE 2020 well well log and lithofacies dataset for machine learning competition* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.4351156
- **Kesiapan:** **A**.

#### 1.4 FORCE 2020 Fault Mapping (seismik)
- **URL:** folder `fault_mapping_competition/` di https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition, data di Google Drive. — [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- **Isi/hasil:** memetakan fault pada satu seismic cube; 80 tim mendaftar, hanya 5 yang mengirim cube valid; pemenang Sparveon, lalu Equinor, Woodside. — [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- **Isu kualitas:** dataset seismik punya "some migration issues" dan dinilai tidak ideal untuk model fault ML. — [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- **Kesiapan:** **C**.

#### 1.5 SPWLA PDDA Machine Learning Competitions (subset Volve yang sudah dibersihkan)
- **Organisasi GitHub:** https://github.com/pddasig — hanya 4 repositori publik: 2020, 2021, 2023, 2024. — [GitHub pddasig](https://github.com/pddasig)
- **2020 – Sonic Log Synthesis:** latih di Well #1, prediksi DTC dan DTS di Well #2 dari 7 log (Caliper, Neutron, GR, Deep Resistivity, Medium Resistivity, PEF, Density); file `Data3_1_2020.zip`, `sample_submission.csv`, `real_test_result.csv`, starter notebook; data dari Volve; lisensi yang ditulis "Creative Commons Attribution-NonCommercial-ShareAlike"; metrik RMSE; juara UTFE (RMSE 12,35942). — [pddasig 2020](https://github.com/pddasig/Machine-Learning-Competition-2020)
- **2021 – Well-log-based reservoir property estimation:** ~10 sumur satu lapangan; input GR, bulk density, neutron porosity, resistivity, sonic; target VSH, PHIF, SW (0–1); `data.zip`; data Volve; lisensi CC BY-NC-SA; metrik RMSE; juara UTFE (0,0525, linear regression). Paper ringkasan: Fu et al. (2024), *Petrophysics*, 65(1), 108–127, https://doi.org/10.30632/PJV65N1-2024a6. — [pddasig 2021](https://github.com/pddasig/Machine-Learning-Competition-2021)
- **2022:** URL `github.com/pddasig/Machine-Learning-Competition-2022` **HTTP 404**; repositori tidak ada di daftar organisasi. — [pddasig 2022 (404)](https://github.com/pddasig/Machine-Learning-Competition-2022); [GitHub pddasig](https://github.com/pddasig)
- **2023 – Automatic Well-Log Depth Shift:** 9 sumur satu lapangan untuk train/validasi, 3 sumur test tersembunyi; kurva DEPT, GR (referensi), RHOB, NPHI, RD; metrik NMSE (log) dan MAD (depth shift); juara Dreamstar (MDWD+GRU+DTW); lisensi dan nama lapangan tidak tertera. — [pddasig 2023](https://github.com/pddasig/Machine-Learning-Competition-2023)
- **2024:** repositori ada (`Machine-Learning-Competition-2024`), detail belum terbaca saat penulisan awal. — [GitHub pddasig](https://github.com/pddasig)
- **Sitasi APA (2021):** Fu, L., Yu, Y., Xu, C., Ashby, M., McDonald, A., Pan, W., et al. (2024). Well-log-based reservoir property estimation with machine learning: A contest summary. *Petrophysics, 65*(1), 108–127. https://doi.org/10.30632/PJV65N1-2024a6
- **Kesiapan:** **A** (catatan: klausul NonCommercial; lomba akademik aman, tetapi sebut lisensinya).

#### 1.6 SEG 2016 Facies Classification Contest (Hugoton/Panoma, Kansas)
- **URL:** https://github.com/seg/2016-ml-contest — [seg/2016-ml-contest](https://github.com/seg/2016-ml-contest)
- **File:** `facies_vectors.csv`, `training_data.csv`, `validation_data_nofacies.csv`, `nofacies_data.csv`, `blind_stuart_crawford_core_facies.csv`, `prediction_depths.csv`. — [seg/2016-ml-contest](https://github.com/seg/2016-ml-contest)
- **Lisensi:** repositori menyatakan "Please note that the dataset is not openly licensed"; kode Apache-2.0. — [seg/2016-ml-contest](https://github.com/seg/2016-ml-contest)
- **Isi:** sumur training berlabel facies; STUART dan CRAWFORD sebagai blind test. Jumlah sampel/fitur tidak tertulis di README. — [seg/2016-ml-contest](https://github.com/seg/2016-ml-contest)
- **Hasil:** LA_Team 0,6388 (median F1-micro, 100 realisasi), PA Team 0,6250, ispl 0,6231. — [seg/2016-ml-contest](https://github.com/seg/2016-ml-contest)
- **Mirror Kaggle:** halaman berjudul "Well log facies dataset" ada; metadata tidak terbaca. — [Kaggle imeintanis/well-log-facies-dataset](https://www.kaggle.com/datasets/imeintanis/well-log-facies-dataset)
- **Kesiapan:** **A** untuk eksplorasi; lisensi data tidak terbuka sehingga kurang ideal sebagai dataset utama abstrak.

#### 1.7 Kansas Geological Survey (KGS) — arsip LAS, tops, produksi lease
- **URL:** https://www.kgs.ku.edu/PRS/petroDB.html; bulk LAS https://www.kgs.ku.edu/PRS/Scans/Log_Summary/index.html — [KGS petroDB](https://www.kgs.ku.edu/PRS/petroDB.html); [KGS LAS bulk](https://www.kgs.ku.edu/PRS/Scans/Log_Summary/index.html)
- **Isi LAS:** 18 arsip ZIP per tahun (1999 s.d. 30/09/2026), total sekitar 28.900 file LAS, sekitar 9 GB; arsip terbesar 2014 (1,2 GB, 3.231 file) dan 2024 (3.810 file). — [KGS LAS bulk](https://www.kgs.ku.edu/PRS/Scans/Log_Summary/index.html)
- **Data lain:** `ks_wells.zip` (semua sumur, comma-delimited, 13 Nov 2026), `ks_tops.zip`, core analysis, DST, produksi bulanan per lease dari Kansas Department of Revenue (s.d. Juli 2026). — [KGS petroDB](https://www.kgs.ku.edu/PRS/petroDB.html)
- **Lisensi/terms:** disclaimer publik, data "as is", tanpa garansi; tidak ada lisensi formal. — [KGS petroDB](https://www.kgs.ku.edu/PRS/petroDB.html)
- **Isu:** tops "not necessarily confirmed by the KGS"; tool pencarian lama diganti Master List pada 4 Januari 2027. — [KGS petroDB](https://www.kgs.ku.edu/PRS/petroDB.html)
- **Tugas ML:** log imputation skala besar, formation top picking, kopling log dan produksi lease.
- **Sitasi APA:** Kansas Geological Survey. (2026). *Oil and gas well database: LAS files* [Data set]. University of Kansas. https://www.kgs.ku.edu/PRS/Scans/Log_Summary/index.html
- **Kesiapan:** **A/C** (unduh langsung; tidak ada label facies; QC kurva berat).

#### 1.8 Athabasca Oil Sands Well Dataset (McMurray/Wabiskaw), AGS Special Report 006
- **URL:** https://ags.aer.ca/publication/spe-006; unduhan `https://static.ags.aer.ca/files/document/SPE/SPE_006.zip`. — [AGS SPE 006](https://ags.aer.ca/publication/spe-006)
- **Isi:** 2.193 sumur, sekitar 750 dengan core analysis; well log, stratigraphic picks, lithology, porosity, Vshale, Sw; format ASCII. — [AGS SPE 006](https://ags.aer.ca/publication/spe-006); [awesome-open-geoscience](https://github.com/softwareunderground/awesome-open-geoscience)
- **Lisensi:** tidak tertulis di halaman (ada tautan "Copyright & Legal Disclaimers"). — [AGS SPE 006](https://ags.aer.ca/publication/spe-006)
- **Tugas ML:** stratigraphic top picking, lithofacies classification.
- **Sitasi APA:** Wynne, D. A., Attalla, M., Berezniuk, T., Brulotte, M., Cotterill, D. K., Strobl, R., & Wightman, D. (1995). *Athabasca oil sands data: McMurray/Wabiskaw oil sands deposit – Electronic data* (ARC/AGS Special Report 6). Alberta Research Council. https://ags.aer.ca/publication/spe-006
- **Kesiapan:** **A/C**.

#### 1.9 GEOLINK well log dataset
- **URL:** https://github.com/LukasMosser/geolink_dataset; data di Google Drive `https://drive.google.com/drive/folders/1EgDN57LDuvlZAwr5-eHWB5CTJ7K9HpDP`. — [geolink_dataset](https://github.com/LukasMosser/geolink_dataset)
- **Lisensi:** "All data and analysis CC-by-SA-4.0"; kredit data GEOLINK-S2. — [geolink_dataset](https://github.com/LukasMosser/geolink_dataset)
- **Isi:** well log dengan label lithology (topik repo: facies, lithology, petrophysics, wireline); jumlah sumur tidak tertulis di README. — [geolink_dataset](https://github.com/LukasMosser/geolink_dataset)
- **Kesiapan:** **A** (jumlah sumur perlu dicek sendiri).

#### 1.10 Dataset log lain di Hugging Face
- `lauristwn/Nothern_Light_Well_Log` (apache-2.0, 13 downloads, 2026-06-01); `pvyas96/well_log_data` (tanpa deskripsi); `sambal/WellLogBench` (cc-by-4.0, benchmark QA/teks interpretasi well log dari sumur LAS publik, 189 downloads). — [HF API search "well log"](https://huggingface.co/api/datasets?search=well%20log&limit=50)
- **Kesiapan:** **A** tetapi nilai ML numerik rendah (WellLogBench adalah korpus teks/QA, bukan kurva).

### Inferences
- Untuk proyek 6 minggu, FORCE 2020 memberi kombinasi terbaik antara jumlah sumur (118), label, lisensi jelas (CC BY 4.0) dan ukuran kecil (170 MB).
- Subset SPWLA 2021 adalah jalur tercepat untuk menghasilkan "preliminary model results" berbasis petrofisika (VSH/PHIF/SW) karena target sudah dihitung petrophysicist dan ada baseline RMSE pemenang untuk pembanding.
- Karena Volve pindah ke Databricks Marketplace, tim sebaiknya mensitasi landing page Equinor tetapi mengambil data kerja dari subset SPWLA atau mirror Hugging Face agar tidak tertahan proses akun.

### Gaps
- Teks lengkap "Equinor Open Data Licence" tidak terbaca di landing page; rincian ukuran per kategori Volve (well log, WITSML, seismic, reservoir model) tidak ada di halaman 2026.
- SPWLA PDDA 2022 (link 404) dan detail 2024 belum terverifikasi.
- SPE GCS ML Challenge 2021 dan SPE DSEA datathon: belum ditemukan landing page yang bisa diverifikasi. **[BELUM TERVERIFIKASI]**
- Jumlah sampel dan kelas facies SEG 2016 tidak tertulis di README yang terbaca.

---

## 2. Dataset apa yang tersedia untuk drilling (ROP, NPT, stuck pipe, kick)?

### Takeaway
Data drilling time-series terbuka yang paling kuat dan berlisensi jelas adalah Utah FORGE di Geothermal Data Repository (CC BY 4.0, Pason 1 detik dan 10 detik, beberapa sumur, DOI per sumur). Volve WITSML tetap rujukan utama migas tetapi butuh akun Databricks dan parsing berat. Dataset berlabel stuck pipe/kick yang terbuka belum ditemukan; Petrobras 3W adalah pengganti berlabel terdekat (anomali sumur produksi, bukan drilling).

### Cited Findings

#### 2.1 Volve real-time drilling (WITSML) dan turunannya
- **Sumber induk:** bagian dari Volve data village (akses lihat 1.1). — [Equinor Volve data sharing](https://www.equinor.com/energy/volve-data-sharing)
- **Turunan untuk ROP:** paper "Reference dataset for rate of penetration benchmarking" (Tunkiel, Sui, & Wiktorski, 2021, *Journal of Petroleum Science and Engineering*, 196, 108069). — [Crossref 10.1016/j.petrol.2020.108069](https://api.crossref.org/works/10.1016/j.petrol.2020.108069)
- **Status host data turunan:** halaman daftar file penulis di `https://www.ux.uis.no/~atunkiel/file_list.html` mengembalikan **HTTP 403** untuk fetch otomatis; isi tidak terverifikasi. — [ux.uis.no (403)](https://www.ux.uis.no/~atunkiel/file_list.html)
- **Turunan di GitHub:** repo `yohanesnuwara/volve-machine-learning` (sekarang bernama MLGeo, lisensi MIT) memuat CSV ROP optimization, CSV real-time drilling, spreadsheet produksi Volve, `Volve_well_picks_modified.csv`. — [yohanesnuwara/volve-machine-learning](https://github.com/yohanesnuwara/volve-machine-learning)
- **Daily drilling report Volve (teks):** `bengsoon/volve_daily_drilling_report`, ~1,76k baris, 17 kolom (activity, fluid, porePressure, surveyStation, lithShowInfo, dll.), Parquet, CC BY 4.0. — [HF bengsoon/volve_daily_drilling_report](https://huggingface.co/datasets/bengsoon/volve_daily_drilling_report)
- **Tugas ML:** ROP prediction, klasifikasi aktivitas rig dan NPT dari daily drilling report (NLP), deteksi anomali.
- **Sitasi APA:** Tunkiel, A. T., Sui, D., & Wiktorski, T. (2021). Reference dataset for rate of penetration benchmarking. *Journal of Petroleum Science and Engineering, 196*, 108069. https://doi.org/10.1016/j.petrol.2020.108069
- **Kesiapan:** **C** (WITSML mentah) / **A** (CSV di GitHub, cakupan terbatas).

#### 2.2 Utah FORGE — Well 16A(78)-32 Drilling Data
- **Pemilik:** Energy and Geoscience Institute, University of Utah; DOE Utah FORGE (EE0007080). — [GDR 1283](https://gdr.openei.org/submissions/1283)
- **URL/DOI:** https://gdr.openei.org/submissions/1283; DOI 10.15121/1776602. — [GDR 1283](https://gdr.openei.org/submissions/1283)
- **Lisensi:** CC BY 4.0. — [GDR 1283](https://gdr.openei.org/submissions/1283)
- **Akses:** direct download. — [GDR 1283](https://gdr.openei.org/submissions/1283)
- **Ukuran/format:** 15 file, total 2,57 GB; `Drilling Data 10s Intervals.csv` 113,09 MB; `Drilling Data 1s Intervals.csv` 1,16 GB; versi "Standard" (Drilling Data Standard) 119,86 MB dan 1,14 GB; `Final Mud Log.las` 626,59 kB; Pason .las 6,68 MB; daily reports ZIP 13,3 MB; survey XLSX/PDF. — [GDR 1283](https://gdr.openei.org/submissions/1283)
- **Isi:** sumur highly deviated; drilling mulai 30/10/2020, TD 18/12/2020; TVD 8.559 ft, MD 10.987 ft; vertikal lewat ~4.700 ft sedimen lalu granit, deviasi ~65° di bawah 6.000 ft; suhu toe >442°F (228°C). — [GDR 1283](https://gdr.openei.org/submissions/1283)
- **Isu:** nama channel (ROP, WOB, RPM, torque) tidak dicantumkan di landing page, harus dicek dari header CSV; file 1 detik terpotong jika dibuka di Excel. — [GDR 1283](https://gdr.openei.org/submissions/1283)
- **Geologi:** geothermal EGS, granit (bukan reservoir migas); tetap relevan untuk fisika ROP/MSE hard rock.
- **Sitasi APA:** McLennan, J., Nash, G., Moore, J., Skowron, G., & Woolsey, S. (2021). *Utah FORGE: Well 16A(78)-32 drilling data* [Data set]. Geothermal Data Repository. https://doi.org/10.15121/1776602
- **Kesiapan:** **A**.

#### 2.3 Utah FORGE — Drilling Data for Student Competition (Well 58-32)
- **URL/DOI:** https://gdr.openei.org/submissions/1113; DOI 10.15121/1495411; CC BY 4.0. — [GDR 1113](https://gdr.openei.org/submissions/1113)
- **File:** `Well 58-32 Processed Pason Log.csv` 1,24 MB (di-downscale ke ~1 ft/0,3 m); `Well 58-32 Raw Pason Log.csv` 603,4 MB (1 Hz). — [GDR 1113](https://gdr.openei.org/submissions/1113)
- **Variabel:** ROP, weight on bit, temperature, pump pressure, "etc."; keyword menyebut torque dan flow. — [GDR 1113](https://gdr.openei.org/submissions/1113)
- **Sitasi APA:** Podgorney, R., McLennan, J., & Moore, J. (2018). *Utah FORGE: Drilling data for student competition* [Data set]. Geothermal Data Repository. https://doi.org/10.15121/1495411
- **Kesiapan:** **A** (file processed 1,24 MB adalah titik awal tercepat untuk model ROP).

#### 2.4 Utah FORGE — Logs and Data from Deep Well 58-32 (MU-ESW1)
- **URL/DOI:** https://gdr.openei.org/submissions/1006; DOI 10.15121/1452735; CC BY 4.0. — [GDR 1006](https://gdr.openei.org/submissions/1006)
- **File:** 11 file, 2,24 GB; `MU-ESW1 data to 7536' TD.csv` 919 kB (drilling per 1 ft, 85,18–7.536,25 ft); `Well 58-32 Pason Logs.zip` 61,08 MB (CSV, 31/7/2017–13/9/2017); `Well 58-32 Logs.zip` 1,6 GB (Schlumberger logs); `Sonic Log.las` 2,86 MB; daily drilling reports 63,57 MB; mud log PDF. — [GDR 1006](https://gdr.openei.org/submissions/1006)
- **Nilai tambah:** satu sumur yang punya drilling data dan wireline log lengkap sekaligus (DSI, FMI, array induction), cocok untuk kopling log dan ROP. — [GDR 1006](https://gdr.openei.org/submissions/1006)
- **Sitasi APA:** Nash, G., & Moore, J. (2018). *Utah FORGE: Logs and data from deep well 58-32 (MU-ESW1)* [Data set]. Geothermal Data Repository. https://doi.org/10.15121/1452735
- **Kesiapan:** **A**.

#### 2.5 Utah FORGE — sumur lain
- **16B(78)-32 Drilling Data:** https://gdr.openei.org/submissions/1516, DOI 10.15121/1998591, CC BY 4.0, 9 file 393,06 MB (Pason Data.zip 129,39 MB, Mud Logs.zip 172,58 MB, End of Well Report 65,4 MB, Daily Reports 19,89 MB). — [GDR 1516](https://gdr.openei.org/submissions/1516)
- **16B(78)-32 Sanvean bit data:** https://gdr.openei.org/submissions/1561, DOI 10.15121/2205632, CC BY 4.0; ZIP 7 CSV 171,23 MB; ROP, top drive torque, bit box temperature, RPM (gyro), shock X/Y/Z, digabung dengan EDR time-based; satu ZIP lain 621,95 MB password-protected dan butuh viewer vendor. — [GDR 1561](https://gdr.openei.org/submissions/1561)
- **56-32 Drilling Data and Logs:** submission 1295 (Pason, daily reports, mud log, Schlumberger logs; 9,48 GB). — [GDR search](https://gdr.openei.org/search?q=utah+forge+drilling+data)
- **78B-32 Daily Drilling Reports and Logs:** submission 1330. — [GDR search](https://gdr.openei.org/search?q=utah+forge+drilling+data)
- **68-32 dan 78-32 (sumur monitor seismik):** https://gdr.openei.org/submissions/1153, DOI 10.15121/1542648, 171,52 MB, drilling report, lithologic log, daily reports. — [GDR 1153](https://gdr.openei.org/submissions/1153)
- **Portal FORGE di GDR:** "Content is available under Creative Commons Attribution 4.0 unless otherwise noted". — [GDR FORGE](https://gdr.openei.org/forge)
- **Tugas ML:** generalisasi model ROP lintas sumur (latih di 58-32/16A, uji di 16B/56-32), deteksi drilling dysfunction dari shock/vibration (Sanvean).
- **Kesiapan:** **A**.

#### 2.6 Petrobras 3W Dataset (anomali sumur produksi; relevan sebagai proxy "abnormal event")
- **URL:** https://github.com/petrobras/3W — [petrobras/3W](https://github.com/petrobras/3W)
- **Lisensi:** data CC BY 4.0, kode Apache 2.0. — [petrobras/3W](https://github.com/petrobras/3W)
- **Versi/ukuran:** 2.0.0 (25 Juli 2024); Parquet (pyarrow, brotli), satu file per instance dalam subfolder `0`–`9`; ukuran turun dari 4,89 GB ke 1,74 GB; 42 sumur riil; 27 variabel. — [3W dataset README](https://github.com/petrobras/3W/blob/main/dataset/README.md); [3W structure](https://github.com/petrobras/3W/blob/main/3W_DATASET_STRUCTURE.md)
- **Kelas:** 0 Normal; 1 Abrupt Increase of BSW; 2 Spurious Closure of DHSV; 3 Severe Slugging; 4 Flow Instability; 5 Rapid Productivity Loss; 6 Quick Restriction in PCK; 7 Scaling in PCK; 8 Hydrate in Production Line; 9 Hydrate in Service Line. — [3W dataset.ini](https://raw.githubusercontent.com/petrobras/3W/main/dataset/dataset.ini)
- **Variabel:** tekanan (P-PDG, P-TPT, P-MON-CKP, P-ANULAR, ...), suhu (T-PDG, T-TPT, ...), bukaan choke (ABER-CKP, ABER-CKGL), laju gas lift QGL, status valve, plus `class` dan `state`. — [3W dataset.ini](https://raw.githubusercontent.com/petrobras/3W/main/dataset/dataset.ini)
- **Sitasi:** Vargas et al. (2019), *Journal of Petroleum Science and Engineering*, 181, DOI 10.1016/j.petrol.2019.106223; Vargas et al. (2026), "3W Dataset 2.0.0", *Scientific Data*, 13, 949, DOI 10.1038/s41597-026-07225-z. — [3W CITATION.md](https://github.com/petrobras/3W/blob/main/CITATION.md)
- **Mirror Kaggle:** halaman berjudul "3W Dataset - Undesirable events in oil wells" ada; metadata tidak terbaca. — [Kaggle afrniomelo/3w-dataset](https://www.kaggle.com/datasets/afrniomelo/3w-dataset)
- **Catatan relevansi:** deteksi abnormal event lebih dekat ke Chamber 2 (early warning), tetapi QGL dan choke membuatnya layak untuk production surveillance/gas lift di Chamber 1.
- **Kesiapan:** **A**.

#### 2.7 NORCE OpenLab Drilling (simulator, data sintetis)
- **URL:** https://openlab.app/ — [OpenLab](https://openlab.app/)
- **Isi:** simulator drilling berbasis web dari NORCE (well flow dan drillstring mechanics), bisa di-script lewat paket Matlab/Python; ada tautan "Try for free". — [OpenLab](https://openlab.app/)
- **Terms:** lisensi non-exclusive, non-transferable; tidak boleh untuk real-time decision support; publikasi wajib merujuk OpenLab. — [OpenLab](https://openlab.app/)
- **Tugas ML:** membangkitkan skenario kick/loss sintetis berlabel ketika data riil berlabel tidak ada.
- **Kesiapan:** **B**.

#### 2.8 Hugging Face: pencarian "drilling"
- Dari 17 hasil, hanya `bengsoon/volve_daily_drilling_report` yang jelas data drilling migas; `Anticloud/anticloud-drilling` mengaku kategori OIL_GAS tetapi tanpa dokumentasi yang bisa dipercaya; sisanya machining, laser, robotika, astronomi. — [HF API search "drilling"](https://huggingface.co/api/datasets?search=drilling&limit=50)

### Inferences
- Kombinasi 58-32 (processed 1 ft) untuk baseline cepat dan 16A(78)-32 (10 detik) untuk uji generalisasi adalah jalur paling realistis menuju hasil ROP dalam hitungan hari, dengan DOI dan lisensi yang rapi untuk sitasi APA.
- Kelemahan FORGE untuk juri migas: litologi granit geothermal. Abstrak perlu menjelaskan bahwa metode diuji pada data hard-rock terbuka dan dapat dipindahkan ke sumur migas (atau divalidasi silang pada Volve).
- Klaim "stuck pipe/kick prediction" dengan data riil berlabel berisiko tinggi karena data terbuka berlabel belum ditemukan; opsi realistis adalah proxy label dari daily drilling report Volve (NLP) atau data sintetis OpenLab.

### Gaps
- Pencarian Zenodo untuk "stuck pipe", "kick detection", "lost circulation" gagal (timeout/HTTP 400 dari API), dan pencarian "rate of penetration" hanya mengembalikan ringkasan IODP yang tidak relevan. — [Zenodo API](https://zenodo.org/api/records?q=%22rate%20of%20penetration%22%20drilling&type=dataset&size=25)
- Mendeley Data dan Kaggle tidak bisa ditelusuri secara terprogram dari sesi ini. **[BELUM TERVERIFIKASI]**
- Ukuran dan struktur WITSML Volve di Databricks tidak terverifikasi.

---

## 3. Dataset apa yang tersedia untuk production forecasting dan optimization?

### Takeaway
Data produksi publik yang paling mudah dipakai hari ini adalah Norwegia FactPages (bulanan per lapangan sejak 1979, ekspor CSV, NLOD), Brasil ANP (per sumur per bulan sejak 2005, file pre-salt terpisah), Texas RRC dan BOEM/BSEE OGOR-A. Volve daily production tetap satu-satunya data harian per sumur lengkap dengan tekanan/choke, tetapi hanya satu lapangan kecil.

### Cited Findings

#### 3.1 Volve daily/monthly production
- **Induk:** Volve data village (1.1); produksi lapangan 2008–2016. — [Equinor Volve data sharing](https://www.equinor.com/energy/volve-data-sharing)
- **Mirror Kaggle:** halaman berjudul "Volve production data" ada; pemilik, lisensi, ukuran tidak terbaca. — [Kaggle lamyalbert/volve-production-data](https://www.kaggle.com/datasets/lamyalbert/volve-production-data)
- **Mirror GitHub:** spreadsheet produksi Volve ada di repo MLGeo. — [yohanesnuwara/volve-machine-learning](https://github.com/yohanesnuwara/volve-machine-learning)
- **Kesiapan:** **A** (lewat mirror) / **B** (sumber resmi).

#### 3.2 Norwegian Offshore Directorate (Sodir) FactPages — produksi bulanan per lapangan
- **URL:** https://factpages.sodir.no/ ; tabel https://factpages.sodir.no/en/field/TableView/Production/Saleable/Monthly — [FactPages](https://factpages.sodir.no/); [FactPages monthly production](https://factpages.sodir.no/en/field/TableView/Production/Saleable/Monthly)
- **Isi:** per lapangan per bulan: net oil (mill Sm³), gas (bill Sm³), NGL, condensate, oil equivalents, produced water; rekaman 1979 sampai September 2026. — [FactPages monthly production](https://factpages.sodir.no/en/field/TableView/Production/Saleable/Monthly)
- **Akses/format:** ekspor Excel, XML, CSV (seluruh baris). — [FactPages monthly production](https://factpages.sodir.no/en/field/TableView/Production/Saleable/Monthly)
- **Lisensi:** Norwegian Licence for Open Government Data (NLOD); materi pihak ketiga (laporan, core image, log) bisa punya batasan. — [FactPages](https://factpages.sodir.no/)
- **Update:** sinkron harian; last sync 05.12.2026 01:55. — [FactPages](https://factpages.sodir.no/)
- **Isi lain:** wellbores, fields, discoveries, licences, facilities, stratigraphy, CO2 storage. — [FactPages](https://factpages.sodir.no/)
- **Tugas ML:** decline curve/forecasting tingkat lapangan, clustering profil produksi, water-cut trend.
- **Isu:** agregasi lapangan (bukan sumur), tanpa tekanan/choke.
- **Sitasi APA:** Norwegian Offshore Directorate. (2026). *FactPages: Field production, monthly* [Data set]. https://factpages.sodir.no/en/field/TableView/Production/Saleable/Monthly
- **Kesiapan:** **A**.

#### 3.3 Brasil ANP — Produção de petróleo e gás natural por poço
- **URL:** https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco — [ANP dados abertos](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco)
- **Isi:** per sumur: oil (bbl/day), gas (Mm³/day), field, basin, state, operator, nomor kontrak, bulan/tahun referensi, API gravity. Halaman yang terbaca tidak menyebut kolom air. — [ANP dados abertos](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco)
- **Cakupan:** terbit sejak 2010 dengan batch historis 2005–2009; arsip tahunan 2005–2020 (`producao-por-poco-{year}.zip`), file bulanan 2021 dan seterusnya. — [ANP dados abertos](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco)
- **Pre-salt:** tiap bulan tiga file: onshore, offshore, pre-salt (subset offshore di dalam poligon pre-salt). — [ANP dados abertos](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco)
- **Update:** bulanan dengan lag dua bulan. — [ANP dados abertos](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco)
- **Format/lisensi:** ZIP; metadata PDF; lisensi tidak tertulis di halaman. — [ANP dados abertos](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco)
- **Isu:** penamaan file tidak konsisten antar tahun; metadata berbahasa Portugis.
- **Sitasi APA:** Agência Nacional do Petróleo, Gás Natural e Biocombustíveis. (2026). *Produção de petróleo e gás natural por poço* [Data set]. https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco
- **Kesiapan:** **A/C**.

#### 3.4 North Dakota (NDIC / DMR Oil and Gas Division)
- **Status:** `https://www.dmr.nd.gov/oilgas/` dan `https://www.dmr.nd.gov/dmr/oilgas` keduanya **connect ECONNREFUSED** pada 2026-12-06. — [dmr.nd.gov/oilgas](https://www.dmr.nd.gov/oilgas/); [dmr.nd.gov/dmr/oilgas](https://www.dmr.nd.gov/dmr/oilgas)
- **Isi, biaya langganan, format:** **[BELUM TERVERIFIKASI]**.
- **Kesiapan:** **D** dari jaringan ini (perlu dicek ulang manual lewat browser).

#### 3.5 Texas Railroad Commission (RRC)
- **URL:** https://www.rrc.texas.gov/resource-center/research/data-sets-available-for-download/ — [RRC datasets](https://www.rrc.texas.gov/resource-center/research/data-sets-available-for-download/)
- **Isi:** Production Data Query Dump (produksi sejak 1993, CSV, update Sabtu terakhir tiap bulan), Full Wellbore (EBCDIC/ASCII), Drilling Permit Master, Completion Information, directional survey. Tidak ada digital well log. — [RRC datasets](https://www.rrc.texas.gov/resource-center/research/data-sets-available-for-download/)
- **Biaya/akses:** gratis; unduh dari `mft.rrc.texas.gov`. — [RRC datasets](https://www.rrc.texas.gov/resource-center/research/data-sets-available-for-download/)
- **Versi ringkas:** Zenodo "Texas Oil & Gas Production and County Mineral Appraisal Summary (1993–2026)", DOI 10.5281/zenodo.23818209, CC BY-NC 4.0, 117,4 kB, tingkat county dan operator. — [Zenodo 23818209](https://zenodo.org/records/23818209)
- **Kesiapan:** **C** (dump besar, level lease) / **A** (ringkasan Zenodo, tetapi terlalu agregat).

#### 3.6 BOEM / BSEE Gulf of Mexico
- **URL:** https://www.data.boem.gov/ ; https://www.data.bsee.gov/ — [BOEM Data Center](https://www.data.boem.gov/); [BSEE Data Center](https://www.data.bsee.gov/)
- **Isi:** OGOR-A (produksi per well, ASCII, dari 1947), OGOR-B dan OGOR-C (dari 1985), borehole, directional survey, well test, APD, eWell Well Activity Reports (WAR), platform. — [BOEM Data Center](https://www.data.boem.gov/); [BSEE Data Center](https://www.data.bsee.gov/)
- **Format:** ASCII fixed/delimited (zip), PDF, query online. — [BOEM Data Center](https://www.data.boem.gov/)
- **Biaya/terms:** tidak dinyatakan di halaman; ada tautan "Fees for Services" untuk dokumen pindaian. — [BOEM Data Center](https://www.data.boem.gov/)
- **Tugas ML:** forecasting deepwater per sumur; WAR sebagai sumber aktivitas drilling/NPT.
- **Kesiapan:** **A/C**.

#### 3.7 Petrinex Public Data (Alberta, Saskatchewan, BC, Manitoba)
- **URL:** https://www.petrinex.ca/PD/Pages/default.aspx ; Alberta `/public-data/apd/`; Saskatchewan `/public-data/spd/`. — [Petrinex Public Data](https://www.petrinex.ca/PD/Pages/default.aspx)
- **Isi:** Conventional Volumetric Extracts (tanpa data Experimental/Confidential), Business Associate Infrastructure Report; laporan tersedia sebagai CSV. — [Petrinex Public Data](https://www.petrinex.ca/PD/Pages/default.aspx); [Petrinex APD](https://www.petrinex.ca/public-data/apd/)
- **Link lama mati:** `https://www.petrinex.ca/PD/Pages/APD.aspx` HTTP 404. — [Petrinex APD lama (404)](https://www.petrinex.ca/PD/Pages/APD.aspx)
- **Kesiapan:** **A/C** (rentang bulan tidak tertulis di halaman).

#### 3.8 Lainnya (terverifikasi sebagian)
- **Kansas (KGS):** produksi bulanan per lease, lihat 1.7. — [KGS petroDB](https://www.kgs.ku.edu/PRS/petroDB.html)
- **Belanda (NLOG):** "Monthly production and injection figures for every well are available after two months". — [NLOG data](https://www.nlog.nl/en/data)
- **Oklahoma (OCC):** tidak ada file produksi di halaman OCC; produksi dipegang Oklahoma Tax Commission (OkTAP). Yang ada: RBDMS Well Data (CSV/XLSX, nightly), well completions 2010–sekarang, UIC injection volumes 2006–2025. — [OCC oil gas data](https://oklahoma.gov/occ/divisions/oil-gas/oil-gas-data.html)
- **New Mexico (OCD):** OCD Imaging, FTP server dengan data dictionary, Geospatial Hub. — [NM OCD data](https://www.emnrd.nm.gov/ocd/ocd-data/)
- **Petrobras 3W:** lihat 2.6 untuk surveillance sumur gas lift.

#### 3.9 Tidak terjangkau pada 2026-12-06
- Pennsylvania DEP report extracts: HTTP 500. — [PA DEP](https://greenport.pa.gov/ReportExtracts/OG/Index)
- Colorado ECMC: timeout di `ecmc.state.co.us/data2.html`, HTTP 403 di `ecmc.colorado.gov`. — [ECMC lama](https://ecmc.state.co.us/data2.html); [ECMC baru](https://ecmc.colorado.gov/)
- Alaska AOGCC: HTTP 403. — [AOGCC](https://www.commerce.alaska.gov/web/aogcc/Data.aspx)
- Meksiko CNH SIH: HTTP 522. — [CNH SIH](https://sih.hidrocarburos.gob.mx/)
- Kolombia ANH: ECONNREFUSED. — [ANH](https://www.anh.gov.co/es/operaciones-y-regal%C3%ADas/sistemas-integrados-de-operaciones/estad%C3%ADsticas-de-producci%C3%B3n/)
- Argentina datos.energia.gob.ar (produksi per sumur): ECONNREFUSED. — [datos.energia.gob.ar](https://datos.energia.gob.ar/dataset/produccion-de-petroleo-y-gas-por-pozo)
- Saskatchewan halaman laporan: HTTP 404 (gunakan Petrinex SPD). — [Saskatchewan](https://www.saskatchewan.ca/business/agriculture-natural-resources-and-industry/oil-and-gas/oil-and-gas-licensing-operations-and-requirements/oil-and-gas-drilling-and-production-reports)

#### 3.10 SPE Data Repository
- **URL:** https://www.spe.org/en/industry/data-repository/ ; data di https://www.spe.org/datasets (halaman login). — [SPE data repository](https://www.spe.org/en/industry/data-repository/); [SPE datasets (login)](https://www.spe.org/datasets)
- **Akses:** "SPE membership is not required, but users must have a site login to access the datasets". — [SPE data repository](https://www.spe.org/en/industry/data-repository/)
- **Terms:** "The sole stipulation to its use is that it is properly referenced..."; format sitasi "SPE Data Repository: Data Set: {data set number}, Well Number: {well number}. From URL: {retrieved from URL}". — [SPE data repository](https://www.spe.org/en/industry/data-repository/)
- **Catatan:** dikumpulkan grup BERG (Bleeding Edge of RTA Group) yang sudah tidak aktif; data bisa dianonimkan pada 5 level. — [SPE data repository](https://www.spe.org/en/industry/data-repository/)
- **Daftar dataset:** tidak terlihat tanpa login. **[BELUM TERVERIFIKASI]**
- **Kesiapan:** **B**.

### Inferences
- Untuk forecasting per sumur dengan sinyal operasi (tekanan, choke), Volve tetap tak tergantikan; untuk membuktikan skala dan generalisasi, ANP per-sumur atau FactPages per-lapangan adalah pasangan yang wajar.
- Data regulator AS sangat besar tetapi level lease/bulanan dan format lawas (EBCDIC, fixed-width) membuatnya mahal untuk proyek 6 minggu.

### Gaps
- North Dakota tidak dapat diverifikasi (server menolak koneksi).
- Dataset ESP dan gas lift terbuka (selain 3W) belum ditemukan. **[BELUM TERVERIFIKASI]**
- Enverus/DrillingInfo free samples tidak dicek. **[BELUM TERVERIFIKASI]**

---

## 4. Benchmark reservoir model apa yang terbuka?

### Takeaway
SPE10, UNISIM, Norne/SPE via OPM, Egg Model, COSTA dan Drogon semuanya masih bisa diunduh dengan lisensi yang tertulis; semuanya sintetis atau semi-sintetis dan cocok untuk surrogate modelling atau optimasi, bukan untuk klaim "data lapangan".

### Cited Findings
- **SPE10 Model 2:** grid 60 × 220 × 85 (~1,122 × 10⁶ sel), Tarbert (35 layer atas) dan Upper Ness fluvial (50 layer bawah); 1 injector + 4 producer; file `por_perm_case2a.zip` 18,5 MB (versi koreksi); halaman bertanggal 16/05/00; tanpa lisensi eksplisit. — [SPE CSP dataset 2](https://www.spe.org/web/csp/datasets/set02.htm)
- **UNISIM-I, II, III, IV (CEPETRO-Unicamp):** kasus I-D/I-M/I-H/I-R, II-D/II-M/II-H/II-R, III-2019/III-2022, IV-2019/2022/2024/2026; "freely accessible"; simulation deck di bawah Open Database License (ODbL) 1.0, isi di bawah DbCL 1.0; wajib sitasi nama benchmark. — [UNISIM benchmarks](https://www.unisim.cepetro.unicamp.br/benchmarks/en/)
- **OPM opm-data:** Norne, Sleipner, SPE1, SPE3, SPE5, SPE9, SPE10; deck di bawah Open Database License, isi di bawah Database Contents License; Volve tidak ada di repo ini. — [OPM/opm-data](https://github.com/OPM/opm-data)
- **Egg Model:** Jansen (2013), 4TU.ResearchData, DOI 10.4121/uuid:916c86cd-3558-4672-829a-105c62985ab2; `data.zip` ~49,3 MB; ensemble 101 realisasi reservoir channelized, 8 water injector dan 4 producer; input untuk Dynamo/Mores, Eclipse, AD-GPRS, MRST; lisensi "4TU General Terms of Use". — [4TU Egg Model](https://data.4tu.nl/articles/dataset/The_Egg_Model_-_data_files/12707642)
- **COSTA Model:** Costa Gomes, Geiger, & Arnold (2022), Heriot-Watt University, DOI 10.17861/6e36e28d-50d9-4e31-9790-18db4bce6e5d; CC BY; satu ZIP ~8,01 GB; carbonate reservoir hierarkis untuk uncertainty quantification dan history matching. — [Heriot-Watt COSTA](https://researchportal.hw.ac.uk/en/datasets/costa-model-hierarchical-carbonate-reservoir-benchmarking-case-st/)
- **Drogon (Equinor):** model reservoir sintetis dengan setup FMU lengkap (Eclipse, ERT, RMS, sim2seis); data/teks CC-BY-SA-4.0, kode GPL-3.0. — [equinor/fmu-drogon](https://github.com/equinor/fmu-drogon)
- **OLYMPUS (ISAPP):** benchmark field development optimization dengan fault, barrier, channel; halaman menautkan "Optimization Challenge download files" dan "Data sharepoint"; cara akses dan terms tidak tertulis di halaman deskripsi. — [ISAPP OLYMPUS](https://www.isapp2.com/optimization-challenge/reservoir-model-description.html)
- **Brugge (TNO):** landing page publik belum ditemukan. **[BELUM TERVERIFIKASI]**

### Inferences
- Jika tim memilih production optimization, UNISIM-I/II (ODbL) atau Egg Model memberi "ground truth" simulasi yang bisa dipasangkan dengan data riil Volve.

### Gaps
- Brugge dan mekanisme unduh OLYMPUS belum terverifikasi.

---

## 5. Dataset seismik, core dan digital rock apa yang terbuka?

### Takeaway
TerraNubis (dGB) masih menyajikan F3, Penobscot dan Poseidon dengan lisensi CC BY-SA 3.0; benchmark facies F3 di Zenodo berlisensi MIT. Beberapa portal lain (SEG wiki, SEAM, Digital Rocks Portal) menolak fetch otomatis pada tanggal verifikasi.

### Cited Findings
- **Netherlands F3 (F3 Demo 2023):** Blok F3 Dutch North Sea; proyek OpendTect, 3D ~386,92 km² (inline 100–750, crossline 300–1250, bin 25 m), 8 horizon, 4 sumur (F02-1, F03-2, F03-4, F06-1) dengan sonic, GR, density, porosity; 7,6 GB (4,5 GB unduhan); CC BY-SA 3.0. — [TerraNubis F3](https://terranubis.com/datainfo/F3-Demo-2020)
- **F3 Facies Classification Benchmark:** Alaudah, Michalowicz, Alfarraj, & AlRegib (2019), DOI 10.5281/zenodo.3755060, MIT License, 2,1 GB (`data.zip` 1,1 GB, `raw.zip` 1,1 GB), model geologi 3D beranotasi penuh dari seismik F3 dan 26 well log. — [Zenodo 3755060](https://zenodo.org/records/3755060)
- **Penobscot:** Scotian Shelf, Nova Scotia; 3D ~90,27 km², prestack, sumur L-30 dan B-41 dengan log; 12,4 GB (8,7 GB unduhan); CC BY-SA 3.0. — [TerraNubis Penobscot](https://terranubis.com/datainfo/Penobscot)
- **Poseidon 3D:** Browse Basin, NW Shelf Australia; 3D + angle stacks + 10 sumur (mis. Kronos 1, Poseidon 1); 22,1 GB (13,2 GB unduhan); "Creative Commons 3.0"; data sumur tambahan dari NOPIMS. — [TerraNubis Poseidon](https://terranubis.com/datainfo/NW-Shelf-Australia-Poseidon-3D)
- **Daftar gratis TerraNubis lain:** Blake Ridge Hydrates 3D, Laurentian Basin, OGA MNSH, OGA Rockall Trough, USGS Beaufort Sea, USGS Central Alaska. — [TerraNubis free list](https://terranubis.com/datalist/free)
- **Utah FORGE 58-32 Core Data:** core image, CT scan, parameter coring (GDR submission 1007). — [GDR search](https://gdr.openei.org/search?q=utah+forge+drilling+data)
- **ThinkOnward (eks Xeek):** 33 challenge selesai, 0 aktif; termasuk seismik (fault, horizon, denoising), "Stranger Sections" (thin-section image), "Steam Optimization" (South Belridge). — [ThinkOnward challenges](https://thinkonward.com/app/c/challenges)
- **Tidak terjangkau:** SEG wiki Open data (HTTP 403), termasuk halaman Teapot Dome (403); SEAM open data (403); Digital Rocks Portal dan digitalporousmedia.org (ECONNREFUSED). — [SEG wiki](https://wiki.seg.org/wiki/Open_data); [SEG wiki Teapot](https://wiki.seg.org/wiki/Teapot_dome_3D_survey); [SEAM](https://seg.org/SEAM/open-data); [Digital Rocks Portal](https://www.digitalrocksportal.org/)

### Inferences
- Seismik berada di luar tiga contoh eksplisit Chamber 1 (log, drilling, produksi); cukup sebagai data pendukung integrasi, bukan dataset utama.

### Gaps
- Parihaka, Teapot Dome (RMOTC), SEAM, dataset core image: tidak terverifikasi karena portal menolak akses. **[BELUM TERVERIFIKASI]**

---

## 6. Repositori pemerintah/regulator mana yang membuka data sumur, dan dengan syarat apa?

### Takeaway
Norwegia (NLOD) dan AS (domain publik de facto) paling terbuka; UK NDR dan Australia NOPIMS perlu registrasi; Selandia Baru memungut NZ$350 per Data Pack; beberapa portal tidak bisa dijangkau pada tanggal verifikasi.

### Cited Findings
- **Norwegia – FactPages:** lihat 3.2. Halaman Diskos dan halaman open data `sodir.no` mengembalikan HTTP 403 untuk fetch otomatis. — [FactPages](https://factpages.sodir.no/); [sodir.no Diskos (403)](https://www.sodir.no/en/diskos/)
- **UK – NSTA National Data Repository:** portal https://ndr.nstauthority.co.uk/ resolve; data dikelompokkan per Project ID (well, seismic, dll.); ada Register; akses unduh diminta lewat Company ID; "academics" diarahkan ke New Company Request Form; NDR User Agreement bertanggal 2023-07-01; unduhan dihitung terhadap kuota bulanan; paket unduhan bisa butuh hingga 24 jam. — [NSTA NDR](https://ndr.nstauthority.co.uk/)
- **UK – NSTA Open Data:** portal `https://open-data-ukcs-transition.hub.arcgis.com/search`; tema Wells, Production, Seismic, Fields. URL lama `.../data/national-data-repository-ndr/` HTTP 404. — [NSTA data](https://www.nstauthority.co.uk/data-and-insights/data/); [NSTA NDR page lama (404)](https://www.nstauthority.co.uk/data-and-insights/data/national-data-repository-ndr/)
- **Belanda – NLOG:** well log, cuttings, core, laporan terbuka setelah masa kerahasiaan 5 tahun; seismik umumnya 5 tahun (multi-client 10 tahun); produksi/injeksi bulanan per sumur setelah 2 bulan; Datacenter di `nlog.nl/datacenter`. — [NLOG data](https://www.nlog.nl/en/data)
- **Australia – NOPIMS:** sistem data petroleum offshore, dikembangkan ulang oleh NOPTA; akses di `public.neats.nopta.gov.au/nopims`; permintaan data ke ausgeodata@ga.gov.au. — [GA NOPIMS](https://www.ga.gov.au/nopims)
- **Selandia Baru – Petroleum Exploration Data Pack 2025:** composite well data (LAS QC) untuk 728 sumur, >42.000 km² 3D dan 310.000 line-km 2D, data produksi semua lapangan; dikirim lewat Microsoft Azure; "An administration fee of NZ$350 applies per Data Pack order (excluding GST)". — [NZPAM datapack](https://www.nzpam.govt.nz/maps-geoscience/petroleum-datapack)
- **Kanada – Alberta/Saskatchewan:** lihat 3.7 (Petrinex) dan 1.8 (AGS).
- **AS – KGS, RRC, OCC, NM OCD, BOEM/BSEE:** lihat 1.7, 3.5, 3.6, 3.8.
- **AS – Utah FORGE (GDR):** lihat 2.2–2.5.
- **AS – MRCSP di EDX (NETL):** `edx.netl.doe.gov/group/mrcsp` redirect 302 ke halaman login. — [EDX MRCSP](https://edx.netl.doe.gov/group/mrcsp)
- **MSEEL:** domain `mseel.org` sekarang redirect 301 ke situs yang tidak berhubungan (`forestridgehealth.com`); anggap **link mati**. — [mseel.org](https://mseel.org/)
- **Denmark – GEUS:** URL yang dicoba HTTP 404. **[BELUM TERVERIFIKASI]** — [GEUS (404)](https://eng.geus.dk/products-services-facilities/data-and-maps/oil-and-gas-data)
- **Queensland – GSQ Open Data Portal:** HTTP 403 (katalog awesome-open-geoscience mencatat VPN bisa memicu 403). — [GSQ](https://geoscience.data.qld.gov.au/); [awesome-open-geoscience](https://github.com/softwareunderground/awesome-open-geoscience)

### Inferences
- Untuk tenggat 5 Januari 2027, repositori yang butuh persetujuan organisasi (UK NDR) atau biaya (NZ) sebaiknya dihindari.

### Gaps
- DISKOS public data, GEUS, ANH Kolombia, CNH Meksiko, WAPIMS, REATE Brasil: tidak terverifikasi.

---

## 7. Indonesia: apa yang benar-benar bisa diakses?

### Takeaway
Portal MDR (`datamigas.esdm.go.id`) hidup dan menampilkan inventaris ratusan ribu record, tetapi halaman publiknya tidak menjelaskan keanggotaan, tarif, atau data yang gratis; tidak ada bukti dari halaman yang terbaca bahwa mahasiswa bisa mengunduh log atau produksi per sumur tanpa login. Data Indonesia yang pasti terbuka hanya statistik agregat (HEESI).

### Cited Findings
- **MDR (Migas Data Repository):** landing https://datamigas.esdm.go.id/ resolve; ada "Log In Portal"; helpdesk helpdesk.datamigas@esdm.go.id. — [MDR](https://datamigas.esdm.go.id/)
- **Inventaris digital (label "Realtime Update"):** Digital Well Log 172.027 records; Digital Image Well Log 273.192; Digital Well Report 394.035; 2D Seismic Processed Digital Data 394.851; 3D Seismic Processed Digital Data 49.331; Digital Technical Report 179.797; Well Casing 48.597. — [MDR](https://datamigas.esdm.go.id/)
- **Inventaris fisik (diperbarui 30 Oktober 2026):** Printed Well Log 268.881 book; Well Sample and Well Core Sample 60.610 box; Round Tape 367.260 reel; Cartridge 266.504 pcs. — [MDR](https://datamigas.esdm.go.id/)
- **Regulasi/terms:** tautan "Regulasi" menuju `https://datamigas.esdm.go.id/docsviewer/DocumentView.aspx?filename=termandco`, tetapi isinya kosong bagi fetch otomatis. — [MDR termandco](https://datamigas.esdm.go.id/docsviewer/DocumentView.aspx?filename=termandco)
- **Halaman publik tidak memuat** teks tentang keanggotaan, tarif/PNBP, atau "data terbuka". — [MDR](https://datamigas.esdm.go.id/)
- **HEESI (Handbook of Energy & Economic Statistics of Indonesia):** edisi 2010–2025 tersedia untuk diunduh; edisi terbaru 2025. — [ESDM HEESI](https://www.esdm.go.id/id/publikasi/handbook-of-energy-economic-statistics-of-indonesia-heesi)
- **Ditjen Migas:** situs https://migas.esdm.go.id/ memuat tautan "Data & Informasi Migas" (harga minyak mentah dan lifting migas) dan PPID untuk permintaan informasi. — [Ditjen Migas](https://migas.esdm.go.id/)
- **Tidak terjangkau:** SKK Migas HTTP 403; `satudata.esdm.go.id` ENOTFOUND (domain tidak resolve); ESDM One Map geoportal menampilkan "Aplikasi sementara sedang dalam proses perbaikan layanan"; tabel BPS produksi minyak bumi dan gas alam "Tabel Tidak Tersedia". — [SKK Migas](https://www.skkmigas.go.id/); [satudata ESDM](https://satudata.esdm.go.id/); [geoportal ESDM](https://geoportal.esdm.go.id/); [BPS](https://www.bps.go.id/id/statistics-table/2/MTA5MiMy/produksi-minyak-bumi-dan-gas-alam.html)

### Inferences
- Rencana realistis: gunakan dataset internasional terbuka untuk model, lalu tulis di abstrak bahwa pendekatan dapat diterapkan pada data MDR setelah akses diperoleh; statistik HEESI dipakai hanya untuk konteks nasional.
- Jika tim ingin data MDR sungguhan sebelum tenggat, jalurnya adalah email helpdesk atau PPID, dan ini tidak bisa dijamin selesai dalam beberapa minggu.

### Gaps
- Isi Permen ESDM 7/2019 (klasifikasi data, masa kerahasiaan, keanggotaan, iuran) belum terverifikasi dari sumber primer pada penulisan awal; URL JDIH dan BPK yang dicoba salah/404. **[BELUM TERVERIFIKASI]**

---

## 8. Agregator dan katalog apa yang berguna untuk mencari data tambahan?

### Takeaway
`awesome-open-geoscience` masih aktif dan paling berguna; beberapa agregator lama mati atau memblokir bot.

### Cited Findings
- **awesome-open-geoscience (Software Underground):** bagian "Data Repositories" 20 entri: Athabasca, Digital Rocks Portal, GSQ, NOPIMS, Poseidon, SARIG, SEG Open Data Catalog, TerraNubis, UK NDR, Volve, Costa Model, Texas production (Zenodo), dll. — [awesome-open-geoscience](https://github.com/softwareunderground/awesome-open-geoscience)
- **SEG wiki Open data:** HTTP 403 untuk fetch otomatis (buka manual di browser). — [SEG wiki Open data](https://wiki.seg.org/wiki/Open_data)
- **OSDU open-test-data (Volve dan TNO):** GitLab Open Group diblokir proteksi bot Anubis ("Access Denied"). — [OSDU open-test-data](https://community.opengroup.org/osdu/platform/data-flow/data-loading/open-test-data)
- **dataunderground.org:** domain tidak resolve (ENOTFOUND); anggap mati. — [dataunderground.org](https://dataunderground.org/dataset)
- **Hugging Face:** pencarian "volve" 4 dataset; "well log" 5; "drilling" 17 (1 relevan). — [HF "volve"](https://huggingface.co/api/datasets?search=volve&limit=50); [HF "well log"](https://huggingface.co/api/datasets?search=well%20log&limit=50); [HF "drilling"](https://huggingface.co/api/datasets?search=drilling&limit=50)
- **GDR (OpenEI):** 1.384 hasil untuk "utah forge drilling data". — [GDR search](https://gdr.openei.org/search?q=utah+forge+drilling+data)
- **ThinkOnward:** arsip challenge. — [ThinkOnward](https://thinkonward.com/app/c/challenges)
- **Kaggle:** halaman dataset hanya mengembalikan judul; perlu dibuka manual. — [contoh Kaggle](https://www.kaggle.com/datasets/lamyalbert/volve-production-data)

### Gaps
- Zenodo API tidak stabil pada sesi ini; Mendeley Data tidak dicek.

---

## 9. Perbandingan, peringkat dan pasangan terbaik

Semua isi di bawah hanya merangkum fakta dari bagian 1-8 (tanpa klaim baru). Sel "tidak tertulis" berarti halaman sumber yang terbaca tidak menyebutnya. Huruf kesiapan A-D memakai skala di atas; huruf yang saya tentukan sendiri karena sumber tidak memberi peringkat ditandai "(inf.)". Penanda **[BELUM TERVERIFIKASI]** dari bagian asal tetap berlaku.

### 9.0 Tambahan verifikasi lanjutan (2026-12-06), menutup sebagian "Gaps"

**Bagian 2 (drilling), Zenodo dan Mendeley:**
- **DataDRILL (kick detection, simulator OTR):** DOI 10.5281/zenodo.12788366, versi 2, 20 Juli 2024, CC BY 4.0. Catatan: versi ini hanya berisi kode (`Data_Collection_Test_OTR.zip` 78,0 MB untuk pengumpul data simulator, `Python Codes for Data Analysis and Modelling.zip` 7,3 kB untuk PCA/PCR); halaman menyebut dataset berisi 28 variabel drilling dan >2.000 sampel, tetapi nama variabel/label belum dipublikasikan dan file CSV tidak terlihat di versi ini. Data bersumber dari simulator, bukan sumur riil. Kesiapan: **C** (data harus dibangkitkan ulang dari simulator atau dicek di versi 1). — [Zenodo 12788366](https://zenodo.org/records/12788366); versi lain: [Zenodo 12759014](https://zenodo.org/records/12759014)
- **Stuck pipe geothermal Indonesia:** record "Web-based geothermal drilling stuck pipe prediction using decision tree algorithm" (data rig geothermal Indonesia 2023, SMOTE, sliding window 5 menit) tampak sebagai deskripsi artikel; belum terbukti ada data yang dideposit. **[BELUM TERVERIFIKASI]** — [Zenodo 22822976](https://zenodo.org/records/22822976)
- **Idaho mud logs (ROP dan kurva drilling lain, LAS terstandarisasi):** ~185.610 baris, Parquet menurut ringkasan pencarian; lisensi dan sifat time-index belum dicek. **[BELUM TERVERIFIKASI]** — [Zenodo 24270904](https://zenodo.org/records/24270904)
- **Mendeley Data, "Offshore rig, drilling well, Brazil 2013":** DOI 10.17632/xn88z63ghs.2, CC BY 4.0, 181 sampel per jam dari 395 m pengeboran sumur pre-salt; halaman tidak mencantumkan file dan ukuran (bagian Files kosong) dan tidak ada daftar variabel formal. Terlalu kecil dan tanpa label untuk model utama. Kesiapan: **D (inf.)**. — [Mendeley xn88z63ghs](https://data.mendeley.com/datasets/xn88z63ghs/2)
- Kesimpulan: pencarian Zenodo dan Mendeley tetap tidak menemukan dataset stuck pipe/kick riil berlabel yang terbuka; klaim di Inferences bagian 2 tidak berubah.

**Bagian 7 (Indonesia), syarat akses MDR menurut sumber sekunder resmi ESDM:**
- Surat Edaran Kepala Pusdatin ESDM tertanggal 1 Juli 2020 (berita 8 Juli 2020) mendefinisikan kategori: Mandatory Member, Non-Mandatory Member (1 tahun), Data Processing Member (1 tahun, maksimum 5 tahun distribusi data olahan), dan **Non-Member**. Non-Member boleh memakai data setelah mengajukan permohonan ke Pusdatin ESDM dan menyetujui syaratnya, dan tidak boleh mengirim data ke luar Indonesia. Hanya data non-rahasia yang sudah melewati masa kerahasiaan yang dapat dipakai. Halaman tidak menyebut tarif, kelas data gratis/berbayar, kelayakan mahasiswa/peneliti, atau lama masa kerahasiaan. — [ESDM: Syarat dan Ketentuan Pemanfaatan Data Hulu Migas](https://www.esdm.go.id/id/berita-unit/direktorat-jenderal-minyak-dan-gas-bumi/ini-syarat-dan-ketentuan-pemanfaatan-data-hulu-migas-dalam-sistem-keanggotaan)
- Ringkasan hasil pencarian (belum dibuka satu per satu, **[BELUM TERVERIFIKASI]**): Permen ESDM 7/2019 mengubah data dari komoditas PNBP menjadi alat dorong eksplorasi; non-anggota hanya mendapat data umum; General Data dan Basic Data disebut gratis, sedangkan Processed/Interpretation Data lewat keanggotaan berbayar tahunan; satu artikel 2020 menyebut iuran US$35.000 untuk anggota non-wajib tanpa wilayah kerja di Indonesia (angka lama, cek ulang). — [migas.esdm.go.id: Permen Diteken](https://www.esdm.go.id/en/berita-unit/directorate-general-of-oil-and-gas/permen-diteken-akses-data-migas-kini-secara-online); [CNN Indonesia 2019](https://www.cnnindonesia.com/ekonomi/20190219153415-85-370723/demi-investasi-kementerian-esdm-bakal-gratiskan-data-migas)
- Implikasi untuk tenggat 5 Januari 2027: jalur Non-Member lewat permohonan ke Pusdatin ESDM ada secara prosedural, tetapi waktu proses tidak diketahui; tetap gunakan data internasional untuk model, dan sebut MDR sebagai rencana lanjutan.

**Belum tertutup:** halaman Kaggle (3W, Volve production, SEG facies; konten dirender JavaScript, perlu dibuka manual di browser), jalur Mendeley untuk ROP berlabel, teks lengkap Permen ESDM 7/2019 dari sumber primer.

### 9.1 Tabel perbandingan (semua dataset bagian 1-8)

| Dataset | Sub-area | Ukuran/format | Lisensi | Akses | Label | Tugas ML | Kesiapan |
|---|---|---|---|---|---|---|---|
| 1.1 Equinor Volve (induk) | Log, drilling, produksi | ~40.000 file; LAS/DLIS/WITSML dll. | Equinor Open Data Licence | Databricks Marketplace, perlu akun | Tidak ada label siap pakai | Sonic synthesis, VSH/PHIF/SW, ROP, forecasting | B+C (mentah); A (subset) |
| 1.2 HF `oskrgab/petrodb-raw-volve` | Log | ~16,3 GB; LAS, DLIS, PDF, TIF | Equinor Open Data Licence (+NLOD untuk wellbore register) | Unduh langsung | Tidak ada | Imputasi/sintesis log | A/C |
| 1.3 FORCE 2020 lithology | Log | 170,1 MB; LAS zip + XLSX; 118 sumur | CC BY 4.0 | Unduh langsung, DOI | Lithology (manual) | Klasifikasi litologi, imputasi log | A |
| 1.4 FORCE 2020 fault mapping | Seismik | Seismic cube (Google Drive); ukuran tidak tertulis | Tidak tertulis | Google Drive | Fault | Segmentasi fault | C |
| 1.5a SPWLA PDDA 2020 | Log | `Data3_1_2020.zip`; Volve, 2 sumur | CC BY-NC-SA (tertulis di repo) | GitHub | DTC, DTS | Sonic log synthesis | A |
| 1.5b SPWLA PDDA 2021 | Log | `data.zip`; ~10 sumur Volve | CC BY-NC-SA | GitHub | VSH, PHIF, SW | Regresi properti reservoir | A |
| 1.5c SPWLA PDDA 2023 | Log | 9 sumur train + 3 test; format tidak tertulis | Tidak tertera | GitHub | Depth shift | Depth matching | A (inf.) |
| 1.5d SPWLA PDDA 2022 / 2024 | Log | 2022: 404; 2024: detail tidak terbaca | Tidak diketahui | 2022 mati | Tidak diketahui | Tidak diketahui | D (inf.) |
| 1.6 SEG 2016 Facies | Log | CSV; jumlah sampel tidak tertulis | Data tidak berlisensi terbuka; kode Apache-2.0 | GitHub | Facies | Klasifikasi facies | A (lisensi lemah) |
| 1.7 KGS LAS + tops + produksi lease | Log, produksi | ~28.900 LAS, ~9 GB | Disclaimer, tanpa lisensi formal | Unduh langsung | Tidak ada facies | Imputasi log, top picking | A/C |
| 1.8 Athabasca Oil Sands (AGS SPE 006) | Log | 2.193 sumur, ASCII, zip | Tidak tertulis | Unduh langsung | Lithology, porositas, Vshale, Sw | Top picking, litofacies | A/C |
| 1.9 GEOLINK | Log | Jumlah sumur tidak tertulis; Google Drive | CC-BY-SA-4.0 | Google Drive | Lithology | Klasifikasi litologi | A |
| 1.10 HF log lain (Nothern_Light, well_log_data, WellLogBench) | Log | Tidak tertulis | apache-2.0 / tanpa deskripsi / cc-by-4.0 | Unduh langsung | WellLogBench: QA teks | Rendah untuk kurva numerik | A (nilai rendah) |
| 2.1 Volve drilling + turunan (Tunkiel ROP, MLGeo, HF DDR) | Drilling | WITSML mentah; CSV GitHub; HF DDR ~1,76k baris Parquet | MLGeo MIT; HF DDR CC BY 4.0; host Tunkiel tidak terverifikasi (403) | Campuran | DDR teks (aktivitas) | ROP, klasifikasi aktivitas/NPT (NLP) | C / A |
| 2.2 FORGE 16A(78)-32 | Drilling | 15 file, 2,57 GB; CSV 1 s dan 10 s | CC BY 4.0 | Unduh, DOI | Tidak ada label eksplisit | ROP, MSE | A |
| 2.3 FORGE 58-32 student competition | Drilling | 1,24 MB (processed) / 603,4 MB (raw 1 Hz) | CC BY 4.0 | Unduh, DOI | ROP sebagai target | Prediksi ROP | A |
| 2.4 FORGE MU-ESW1 58-32 | Drilling + log | 11 file, 2,24 GB | CC BY 4.0 | Unduh, DOI | Tidak ada | Kopling log-ROP | A |
| 2.5 FORGE sumur lain (16B, Sanvean, 56-32, 78B-32, 68-32/78-32) | Drilling | 171 MB-9,48 GB per submission | CC BY 4.0 (portal FORGE) | Unduh; satu ZIP berpassword | Tidak ada | ROP lintas sumur, deteksi dysfunction | A |
| 2.6 Petrobras 3W v2.0.0 | Produksi/surveillance | 1,74 GB Parquet; 42 sumur riil; 27 variabel | Data CC BY 4.0; kode Apache 2.0 | GitHub | 10 kelas event | Deteksi anomali, klasifikasi | A |
| 2.7 NORCE OpenLab | Drilling (sintetis) | Simulator web | Lisensi non-exclusive; sitasi wajib | "Try for free" | Dibangkitkan sendiri | Skenario kick/loss sintetis | B |
| 2.8 HF "drilling" (Anticloud dll.) | Drilling | Tidak tertulis | Tidak tertulis | Unduh langsung | Tidak ada | Tidak relevan | D (inf.) |
| 3.1 Volve production (Kaggle/MLGeo mirror) | Produksi | Spreadsheet; ukuran tidak terbaca | Kaggle tidak terbaca; sumber Equinor | Mirror langsung / resmi via Databricks | Tidak ada | Forecasting per sumur | A (mirror) / B |
| 3.2 Sodir FactPages | Produksi | CSV/XLSX/XML; bulanan per lapangan 1979-Sep 2026 | NLOD | Unduh langsung | Tidak ada | Decline curve, forecasting | A |
| 3.3 Brasil ANP per sumur | Produksi | ZIP tahunan/bulanan | Tidak tertulis | Unduh langsung | Tidak ada | Forecasting per sumur | A/C |
| 3.4 North Dakota | Produksi | Tidak terverifikasi | Tidak terverifikasi | Server menolak koneksi | - | - | D |
| 3.5 Texas RRC (+ ringkasan Zenodo) | Produksi | Dump besar CSV/EBCDIC; Zenodo 117,4 kB | RRC tidak tertulis; Zenodo CC BY-NC 4.0 | Gratis | Tidak ada | Forecasting level lease | C / A (terlalu agregat) |
| 3.6 BOEM/BSEE GoM | Produksi, drilling | ASCII zip | Tidak dinyatakan | Unduh | Tidak ada | Forecasting; WAR untuk NPT | A/C |
| 3.7 Petrinex | Produksi | CSV; rentang tidak tertulis | Tidak tertulis | Unduh | Tidak ada | Forecasting | A/C |
| 3.8 NLOG, OCC, NM OCD | Produksi, sumur | Tidak tertulis | Tidak tertulis | Beragam | Tidak ada | Pelengkap | C (inf.) |
| 3.9 PA, CO, AK, MX, CO-ANH, AR | Produksi | - | - | Tidak terjangkau | - | - | D |
| 3.10 SPE Data Repository | Produksi | Daftar tidak terlihat | Wajib sitasi format SPE | Login situs, tanpa keanggotaan | Tidak diketahui | Tidak diketahui | B |
| 4.1 SPE10 Model 2 | Reservoir model | 60x220x85; 18,5 MB | Tidak eksplisit | Unduh | Sintetis | Surrogate, upscaling | A (inf.) |
| 4.2 UNISIM I-IV | Reservoir model | Deck simulasi | ODbL 1.0 / DbCL 1.0 | "Freely accessible" | Sintetis | Surrogate, optimasi | A (inf.) |
| 4.3 OPM opm-data (Norne, SPE1-10) | Reservoir model | Deck | ODbL / DbCL | GitHub | Sintetis | Surrogate | A (inf.) |
| 4.4 Egg Model | Reservoir model | ~49,3 MB; 101 realisasi | 4TU General Terms of Use | Unduh, DOI | Sintetis | Optimasi, history matching | A (inf.) |
| 4.5 COSTA | Reservoir model | ~8,01 GB ZIP | CC BY | Unduh, DOI | Sintetis | UQ, history matching | C (inf.) |
| 4.6 Drogon | Reservoir model | Setup FMU | CC-BY-SA-4.0 (data), GPL-3.0 (kode) | GitHub | Sintetis | Workflow FMU | C (inf.) |
| 4.7 OLYMPUS (ISAPP) | Reservoir model | Tidak tertulis | Tidak tertulis | Mekanisme belum terverifikasi | Sintetis | Optimasi pengembangan lapangan | D (inf.) |
| 4.8 Brugge (TNO) | Reservoir model | - | - | Landing page tidak ditemukan | - | - | D (inf.) |
| 5.1 F3 Demo 2023 (TerraNubis) | Seismik | 7,6 GB (4,5 GB unduhan) | CC BY-SA 3.0 | Unduh | Horizon | Interpretasi seismik | C |
| 5.2 F3 Facies Benchmark | Seismik + log | 2,1 GB; 26 well log | MIT | Zenodo, DOI | Facies 3D | Segmentasi facies | A (inf.) |
| 5.3 Penobscot | Seismik | 12,4 GB | CC BY-SA 3.0 | Unduh | Tidak tertulis | Interpretasi seismik | C |
| 5.4 Poseidon 3D | Seismik | 22,1 GB | "Creative Commons 3.0" | Unduh | Tidak tertulis | Interpretasi seismik | C |
| 5.5 TerraNubis lain, FORGE 58-32 core, ThinkOnward | Seismik/core | Tidak tertulis | Tidak tertulis | Beragam | Beragam | Pendukung | C (inf.) |
| 5.6 SEG wiki, SEAM, Digital Rocks, Teapot Dome, Parihaka | Seismik/core | - | - | Tidak terjangkau | - | - | D |
| 6.1 UK NSTA NDR / Open Data | Regulator | Per Project ID | NDR User Agreement | Registrasi + Company ID | Tidak ada | Pelengkap | B |
| 6.2 NOPIMS (Australia) | Regulator | Tidak tertulis | Tidak tertulis | Via portal / email GA | Tidak ada | Pelengkap | B (inf.) |
| 6.3 NZPAM Data Pack 2025 | Regulator | 728 sumur LAS; Azure | NZ$350 per order | Berbayar | Tidak ada | Pelengkap | D (inf.) |
| 6.4 MRCSP EDX, MSEEL, GEUS, GSQ, DISKOS | Regulator | - | - | Login / mati / 404 / 403 | - | - | D |
| 7.1 Indonesia MDR | Regulator ID | 172.027 digital well log (record) | Terms tidak terbaca | "Log In Portal"; syarat tidak jelas | Tidak ada | Tidak ada jalur terverifikasi | D (inf.) |
| 7.2 HEESI | Statistik ID | Edisi 2010-2025 | Tidak tertulis | Unduh | Tidak ada | Konteks nasional saja | A (konteks) |
| 8 Agregator (awesome-open-geoscience, HF, GDR, ThinkOnward, Kaggle) | Katalog | - | - | Beragam | - | Alat pencarian, bukan dataset | n/a |

### 9.2 Peringkat 10 besar untuk proyek ML mahasiswa 4 minggu

Konteks: hari ini 2026-12-06, abstrak harus terkirim sebelum 2027-01-05 23:59 WIB, jadi sekitar empat minggu kerja. Catatan konsistensi: Inferences di bagian 1 dan 2 menulis "proyek 6 minggu"; dengan tenggat sebenarnya, anggaran waktu yang dipakai peringkat ini adalah 4 minggu, jadi beban parsing menjadi faktor utama.

1. **FORCE 2020 lithology** (1.3): CC BY 4.0, DOI, 170 MB, 118 sumur berlabel, dan ada skor leaderboard untuk pembanding.
2. **SPWLA PDDA 2021** (1.5b): target VSH/PHIF/SW sudah ada, baseline pemenang RMSE 0,0525, jalur tercepat ke preliminary result; sebut klausul NC-SA.
3. **Utah FORGE 58-32 student competition** (2.3): file processed 1,24 MB dengan ROP, WOB, pump pressure; model ROP bisa jalan dalam hitungan hari; CC BY 4.0 dan DOI.
4. **Utah FORGE 16A(78)-32** (2.2): CC BY 4.0, DOI, CSV 10 detik (113 MB) untuk uji generalisasi lintas sumur.
5. **Petrobras 3W v2.0.0** (2.6): CC BY 4.0, Parquet 1,74 GB, 10 kelas event, QGL dan choke relevan untuk surveillance gas lift.
6. **Sodir FactPages** (3.2): NLOD, CSV langsung, deret bulanan 1979-2026 untuk forecasting; keterbatasan: level lapangan.
7. **Volve (sumber: landing Equinor; data kerja lewat mirror)** (1.1/3.1): satu-satunya produksi harian per sumur dengan tekanan/choke; akses resmi butuh akun Databricks dan lisensi mirror Kaggle tidak terbaca.
8. **Utah FORGE MU-ESW1 58-32** (2.4): satu sumur dengan drilling per 1 ft dan log wireline lengkap, CC BY 4.0, DOI; 2,24 GB.
9. **Brasil ANP per sumur** (3.3): data per sumur bulanan sejak 2005 untuk uji skala; kelemahan: lisensi tidak tertulis dan penamaan file tidak konsisten.
10. **HF `bengsoon/volve_daily_drilling_report`** (2.1): CC BY 4.0, Parquet kecil (~1,76k baris), cocok untuk komponen NLP klasifikasi aktivitas/NPT.

Tidak masuk 10 besar dan alasannya: KGS dan Athabasca (QC berat, tanpa label facies/lisensi), SEG 2016 (data tidak berlisensi terbuka), Volve mentah (akun + parsing), seluruh benchmark reservoir (sintetis, di luar tiga contoh Chamber 1), MDR (tidak ada jalur akses terverifikasi).

### 9.3 Pasangan terbaik per sub-area

- **Well logs: FORCE 2020 + SPWLA PDDA 2021.** FORCE memberi klasifikasi litologi multi-kelas berlisensi jelas dengan indikasi distribution shift antar-sumur (shake-up leaderboard); SPWLA 2021 memberi regresi VSH/PHIF/SW dengan baseline RMSE 0,0525. Keduanya kategori A, kecil, dan berasal dari Laut Utara/Norwegia, sehingga satu pipeline preprocessing dapat dipakai bersama. Risiko: SPWLA berlisensi NC-SA, dan data FORCE hanya "lightly cleaned".
- **Drilling: Utah FORGE 58-32 student competition + 16A(78)-32.** Latih dan iterasi cepat pada file processed 1,24 MB, lalu uji transfer ke CSV 10 detik sumur 16A. Keduanya CC BY 4.0 dengan DOI di GDR. Risiko yang harus ditulis di abstrak: litologi granit geothermal, bukan migas; nama channel harus dicek dari header CSV.
- **Produksi: Volve production + Sodir FactPages.** Volve memberi sinyal operasi per sumur (tekanan/choke) untuk model per sumur; FactPages (NLOD, CSV) memberi deret panjang untuk membuktikan generalisasi. Risiko: Volve resmi butuh Databricks dan lisensi mirror Kaggle belum terbaca; FactPages hanya agregat lapangan tanpa tekanan/choke. Cadangan: ANP per sumur.

### 9.4 Daftar referensi APA 7 (top-10, siap tempel)

Semua entri diambil dari bagian sitasi 1-8. Entri bertanda (*) tidak lengkap karena file tidak memuat datanya; lengkapi sebelum pengiriman.

- Agência Nacional do Petróleo, Gás Natural e Biocombustíveis. (2026). *Produção de petróleo e gás natural por poço* [Data set]. https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco
- Bormann, P., Aursand, P., Dilib, F., Manral, S., & Dischington, P. (2020). *FORCE 2020 well well log and lithofacies dataset for machine learning competition* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.4351156
- Equinor. (2018). *Volve field data set* [Data set]. Equinor ASA. https://www.equinor.com/energy/volve-data-sharing
- Fu, L., Yu, Y., Xu, C., Ashby, M., McDonald, A., Pan, W., et al. (2024). Well-log-based reservoir property estimation with machine learning: A contest summary. *Petrophysics, 65*(1), 108-127. https://doi.org/10.30632/PJV65N1-2024a6
- McLennan, J., Nash, G., Moore, J., Skowron, G., & Woolsey, S. (2021). *Utah FORGE: Well 16A(78)-32 drilling data* [Data set]. Geothermal Data Repository. https://doi.org/10.15121/1776602
- Nash, G., & Moore, J. (2018). *Utah FORGE: Logs and data from deep well 58-32 (MU-ESW1)* [Data set]. Geothermal Data Repository. https://doi.org/10.15121/1452735
- Norwegian Offshore Directorate. (2026). *FactPages: Field production, monthly* [Data set]. https://factpages.sodir.no/en/field/TableView/Production/Saleable/Monthly
- Podgorney, R., McLennan, J., & Moore, J. (2018). *Utah FORGE: Drilling data for student competition* [Data set]. Geothermal Data Repository. https://doi.org/10.15121/1495411
- (*) Vargas, et al. (2026). *3W Dataset 2.0.0*. *Scientific Data, 13*, 949. https://doi.org/10.1038/s41597-026-07225-z (daftar penulis lengkap ada di https://github.com/petrobras/3W/blob/main/CITATION.md; file ini hanya mencatat "Vargas et al."; untuk makalah pertama: Vargas et al. (2019), *Journal of Petroleum Science and Engineering, 181*, https://doi.org/10.1016/j.petrol.2019.106223)
- (*) bengsoon. (n.d.). *volve_daily_drilling_report* [Data set]. Hugging Face. https://huggingface.co/datasets/bengsoon/volve_daily_drilling_report (nama penulis asli dan tahun tidak tertera di file; ambil dari dataset card)
