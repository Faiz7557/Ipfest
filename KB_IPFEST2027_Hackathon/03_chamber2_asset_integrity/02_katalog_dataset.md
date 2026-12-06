# Katalog Dataset Terbuka untuk ML Asset Integrity, Automated Inspection & Safety (Chamber 2, IPFEST 2027)

> Status dokumen: DALAM PENGERJAAN (checkpoint). Akses diperiksa 6-7 Desember 2026.
> Konvensi status verifikasi per entri:
> - **[V-LP]** = landing page / API metadata resmi berhasil dibuka dan dibaca pada sesi ini.
> - **[V-2nd]** = hanya terverifikasi lewat sumber sekunder (paper, mirror, hasil indeks pencarian); landing page utama gagal dibuka otomatis.
> - **[TV]** = tidak terverifikasi pada sesi ini (ditulis dari pengetahuan umum peneliti; WAJIB dicek ulang sebelum dikutip).
> Tidak ada file dataset yang diunduh; ukuran file diambil dari dokumentasi/metadata.
> Catatan metode: kuota WebSearch habis di tengah sesi, sehingga penemuan dataset "di luar daftar" terutama memakai API katalog resmi repositori (UCI, Kaggle, Zenodo) dan URL yang sudah dikenal.

## 1. Data sumur dan artificial lift (Petrobras 3W, ESP, rod pump, gas lift)

### Takeaway
Petrobras 3W adalah satu-satunya dataset publik berskala besar, berlabel ahli, dan benar-benar berasal dari sumur offshore nyata untuk deteksi undesirable events; versi 2.0.0 (CC BY 4.0, Parquet) siap dipakai hari ini. Untuk ESP hanya ada ESPset (spektrum vibrasi 6.032 sinyal, CC BY 4.0); untuk rod pump dynamometer card dan run-life ESP tidak ditemukan dataset terbuka yang bisa diverifikasi.

### Cited Findings

#### 1.1 Petrobras 3W Dataset (v2.0.0) dan 3W Toolkit — [V-LP]
- **Pemilik/penerbit:** Petróleo Brasileiro S.A. (Petrobras) — [GitHub petrobras/3W](https://github.com/petrobras/3W)
- **URL landing:** https://github.com/petrobras/3W ; **unduh:** folder `dataset/` di repo yang sama (file Parquet per instance, subfolder `0`-`9` = label) — [3W_DATASET_STRUCTURE.md](https://raw.githubusercontent.com/petrobras/3W/main/3W_DATASET_STRUCTURE.md). Salinan Figshare: DOI 10.6084/m9.figshare.29205836.v1 menurut data paper — [arXiv 2507.01048 (HTML)](https://arxiv.org/html/2507.01048v1) (halaman Figshare sendiri belum dibuka: [V-2nd]).
- **DOI:** dataset 10.6084/m9.figshare.29205836.v1; data paper v2: 10.1038/s41597-026-07225-z (Sci Data 13, 949, 2026); data paper v1: 10.1016/j.petrol.2019.106223 — [CITATION.md](https://raw.githubusercontent.com/petrobras/3W/main/CITATION.md)
- **Lisensi:** data CC BY 4.0; kode (3W Toolkit) Apache 2.0 — [GitHub petrobras/3W](https://github.com/petrobras/3W)
- **Akses:** `git clone` / unduh langsung, tanpa registrasi. Versi dataset dan toolkit dinomori terpisah (`dataset/dataset.ini`, `pyproject.toml`) — [GitHub petrobras/3W](https://github.com/petrobras/3W)
- **Versi yang aktif:** `dataset.ini` menyatakan versi 2.0.0 — [dataset.ini](https://raw.githubusercontent.com/petrobras/3W/main/dataset/dataset.ini)
- **Isi (v2.0.0):** 2.228 instance (1.119 real, 1.089 simulated, 20 hand-drawn); 42 sumur nyata; 27 variabel per instance; sampling 1 Hz; instance real mencakup pertengahan 2011 s.d. pertengahan 2023; total 76.587.318 observasi — [arXiv 2507.01048 (HTML)](https://arxiv.org/html/2507.01048v1)
- **Kelas dan keseimbangan (jumlah instance):** 0 Normal 594; 1 Abrupt Increase of BSW 128; 2 Spurious Closure of DHSV 38; 3 Severe Slugging 106; 4 Flow Instability 343; 5 Rapid Productivity Loss 450; 6 Quick Restriction in PCK 221; 7 Scaling in PCK 46; 8 Hydrate in Production Line 95; 9 Hydrate in Service Line 207 — [arXiv 2507.01048 (HTML)](https://arxiv.org/html/2507.01048v1)
- **Variabel:** tekanan (P-PDG, P-TPT, P-MON-CKP, P-JUS-CKP, P-ANULAR, dst., Pa), temperatur (T-PDG, T-TPT, T-MON-CKP, T-JUS-CKP, °C), laju alir QGL (gas lift) dan QBS (m³/s), bukaan choke ABER-CKP/ABER-CKGL (%), status katup ESTADO-DHSV/M1/M2/W1/W2/XO/PXO/SDV-P/SDV-GL (0/0.5/1), plus kolom `class` (label per observasi, termasuk fase transient dengan offset 100) dan `state` (status operasi sumur) — [dataset.ini](https://raw.githubusercontent.com/petrobras/3W/main/dataset/dataset.ini)
- **Format/ukuran:** Apache Parquet (pyarrow, kompresi brotli), semua variabel `Float64`, label `Int64` — [3W_DATASET_STRUCTURE.md](https://raw.githubusercontent.com/petrobras/3W/main/3W_DATASET_STRUCTURE.md). Ukuran total di disk tidak dinyatakan di dokumentasi yang dibaca (gap).
- **Jenis data:** campuran real field (sumur offshore Petrobras), simulasi, dan hand-drawn oleh ahli — [arXiv 2507.01048 (HTML)](https://arxiv.org/html/2507.01048v1)
- **Tugas ML:** multiclass/binary fault classification, early detection fase transient, anomaly detection (one-class dari kelas 0), transfer sim-to-real.
- **Masalah kualitas:** 65,90% variabel "missing" (41.109 dari 62.384 pasangan instance-variabel), 9,77% frozen variables, 5,26% observasi tanpa label; artefak ini sengaja tidak dibersihkan; hasil antar-versi harus dibandingkan hati-hati — [arXiv 2507.01048 (HTML)](https://arxiv.org/html/2507.01048v1)
- **Paper/benchmark:** Vargas et al. (2019) JPSE; Vargas et al. (2026) Sci Data; daftar sitasi komunitas di `LISTS_OF_CITATIONS.md` repo — [CITATION.md](https://raw.githubusercontent.com/petrobras/3W/main/CITATION.md)
- **Sitasi APA (saran):** Vargas, R. E. V., de Melo Junior, A. J., de Campos Lima, C. B., et al. (2026). 3W Dataset 2.0.0: A realistic and public dataset with rare undesirable real events in oil wells. *Scientific Data, 13*, 949. https://doi.org/10.1038/s41597-026-07225-z ; Petróleo Brasileiro S.A. (2026). *The 3W Project* [Dataset and toolkit]. GitHub. https://github.com/petrobras/3W
- **Kesiapan:** SIAP DIPAKAI HARI INI (perlu preprocessing sedang: missing/frozen variables, windowing).

#### 1.2 3W Dataset v1 (salinan UCI) — [V-LP via API UCI]
- **Penerbit:** UCI Machine Learning Repository, id 540; DOI 10.24432/C54W4M; 1.984 instance, 8 variabel (tekanan, temperatur, gas lift flow), tiap instance satu CSV; record terakhir diperbarui 15 Agustus 2019; file sebenarnya di GitHub `ricardovvargas/3w_dataset` — [UCI API id 540](https://archive.ics.uci.edu/api/dataset?id=540)
- **URL landing:** https://archive.ics.uci.edu/dataset/540/3w+dataset (halaman HTML mengembalikan HTTP 403 untuk fetch otomatis pada 6 Des 2026; API metadata `archive.ics.uci.edu/api/dataset?id=540` terbuka).
- **Catatan:** URL lama `.../dataset/1088/...` salah (API: "Dataset with ID 1088 not found") — [UCI API id 1088](https://archive.ics.uci.edu/api/dataset?id=1088)
- **Kesiapan:** siap pakai, tetapi usang; gunakan v2.0.0 kecuali ingin membandingkan dengan literatur 2019-2024.

#### 1.3 ESPset (vibrasi Electrical Submersible Pump) — [V-LP]
- **Pemilik:** Universidade Federal do Espírito Santo (NINFA-UFES), didanai Petrobras; kontributor Pellegrini, Varejão, Rodrigues, Mello, Silva — [Mendeley Data m268jsw339 v3](https://data.mendeley.com/datasets/m268jsw339/3)
- **URL:** https://data.mendeley.com/datasets/m268jsw339/3 ; kode: https://github.com/NINFA-UFES/ESPset ; **DOI:** 10.17632/m268jsw339.3 (v3, 16 September 2025); **Lisensi:** CC BY 4.0 — [Mendeley Data m268jsw339 v3](https://data.mendeley.com/datasets/m268jsw339/3)
- **Isi:** 6.032 sinyal vibrasi; `spectrum.csv` (6.032 baris x 12.103 kolom amplitudo spektrum dalam inch/s, dinormalisasi sehingga posisi ke-3003 = harmonik 1x) dan `features.csv` (esp_id, label, median(8,13), median(98,102), a, b, peak1x, peak2x, rms(98,102)) — [Mendeley Data m268jsw339 v3](https://data.mendeley.com/datasets/m268jsw339/3)
- **Label:** normal, faulty sensor, misalignment, rubbing, unbalance, dari 11 sistem ESP; class imbalance signifikan (rincian per kelas tidak tampil di landing page) — [V-2nd] ringkasan indeks pencarian atas [Mendeley Data m268jsw339](https://data.mendeley.com/datasets/m268jsw339)
- **Jenis data:** real (uji vibrasi ESP untuk offshore), tetapi hanya spektrum yang sudah diproses dan dinormalisasi, bukan raw signal — [Mendeley Data m268jsw339](https://data.mendeley.com/datasets/m268jsw339)
- **Tugas ML:** multiclass fault diagnosis vibrasi; evaluasi group-wise per `esp_id`.
- **Masalah kualitas:** similarity bias antar sinyal dari ESP yang sama; F-measure model terbaik turun dari 0,887 ke 0,733 saat bias dihilangkan (wajib split per esp_id) — [V-2nd] ringkasan indeks pencarian atas [Mendeley Data m268jsw339](https://data.mendeley.com/datasets/m268jsw339)
- **Sitasi APA (saran):** Pellegrini, M., Varejão, F., Rodrigues, A., Mello, L. H. S., & Silva, L. (2025). *ESPset* (Version 3) [Dataset]. Mendeley Data. https://doi.org/10.17632/m268jsw339.3
- **Kesiapan:** SIAP DIPAKAI HARI INI (tabular, kecil).

#### 1.4 Rod pump dynamometer card, ESP run-life, gas lift
- Pencarian katalog Kaggle untuk "dynamometer card" dan "electrical submersible pump" mengembalikan daftar kosong pada 6 Des 2026 — [Kaggle API search dynamometer card](https://www.kaggle.com/api/v1/datasets/list?search=dynamometer+card); [Kaggle API search ESP](https://www.kaggle.com/api/v1/datasets/list?search=electrical+submersible+pump)
- Satu-satunya petunjuk historis: Sandia Downhole Dynamometer Database (DDDB), disebut di paper Southwest Petroleum Short Course; tidak ada tautan unduh, lisensi, atau konfirmasi masih di-host — [V-2nd] [SWPSC paper 1303](https://www.swpshortcourse.org/ppdl/1303)
- Data gas lift: tidak ada dataset khusus; 3W memuat variabel gas lift (QGL, P-MON-CKGL, P-JUS-CKGL, ABER-CKGL, ESTADO-SDV-GL) — [dataset.ini](https://raw.githubusercontent.com/petrobras/3W/main/dataset/dataset.ini)

### Inferences
- Untuk abstrak 6 minggu, 3W v2.0.0 adalah pilihan utama: real, berlabel ahli, lisensi jelas (CC BY 4.0), DOI ada, dan toolkit resmi menurunkan biaya preprocessing.
- ESPset cocok sebagai dataset kedua (komponen rotating equipment di sumur) tetapi skalanya kecil dan hanya spektrum; klaim hasil harus memakai split per ESP.

### Gaps
- Tidak ditemukan dataset terbuka ESP run-life/failure (teardown/DIFA), dataset SPE datathon ESP, maupun dynamometer card berlabel yang dapat diverifikasi; kuota pencarian web habis sehingga pencarian lanjutan terbatas.
- Halaman Nature (Sci Data) me-redirect ke login IdP untuk fetch otomatis; angka diambil dari versi arXiv.

## 2. Predictive maintenance rotating equipment dan umum

### Takeaway
Tersedia banyak dataset analog non-migas yang siap pakai (MetroPT compressor, hydraulic rig UCI, C-MAPSS, bearing sets); yang paling dekat dengan peralatan migas adalah MetroPT (air compressor nyata, CC BY 4.0), UCI hydraulic systems (pompa/valve/accumulator rig), dan Kaggle pump_sensor_data (pompa air nyata, lisensi "Unknown").

### Cited Findings

#### 2.1 NASA PCoE Data Repository (mirror PHM Society) — [V-LP mirror]
- Halaman NASA asli `nasa.gov/.../pcoe-data-set-repository/` gagal dibuka (socket hang up) pada 6 Des 2026; mirror resmi PHM Society terbuka dan memuat tautan unduh S3 — [PHM Society NASA mirror](https://data.phmsociety.org/nasa/)
- Isi yang relevan: #4 Bearing (IMS, University of Cincinnati) `https://phm-datasets.s3.amazonaws.com/NASA/4.+Bearings.zip`; #6 Turbofan Engine Degradation Simulation (C-MAPSS, 4 subset); #7 PHM08 Challenge; #10 FEMTO Bearing (PRONOSTIA); #17 Turbofan Engine Degradation Simulation-2 (N-CMAPSS); #3 Milling; #5 dan #11 Battery — [PHM Society NASA mirror](https://data.phmsociety.org/nasa/)
- Ketentuan: tidak ada lisensi eksplisit; publikasi diminta mengakui repositori dan donor data; "Users employ the data at their own risk." — [PHM Society NASA mirror](https://data.phmsociety.org/nasa/)
- Jenis: C-MAPSS/N-CMAPSS = simulasi; IMS dan FEMTO = lab rig run-to-failure. Tugas: RUL regression, health index, anomaly detection.
- Sitasi APA (saran, C-MAPSS): Saxena, A., & Goebel, K. (2008). *Turbofan engine degradation simulation data set* [Dataset]. NASA Prognostics Data Repository. https://data.phmsociety.org/nasa/ (rincian sitasi asli per dataset ada di halaman tersebut; teks persisnya [TV]).
- Kesiapan: SIAP DIPAKAI HARI INI.

#### 2.2 CWRU Bearing Data Center — [V-LP]
- Case Western Reserve University; motor Reliance Electric 2 hp; fault seeded dengan EDM diameter 0,007 s.d. 0,040 inch pada inner raceway, ball, outer raceway; beban 0-3 hp, 1797-1720 RPM; lisensi dan sampling rate tidak dinyatakan di landing page — [CWRU Bearing Data Center](https://engineering.case.edu/bearingdatacenter)
- Sampling 12 kHz dan 48 kHz, format MATLAB .mat: [TV].
- Jenis: lab rig, seeded faults (bukan run-to-failure). Tugas: fault classification. Masalah: sangat jenuh di literatur, mudah (akurasi mendekati 100%), risiko data leakage saat split acak [TV].
- Sitasi APA (saran): Case Western Reserve University. (n.d.). *Bearing data center* [Dataset]. https://engineering.case.edu/bearingdatacenter
- Kesiapan: SIAP DIPAKAI HARI INI.

#### 2.3 XJTU-SY Bearing Datasets — [V-LP]
- Xi'an Jiaotong University dan Changxing Sumyoung Technology; 15 rolling element bearings, run-to-failure dari accelerated degradation; unduh via Google Drive, Dropbox, MediaFire, MEGA, Baidu; tanpa lisensi formal ("publicly available and anyone can use them to validate prognostics algorithms"); sitasi wajib Wang, Lei, Li, & Li (2020), IEEE Trans. Reliability 69(1), 401-412, DOI 10.1109/TR.2018.2882682 — [GitHub XJTU-SY](https://github.com/WangBiaoXJTU/xjtu-sy-bearing-datasets)
- Jenis: lab rig. Tugas: RUL. Kesiapan: SIAP DIPAKAI HARI INI (tautan cloud pihak ketiga belum diuji).

#### 2.4 Paderborn University Bearing Dataset — [TV, tautan gagal]
- `https://mb.uni-paderborn.de/en/kat/main-research/datacenter/bearing-datacenter/data-sets-and-download` menolak koneksi (ECONNREFUSED) pada 6 Des 2026; isi (32 bearing, motor current + vibrasi, CC BY-NC) belum dapat diverifikasi.

#### 2.5 MAFAULDA Machinery Fault Database — [TV, tautan gagal]
- `https://www02.smt.ufrj.br/~offshore/mfs/page_01.html` menolak koneksi (ECONNREFUSED) pada 6 Des 2026; isi (1.951 sekuens, SpectraQuest MFS, 50 kHz) belum dapat diverifikasi. Mirror Kaggle belum dicek.

#### 2.6 MetroPT (air compressor / Air Production Unit kereta metro) — [V-LP]
- **Zenodo:** "MetroPT: A Benchmark dataset for predictive maintenance", Veloso, Gama, Ribeiro, & Pereira; DOI 10.5281/zenodo.6854240 (concept DOI 10.5281/zenodo.6854239); terbit 18 Juli 2022; CC BY 4.0; open access; data paper DOI 10.1038/s41597-022-01877-3 — [Zenodo API record 6854240](https://zenodo.org/api/records/6854240)
- Isi: sinyal analog (pressure, temperature, motor current), digital (control, discrete), dan GPS dari operator metro Porto, dikumpulkan 2022 — [Zenodo API record 6854240](https://zenodo.org/api/records/6854240)
- **UCI MetroPT-3:** id 791, DOI 10.24432/C5VW3R; 1.516.948 instance, 15 fitur; Februari-Agustus 2020; tanpa label per baris, tetapi laporan perusahaan mencatat 4 kejadian air leak (18 Apr, 29-30 Mei, 5-7 Jun, 15 Jul 2020); metadata tidak konsisten soal sampling (1 Hz vs 0,1 Hz); paper Davari et al. (2021), IEEE DSAA — [UCI API id 791](https://archive.ics.uci.edu/api/dataset?id=791)
- Jenis: real field (kompresor nyata). Tugas: anomaly detection, failure prediction, RUL. Masalah: hanya 4 failure, label harus dibuat dari jendela waktu laporan.
- Sitasi APA (saran): Veloso, B., Gama, J., Ribeiro, R., & Pereira, P. (2022). *MetroPT: A benchmark dataset for predictive maintenance* [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.6854240
- Kesiapan: SIAP DIPAKAI HARI INI.

#### 2.7 Kaggle pump_sensor_data — [V-LP]
- Pemilik akun "UnknownClass"; `sensor.csv` 124,06 MB; 52 sensor mentah + timestamp + `machine_status`; pompa air nyata dengan 7 system failure dalam setahun; lisensi "Unknown"; terakhir diperbarui 4 Maret 2019 — [Kaggle pump-sensor-data](https://www.kaggle.com/datasets/nphantawee/pump-sensor-data); [Kaggle API](https://www.kaggle.com/api/v1/datasets/view/nphantawee/pump-sensor-data)
- Jumlah baris sekitar 220 ribu, sampling per menit, label NORMAL/BROKEN/RECOVERING: [TV].
- Masalah: provenance anonim, nama sensor tidak bermakna, lisensi tidak jelas (berisiko untuk sitasi formal), hanya 7 kejadian BROKEN.
- Kesiapan: siap pakai secara teknis (butuh akun Kaggle), lisensi tidak jelas.

#### 2.8 Microsoft Azure Predictive Maintenance (Kaggle mirror) — [V-LP via API]
- Pengunggah "arnab"; 80,4 MB; lisensi "Unknown"; diperbarui 15 Okt 2020; data sintetis: telemetry (voltage, rotation, pressure, vibration) 100 mesin tahun 2015 + tabel errors, maintenance, failures, machines — [Kaggle API](https://www.kaggle.com/api/v1/datasets/view/arnabbiswas1/microsoft-azure-predictive-maintenance)
- Jenis: simulated. Tugas: failure prediction multi-komponen dengan maintenance log. Kesiapan: siap pakai (akun Kaggle), lisensi tidak jelas.

#### 2.9 AI4I 2020 Predictive Maintenance Dataset — [V-LP via API UCI]
- UCI id 601; DOI 10.24432/C5HS5C; 10.000 instance, 6 fitur; sintetis; label machine failure + 4 failure mode (tool wear, heat dissipation, power, overstrain) + random failure; paper Matzka (2020), DOI 10.1109/AI4I49448.2020.00023 — [UCI API id 601](https://archive.ics.uci.edu/api/dataset?id=601)
- Kesiapan: SIAP DIPAKAI HARI INI; nilai ilmiah rendah (sintetis, mesin milling).

#### 2.10 UCI Condition Monitoring of Hydraulic Systems — [V-LP via API UCI]
- UCI id 447; DOI 10.24432/C5CW21; 2.205 siklus beban 60 detik, 43.680 atribut mentah; sensor tekanan PS1-PS6 dan daya motor EPS1 100 Hz, flow FS1-FS2 10 Hz, temperatur TS1-TS4, vibrasi VS1, CE/CP/SE 1 Hz; label: cooler condition, valve condition, internal pump leakage (0-2), accumulator pressure, stable flag; rig hidrolik nyata — [UCI API id 447](https://archive.ics.uci.edu/api/dataset?id=447)
- Jenis: lab rig. Tugas: multi-target condition classification (pompa, valve, cooler, accumulator). Kesiapan: SIAP DIPAKAI HARI INI.

#### 2.11 UCI Condition Based Maintenance of Naval Propulsion Plants — [V-LP via API UCI]
- UCI id 316; DOI 10.24432/C5K31K; 11.934 instance, 16 pengukuran steady-state; simulator numerik gas turbine propulsion frigate; target = koefisien degradasi kompresor dan turbin (regresi) — [UCI API id 316](https://archive.ics.uci.edu/api/dataset?id=316)
- Jenis: simulated. Kesiapan: SIAP DIPAKAI HARI INI.

#### 2.12 UCI Gas Turbine CO and NOx Emission Data Set — [V-LP via API UCI]
- UCI id 551; DOI 10.24432/C5WC95; 36.733 instance per jam, 12 fitur, 1 Jan 2011 s.d. 31 Des 2015; gas turbine nyata di Turki — [UCI API id 551](https://archive.ics.uci.edu/api/dataset?id=551)
- Catatan: lebih cocok ke Chamber 3 (emisi) atau soft sensor; tanpa label kegagalan.

#### 2.13 SKAB (Skoltech Anomaly Benchmark) — [V-LP]
- Katser & Kozitsin (2020); testbed sirkulasi air dengan pompa dan motor listrik; v0.9 berisi 35 file CSV (34 dengan collective anomaly); 8 sensor (Accelerometer1RMS, Accelerometer2RMS, Current, Pressure, Temperature, Thermocouple, Voltage, RateRMS) + label `anomaly` dan `changepoint`; lisensi GPL-3.0; DOI 10.34740/KAGGLE/DSV/1693952; leaderboard: Conv-AE F1 0,78 — [GitHub waico/SKAB](https://github.com/waico/SKAB)
- Jenis: lab rig. Tugas: outlier dan changepoint detection. Kesiapan: SIAP DIPAKAI HARI INI.

#### 2.14 Backblaze Hard Drive Data (analog fleet reliability) — [V-LP]
- Snapshot CSV harian per drive dengan atribut S.M.A.R.T., 2013 s.d. Q2 2026; Q2 2026 = 2,1 GB zip (11,7 GB di disk); syarat: sebut Backblaze sebagai sumber, tidak boleh menjual datanya — [Backblaze Hard Drive Test Data](https://www.backblaze.com/cloud-storage/resources/hard-drive-test-data)
- Jenis: real field, non-migas. Tugas: survival analysis, failure prediction sangat imbalanced. Kesiapan: perlu preprocessing berat (ukuran).

#### 2.15 Wind turbine SCADA (Kelmarsh/Penmanshiel, CARE to Compare) — [TV, Zenodo timeout]
- Record Zenodo 5841834 dan 10958775 mengalami timeout dari WebFetch pada 6 Des 2026; akan dicek ulang lewat API Zenodo.

### Inferences
- Tidak ada dataset kompresor/pompa migas nyata yang terbuka; MetroPT (kompresor udara) dan hydraulic rig UCI adalah analog paling dekat dan harus dinyatakan jujur sebagai analog di abstrak.

### Gaps
- Paderborn dan MAFAULDA tidak dapat dibuka (server menolak koneksi); Kelmarsh/CARE menunggu cek ulang.

## 3. Process anomaly detection

### Takeaway
Cranfield Multiphase Flow Facility (dan turunannya PRONTO) adalah benchmark proses yang paling relevan dengan migas (aliran tiga fasa minyak-air-udara, fault seeded); TEP dan HAI siap pakai dengan lisensi jelas; SWaT/WADI butuh permintaan akses.

### Cited Findings

#### 3.1 Cranfield Multiphase Flow Facility (Ruiz-Cárcel et al., 2015) — [V-LP]
- MATLAB Central File Exchange, Yi Cao, versi 1.1.0 (17 Jun 2015), 16,2 MB; lisensi tidak tampil di teks halaman — [MathWorks File Exchange 50938](https://www.mathworks.com/matlabcentral/fileexchange/50938-a-benchmark-case-for-statistical-process-monitoring-cranfield-multiphase-flow-facility)
- Salinan IEEE DataPort "Three-Phase Flow Facility" (Xiangrui Zhang, 22 Des 2024), DOI 10.21227/0b7j-q780, CC BY 4.0, `three-phase-all.xlsx` 22,41 MB, tetapi butuh login/subscription; berisi training data, 6 seeded faults, dan constant-flow-rate sets — [IEEE DataPort](https://ieee-dataport.org/documents/three-phase-flow-facility)
- 24 variabel proses, 1 Hz, paper Control Engineering Practice 42, 74-88: [V-2nd/TV] (lihat [Cranfield CERES](https://dspace.lib.cranfield.ac.uk/handle/1826/10650)).
- Jenis: pilot-scale rig (industrial-scale facility). Tugas: fault detection/diagnosis, CVA/PCA baseline. Kesiapan: SIAP DIPAKAI HARI INI (format .mat).

#### 3.2 PRONTO heterogeneous benchmark dataset — [V-LP]
- Stief, Tan, Cao, & Ottewill; DOI 10.5281/zenodo.1341583; 16 Mei 2019; CC BY 4.0; open; 1,7 GB zip + technical report 1,3 MB; process measurements, alarm records, ultrasonic flow dan pressure frekuensi tinggi, operation log, video; kondisi dengan dan tanpa induced faults; sitasi: Stief et al. (2019), J. Process Control 79, 41-55, DOI 10.1016/j.jprocont.2019.04.009 — [Zenodo 1341583](https://zenodo.org/records/1341583)
- Kesiapan: siap diunduh; perlu preprocessing berat (multi-rate, multi-modal).

#### 3.3 Tennessee Eastman Process, Rieth et al. — [V-LP via API Dataverse]
- "Additional Tennessee Eastman Process Simulation Data for Anomaly Detection Evaluation", Rieth, Amsel, Tran, & Cook; Harvard Dataverse DOI 10.7910/DVN/6C3JR1; 6 Juli 2017; public domain dedication; 4 file RData (24,7 MB; 47,3 MB; 494,1 MB; 836,9 MB); fault 1-20 + fault-free; 500 run per set; 52 variabel; sampling 3 menit — [Harvard Dataverse API](https://dataverse.harvard.edu/api/datasets/:persistentId/?persistentId=doi:10.7910/DVN/6C3JR1)
- Jenis: simulated (proses kimia). Kesiapan: SIAP DIPAKAI HARI INI (format RData, butuh `pyreadr`).

#### 3.4 SWaT / WADI (iTrust, SUTD) — [V-LP sebagian]
- URL lama `itrust.sutd.edu.sg/itrust-labs_datasets/dataset_info/` sekarang 301 ke `https://www.sutd.edu.sg/itrust/`; informasi dataset pindah ke https://www.sutd.edu.sg/itrust/itrust-labs/datasets/ ; iTrust menyatakan data dibagikan kepada peneliti tanpa biaya — [SUTD iTrust](https://www.sutd.edu.sg/itrust/)
- Prosedur permintaan (form) dan larangan redistribusi: [TV], belum terbaca.
- Kesiapan: PERLU REGISTRASI/PERMINTAAN.

#### 3.5 HAI (HIL-based Augmented ICS) Security Dataset — [V-LP]
- Versi 20.07, 21.03, 22.04, 23.05 + HAIEnd 23.05; testbed boiler (Emerson DCS), turbine (GE Mark VIe), water treatment (Siemens S7-300) + HIL simulator; HAI 23.05: 86 tag/detik, sekitar 495 jam normal (799,9 MB) dan 157 jam attack (253,0 MB), 79 serangan; CSV via `git clone` + `git lfs pull`; lisensi: README menyebut CC BY-SA 4.0 sedangkan tabel metadata CC BY 4.0 (tidak konsisten) — [GitHub icsdataset/hai](https://github.com/icsdataset/hai)
- Jenis: testbed HIL (anomali = serangan siber, bukan fault proses). Kesiapan: SIAP DIPAKAI HARI INI.

#### 3.6 DAMADICS — tautan mati
- `http://diag.mchtr.pw.edu.pl/damadics/` gagal resolve DNS (ENOTFOUND) pada 6 Des 2026: dianggap MATI/pindah; tidak direkomendasikan.

#### 3.7 Gas Pipeline ICS datasets (Tommy Morris, UAH) — [V-LP]
- Gas Pipeline (fitur Modbus RTU format ORNL, ARFF), New Gas Pipeline (raw text, ARFF), Water Storage Tank, Power System, EMS logs; tanpa lisensi eksplisit; halaman memperingatkan data gas pipeline dan water tank mengandung "unintended patterns"; sitasi Beaver et al. (ICMLA 2013), Morris & Gao (CIP VIII), Morris et al. (2015) — [UAH ICS Data Sets](https://sites.google.com/a/uah.edu/tommy-morris-uah/ics-data-sets)
- Jenis: lab testbed, fokus intrusion detection. Kesiapan: siap pakai, kualitas dipertanyakan oleh pemiliknya sendiri.

#### 3.8 Numenta Anomaly Benchmark (NAB) — [V-LP]
- v1.1; 58 file time series (mayoritas real: AWS metrics, Twitter volume, traffic, ad clicks; sebagian artificial); lisensi MIT; sitasi Ahmad, Lavin, Purdy, & Agha (2017), Neurocomputing — [GitHub numenta/NAB](https://github.com/numenta/NAB)
- Relevansi migas rendah (univariate, non-industri).

#### 3.9 Exathlon — [V-LP]
- Trace nyata job Apache Spark dengan 6 tipe anomali yang disuntikkan; data CC BY-NC-SA 4.0, kode Apache-2.0; sitasi Jacob et al. (2021), PVLDB 14(11), 2613-2626 — [GitHub exathlonbenchmark/exathlon](https://github.com/exathlonbenchmark/exathlon)
- Relevansi migas rendah (IT operations).

### Inferences
- Untuk "early warning abnormal operating conditions", pasangan 3W (sumur) + Cranfield MFF (fasilitas permukaan multiphase) menutup dua skala aset migas dengan data yang sah dikutip.

### Gaps
- Syarat akses SWaT/WADI terbaru belum terbaca; extended TEP (Reinartz et al.) belum dicek.

## 4. Pipeline dan korosi

> Catatan metode sesi lanjutan (6 Des 2026): anggaran 45 tool call / 20 web search; banyak landing page pemerintah menolak fetch otomatis (403/404). Entri bertanda [V-2nd] berasal dari snippet hasil pencarian atau katalog data.gov, bukan dari halaman yang dibuka.

### Takeaway
Data kegagalan pipeline migas nyata yang terbuka berupa tabel insiden (PHMSA, AS) dan statistik agregat (EGIG); untuk ML tabular, PHMSA adalah satu-satunya sumber nyata berskala ribuan baris yang bisa dikutip, tetapi landing page-nya tidak bisa dibuka otomatis sehingga harus dicek manual. Dataset burst-pressure korosi di Mendeley kecil (102 uji eksperimen + 351 FEM, CC0). Dataset CO2 corrosion rate, DAS dan acoustic leak detection pipeline migas nyata TIDAK ditemukan; yang ada di Kaggle kecil dan kemungkinan sintetis.

### Cited Findings

#### 4.1 PHMSA Pipeline Incident Flagged Files dan raw incident data — [V-2nd]
- **Pemilik:** Pipeline and Hazardous Materials Safety Administration (PHMSA), US DOT. Landing: https://www.phmsa.dot.gov/data-and-statistics/pipeline/pipeline-incident-flagged-files (HTTP 403 untuk fetch otomatis); halaman alternatif hasil pencarian: https://www.phmsa.dot.gov/data-and-statistics/pipeline/distribution-transmission-gathering-lng-and-liquid-accident-and-incident-data ; katalog: https://catalog.data.gov/dataset/pipeline-incident-flagged-files — [V-2nd] snippet pencarian.
- **Isi (menurut snippet):** flagged files = data insiden + kolom penyebab/subpenyebab untuk 20-year trends, ZIP (`PHMSA_Pipeline_Safety_Flagged_Incidents.zip`, tautan belum diuji); raw data terpisah per periode: gas transmission & gathering, hazardous liquid, gas distribution, LNG (Januari 2010 s.d. sekarang). Tidak mencakup hazardous liquid gravity lines (§195.13), gathering reporting-only (§195.15), Type R gas gathering — [V-2nd] [data.gov](https://catalog.data.gov/dataset/pipeline-incident-flagged-files).
- **DOI:** tidak ada [TV]. **Lisensi:** tidak diverifikasi; data pemerintah AS umumnya domain publik [TV]. **Format:** ZIP berisi tabel (CSV/XLSX) [TV]. Jumlah baris, kolom, dan keseimbangan kelas: tidak diverifikasi.
- **Jenis:** real field. **Tugas ML:** klasifikasi penyebab insiden (korosi vs material failure vs excavation), prediksi severity/cost, text mining narasi insiden.
- **Masalah kualitas:** perubahan form pelaporan antar-tahun, missing field; belum dinilai.
- **Kesiapan:** PERLU CEK MANUAL LINK (konten diyakini siap pakai).

#### 4.2 Kaggle "Oil Pipeline Accidents, 2010-Present" (usdot/pipeline-accidents) — [V-LP via Kaggle API]
- Pengunggah "usdot"; 208.185 bytes; CC0; terakhir diperbarui 8 Feb 2017 (sudah usang); 10.222 download — [Kaggle API list](https://www.kaggle.com/api/v1/datasets/list?search=pipeline+leak). URL: https://www.kaggle.com/datasets/usdot/pipeline-accidents
- Isi/kolom/label: tidak dibuka [TV]; kemungkinan turunan data hazardous liquid PHMSA. Salinan lain: nikiba/oil-pipeline-accidents (307.705 bytes, MIT, 2025) — [V-LP via API list].
- **Kesiapan:** siap pakai untuk prototipe cepat, tetapi usang; gunakan PHMSA langsung untuk klaim.

#### 4.3 EGIG (European Gas pipeline Incident data Group) — [V-LP sebagian]
- Laporan ke-12 (Desember 2024), PDF 3,9 MB, tautan unduh langsung di https://www.egig.eu/reports ; halaman tidak menyatakan periode, km-tahun, jumlah insiden, lisensi, atau syarat akses — [EGIG reports](https://www.egig.eu/reports).
- Jenis: statistik agregat real (gas transmission Eropa); tanpa microdata insiden. Bukan dataset ML; cocok untuk prior/baseline frekuensi kegagalan dan narasi latar belakang. Isi angka: [TV].

#### 4.4 Canadian CER dan Alberta AER — [TV, landing page gagal]
- CER: URL `.../facilities-we-regulate/data-incident-events/index.html` mengembalikan 404; halaman "Data and analysis" belum dibuka. AER: tidak dicoba. Isi, lisensi (kemungkinan Open Government Licence) dan format: [TV].

#### 4.5 Mendeley Data: "Recollected burst tests of experimental and FEM corroded pipelines" — [V-LP]
- Amaya-Gómez, Munoz Giraldo, Schoefs, Bastidas-Arteaga, Sanchez-Silva; DOI 10.17632/77t4k43y7g.1; v1, 13 Feb 2019; CC0 1.0; unduh "Download All" tanpa registrasi; 102 uji burst eksperimen + 351 simulasi FEM dari literatur; 14 pipa utuh dan 19 rekaman cacat dalam (d/t > 0,8); target = rasio burst pressure prediksi/uji; variabel lain tidak tampil di landing page — [Mendeley Data 77t4k43y7g](https://data.mendeley.com/datasets/77t4k43y7g).
- Jenis: campuran lab eksperimen dan simulasi, dikompilasi dari literatur (heterogen). Tugas: regresi burst pressure vs ASME B31G/DNV RP-F101. Masalah: kecil, evaluasi-oriented, risiko duplikasi data antar-paper.
- **Kesiapan:** SIAP DIPAKAI HARI INI (tabular kecil), tetapi sulit untuk klaim ML yang kuat.
- Lainnya, [V-2nd] snippet pencarian: "Machine learning for corrosion database" DOI 10.17632/jfn8yhrphd.1 (korosi umum, bukan burst) dan "Dataset for internal corrosion using DOOBN" https://data.mendeley.com/datasets/c5pt7m6bch/1 ; isi dan lisensi belum dibuka.

#### 4.6 Dataset kecil Kaggle (korosi, pipeline, acoustic) — [V-LP via API list/view; isi tidak dibuka]
| Ref Kaggle | Ukuran | Lisensi | Update | Catatan |
|---|---|---|---|---|
| bobinsajigeorge/corrosion-rate | 11.839 B | "Data files © Original Authors" | 2020-02-27 | isi [TV] |
| muhammadwaqas023/predictive-maintenance-oil-and-gas-pipeline-data | 19.189 B | MIT | 2025-06-04 | kemungkinan sintetis [TV] |
| muhammadwaqas023/pipeline-dataset-in-oil-and-gas-sector | 29.261 B | CC0 | 2025-05-29 | isi [TV] |
| zara2099/scada-pipeline-operations-dataset | 16.705 B | CC0 | 2025-08-23 | isi [TV] |
| ziya07/high-pressure-gas-pipeline-acoustic-dataset | ~2,16 MB (API view) / 993.978 B (list) | CC0 | 2025-08-06 | deskripsi: simulasi leak detection/localization, target = posisi leak (m); kemungkinan sintetis; ukuran tidak konsisten antar endpoint — [Kaggle API view](https://www.kaggle.com/api/v1/datasets/view/ziya07/high-pressure-gas-pipeline-acoustic-dataset) |
- Semua: provenance anonim; JANGAN dijadikan bukti utama. Kesiapan: siap teknis, nilai ilmiah rendah.

### Inferences
- Untuk "predictive integrity pipeline" dengan data nyata, jalur yang masuk akal: PHMSA insiden (penyebab/severity) + burst-pressure Mendeley sebagai uji model fisika-vs-ML; pipeline leak detection berbasis sensor nyata belum punya benchmark terbuka (dalam pencarian ini).
- Hasil pencarian Zenodo untuk "pipeline leak DAS" hanya mengembalikan paper/PDF dan satu desain robot (DOI 10.5281/zenodo.21317530, hardware), bukan dataset sinyal.

### Gaps
- Tidak ditemukan: dataset CO2 corrosion rate terkurasi, DAS/acoustic/pressure-wave leak pipeline nyata, data korosi inline inspection (ILI). PHMSA, CER, AER perlu dibuka manual oleh tim (browser biasa).

## 5. Citra inspeksi visual

### Takeaway
Citra retak beton (SDNET2018, CC BY 4.0, DOI) adalah dataset inspeksi paling siap-sitasi, tetapi non-migas; NEU-DET dan MVTec AD adalah benchmark cacat permukaan baja/industri; GDXray satu-satunya radiografi las (non-komersial). Dataset korosi di Kaggle ada beberapa dan berlisensi jelas (MIT/CC BY), tetapi provenance perlu diperiksa; dataset CUI/thermal insulation dan gauge reading TIDAK ditemukan/diperiksa.

### Cited Findings

#### 5.1 SDNET2018 — [V-LP]
- Maguire, Dorafshan, & Thomas (2018), Utah State University; DOI 10.15142/T3TD19; CC BY 4.0; >56.000 subimage 256x256 px dari 230 foto asli (dek jembatan, dinding, perkerasan beton); label biner C (crack) / U (uncracked); ZIP 503,8 MB (.jpeg + .txt) — [USU DigitalCommons](https://digitalcommons.usu.edu/all_datasets/48/). Rasio kelas tidak tampil [TV].
- Jenis: real (beton, non-migas). Tugas: klasifikasi biner, transfer learning. Masalah: subimage dari foto yang sama (leakage jika split acak; split per foto asli); label pada tingkat patch.
- **Kesiapan:** SIAP DIPAKAI HARI INI.

#### 5.2 DeepCrack — [V-LP]
- GitHub yhlleo/DeepCrack; Liu et al. (2019), Neurocomputing 338, DOI 10.1016/j.neucom.2019.01.036; folder train_img/train_lab/test_img/test_lab; jumlah gambar tidak dinyatakan; tanpa lisensi terbuka: penggunaan dibatasi untuk riset/pendidikan non-komersial — [GitHub DeepCrack](https://github.com/yhlleo/DeepCrack). Label segmentasi piksel. Crack500: tidak ditemukan di halaman tersebut [TV].
- **Kesiapan:** siap pakai; lisensi membatasi.

#### 5.3 Steel surface defects: NEU-DET, Severstal, GC10-DET
- NEU-DET: tidak ada landing resmi yang dibuka; banyak mirror Kaggle, mis. kaustubhdikshit/neu-surface-defect-database (27.720.680 B, lisensi "Unknown", 23.458 download, 2020-08-06) — [V-LP via Kaggle API list](https://www.kaggle.com/api/v1/datasets/list?search=neu+surface+defect). Jumlah 1.800 gambar, 6 kelas x 300, 200x200 px: [TV]. Tugas: klasifikasi dan deteksi (bbox). Provenance mirror dan lisensi tidak jelas; sitasi paper asli wajib dicari.
- Severstal Steel Defect Detection (Kaggle competition) dan GC10-DET: landing tidak dibuka [TV]. Kaggle "Steel Plate Defect Prediction (Original)" (rahul713, 107.976 B, CDLA-Sharing 1.0) adalah tabular UCI, bukan citra — [V-LP via API list].
- Kaggle "Synthetic Industrial Metal Surface Defects": 377.412.255 B, CC BY 4.0, 2026-02-20 — [V-LP via API list]; sintetis.
- **Kesiapan:** NEU-DET siap pakai teknis, lisensi tidak jelas.

#### 5.4 MVTec AD — [V-LP]
- MVTec Software GmbH; >5.000 citra resolusi tinggi, 15 kategori objek/tekstur; training hanya citra normal, test berisi cacat dan normal, anotasi piksel; CC BY-NC-SA 4.0 (non-komersial); ukuran file tidak dinyatakan — [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad). Tugas: unsupervised anomaly detection/localization. Relevansi migas: rendah (benda konsumen/industri).

#### 5.5 GDXray / GDXray+ — [V-LP sebagian]
- Domingo Mery et al.; GDXray+ >21.100 citra X-ray; grup Welds ada, mis. seri C0001 (72 citra, roda aluminium cor); gratis untuk riset/pendidikan, dilarang redistribusi dan komersial; wajib sitasi Mery et al. (2015), J. Nondestructive Evaluation 34(4):1-12; unduh via Dropbox — [GDXray+](https://domingomery.ing.uc.cl/material/gdxray/). Rincian lima grup dan ukuran: tidak dinyatakan di halaman [TV]. Relevansi: NDT radiografi las/casting, analog untuk inspeksi las pipa.

#### 5.6 Dataset korosi
- Corrosion Condition State Semantic Segmentation Dataset (Virginia Tech): DOI 10.7294/16624663 me-redirect ke https://data.lib.vt.edu/articles/dataset/Corrosion_Condition_State_Semantic_Segmentation_Dataset/16624663 (halaman 403 untuk fetch otomatis); isi, lisensi, ukuran: [TV]. Dataset baja jembatan (non-migas) [TV].
- Kaggle (semuanya [V-LP via API list], isi tidak dibuka): wednesday233/corrosion-detect-dataset (8.512.226 B, MIT, 2024-08-26); weihaoreal/aluminum-profile-surface-defects (1,9 GB, Unknown); tatheerabbas synthetic (di atas).
- Roboflow Universe (korosi, rust, pipa): tidak dibuka [TV] (lihat 8.5).

#### 5.7 Oil spill citra
- Kaggle: harikrishnacs/sentinel-1-sar-oil-spill-detection-dataset (66.906.734 B, CC BY-SA 4.0, 2026-07-12); bakhtiyar2222/deep-sar-oil-spill-segmentation-refined (1.169.957.900 B, CC BY 4.0, 2026-02-26); airbusgeo/airbus-oil-storage-detection-dataset (101.469.061 B, CC BY-NC-SA 4.0, 2021) — [V-LP via Kaggle API list](https://www.kaggle.com/api/v1/datasets/list?search=oil+spill). Isi/kelas tidak dibuka [TV]. Tugas: segmentasi/deteksi SAR; tabular "oil spill" UCI-style tidak relevan.

#### 5.8 Thermal/CUI dan gauge reading — TIDAK DITEMUKAN
- Tidak ada dataset CUI (corrosion under insulation) atau pembacaan gauge analog yang diperiksa/ditemukan di sesi ini. Analog thermal: FLAME (lihat 7.5), thermal fire.

### Inferences
- Untuk "computer vision korosi/retak/kebocoran" dalam 4 minggu, kombinasi SDNET2018 (retak, lisensi bersih) + satu dataset korosi Kaggle ber-lisensi MIT (setelah audit manual) paling realistis; klaim relevansi migas harus eksplisit sebagai domain-transfer.

### Gaps
- Crack500, Severstal, GC10-DET, Roboflow korosi, VT corrosion condition state, CUI, gauge: belum diverifikasi.

## 6. Keselamatan pengeboran (kick, lost circulation, stuck pipe)

### Takeaway
Hanya satu dataset kick yang terbuka dan lisensinya jelas: DataDRILL (simulasi digital twin, CC BY 4.0, ~2.000 sampel). Volve (Equinor) adalah data lapangan nyata (WITSML belum dikonfirmasi) dengan lisensi riset khusus dan akses via Databricks Marketplace. Stuck pipe dan lost circulation nyata tidak ditemukan sebagai data terbuka.

### Cited Findings

#### 6.1 DataDRILL (kick detection dan formation pressure) — [V-LP via Zenodo API]
- Arifeen, Petrovski, Hasan, Kotenko, Sletov, & Hassard; Robert Gordon University / ITMO / Glasgow; DOI 10.5281/zenodo.12759014 (concept 10.5281/zenodo.12759013); dibuat 17 Juli 2024, diubah 21 Okt 2024; CC BY 4.0; `Kick_Detection.csv` 581.598 B dan `Formation_Pressure_Prediction.csv` 668.574 B; >2.000 sampel, 28 variabel (laju alir, properti fluida, tekanan, pit volume, pump speed, kedalaman); kode simulasi disertakan — [Zenodo API 12759014](https://zenodo.org/api/records/12759014). Paper: arXiv 2409.19724.
- Jenis: SIMULATED (digital twin rig offshore). Tugas: deteksi kick (gas influx) biner, prediksi formation pressure. Keseimbangan kelas dan label per baris: tidak dinyatakan di metadata [TV]. Masalah: kecil; simulasi mudah terpisah; tidak mewakili noise lapangan.
- **Kesiapan:** SIAP DIPAKAI HARI INI (CSV kecil).

#### 6.2 Volve (Equinor) — [V-LP sebagian]
- Equinor ASA; ~40.000 file data subsurface dan operasi lapangan Volve (produksi 2008-2016); Equinor Open Data Licence: institusi akademik, mahasiswa, peneliti boleh memakai untuk riset/studi tanpa izin tertulis tambahan; akses via Databricks Marketplace + Equinor Open Data User Guide (PDF); isi WITSML/DDR tidak disebut di halaman — [Equinor Volve](https://www.equinor.com/energy/volve-data-sharing). Ukuran total, format, label kick/stuck pipe: [TV]. Jenis: real field. Tugas: ROP prediction, anomaly pada drilling time series, analisis DDR text (label kejadian harus dibuat sendiri). Kesiapan: PERLU PREPROCESSING BERAT dan pembacaan lisensi; labeling manual.

#### 6.3 Lost circulation dan stuck pipe
- Olukoga & Feng, arXiv 2209.01607: >65.000 record dari formasi lapangan Azadegan (Iran), class imbalance; data TIDAK dinyatakan publik — [V-2nd] snippet pencarian. Stuck pipe: tidak ada dataset publik terverifikasi. Kaggle search "drilling stuck pipe" mengembalikan hasil kosong pada 6 Des 2026 (hasil dari ekstraksi, bukan konfirmasi final).
- Utah FORGE (GDR/OpenEI): tidak dibuka; isi, lisensi: [TV].

### Inferences
- Untuk "well kick early warning", DataDRILL cukup untuk baseline cepat tetapi harus dinyatakan simulasi; 3W (kelas Abrupt BSW, severe slugging) adalah analog data nyata untuk anomali sumur, bukan kick.

### Gaps
- Tidak ada data kick/lost circulation/stuck pipe nyata berlabel yang terbuka; Volve butuh pelabelan sendiri; Utah FORGE belum dicek.

## 7. HSE dan unsafe acts

### Takeaway
PPE detection punya dataset terbuka paling banyak (SH17, 8.099 citra; Pictor-v3, 1.472 citra), D-Fire (>21.000 citra api/asap) siap pakai, dan OSHA Severe Injury Reports menyediakan narasi kecelakaan nyata. Data insiden migas spesifik (BSEE, UK HSE) gagal dibuka otomatis; data Indonesia hanya berupa angka di siaran pers, bukan dataset.

### Cited Findings

#### 7.1 SH17 (PPE) — [V-LP]
- Ahmad & Rahimi (2024), Journal of Safety Science and Resilience, DOI 10.1016/j.jnlssr.2024.09.002 (arXiv 2407.04590); 8.099 citra, 75.994 instance, 17 kelas (Person, Head, Face, Glasses, Face-mask-medical, Face-guard, Ear, Earmuffs, Hands, Gloves, Foot, Shoes, Safety-vest, Tools, Helmet, Medical-suit, Safety-suit); CC BY-NC-SA 4.0; format YOLO; unduh via Kaggle (mugheesahmad/sh17-dataset-for-ppe-detection) atau skrip dari Pexels — [GitHub SH17](https://github.com/ahmadmughees/SH17dataset). Keseimbangan kelas: [TV]. Jenis: real (citra manufaktur). Kesiapan: SIAP DIPAKAI HARI INI.

#### 7.2 Pictor-v3 — [V-LP]
- Nath, Behzadan, & Paal (2020), Automation in Construction 112, 103085; 1.472 citra (774 crowd-sourced, 698 web-mined); 4.726 instance pekerja; kelas worker/hat/vest, kategori W/WH/WV/WHV; lisensi tidak dinyatakan; unduh Google Drive — [GitHub pictor-ppe](https://github.com/ciber-lab/pictor-ppe). Kesiapan: siap pakai; lisensi tidak jelas.

#### 7.3 Hard Hat Workers dan set PPE Kaggle/Roboflow
- Roboflow "Hard Hat Workers": tidak dibuka [TV]. Kaggle (V-LP via API list): quocdatlam/ppe-unified-v1fix-v11 (3,88 GB, CC BY 4.0, 2026-11-01); simuletic/cctv-ppe-compliance-detection-dataset (74,3 MB, CC BY-NC 4.0, 2026-11-20); ngkhtrf/hard-hat-detection-yolov8 (1,41 GB, Apache 2.0); mustafatayyipbayram/ppe-detection (236 MB, Unknown) — [Kaggle API list](https://www.kaggle.com/api/v1/datasets/list?search=hard+hat+ppe). Isi/kelas tidak dibuka [TV].

#### 7.4 D-Fire (api dan asap) — [V-LP]
- GAIA/FESB; >21.000 citra: only fire 1.164, only smoke 5.867, fire+smoke 4.658, none 9.838; bbox fire 14.692, smoke 11.865; format YOLO; lisensi tidak terbaca (ada file LICENSE di repo; citra publik tetap di bawah ketentuan sumber asli; kredit Center for Wildfire Research FESB); unduh OneDrive atau Kaggle (sayedgamal99/smoke-fire-detection-yolo); paper Venâncio, Lisboa, & Barbosa (2022), Neural Computing and Applications, DOI 10.1007/s00521-022-07467-z (DOI disimpulkan dari URL artikel) — [GitHub D-Fire](https://github.com/gaiasd/DFireDataset). Jenis: real (CCTV, web). Kesiapan: SIAP DIPAKAI (cek lisensi).

#### 7.5 FLAME — [V-LP]
- IEEE DataPort, DOI 10.21227/qad6-r683; CC BY 4.0; butuh login IEEE (tanpa keanggotaan berbayar); ~42 GB; video drone RGB (1280x720) dan thermal FLIR (640x512), 39.375 frame train/val dan 8.617 test (254x254) berlabel api/non-api, 2.003 frame dengan mask piksel (catatan: mask bernilai 0/1 tampak hitam) — [IEEE DataPort FLAME](https://ieee-dataport.org/open-access/flame-dataset-aerial-imagery-pile-burn-detection-using-drones-uavs). Jenis: real (pile burn, hutan). Ukuran besar; relevansi migas rendah.

#### 7.6 Gas leak imaging (OGI) — TIDAK DITEMUKAN
- Tidak ada dataset OGI/infrared gas leak yang diperiksa pada sesi ini [TV].

#### 7.7 Narasi insiden dan statistik
- **OSHA Severe Injury Reports:** U.S. DOL OSHA; 1 Jan 2015 s.d. 30 Nov 2025; kolom: Event Date, NAICS, City, State, Establishment Name, plus deskripsi insiden, kode Events/Sources/Natures/Body Parts (OIICS); unduh ZIP penuh; hanya yurisdiksi federal OSHA (state-plan states dikecualikan), mencakup amputasi, rawat inap, kehilangan mata, bukan fatalitas; tanpa lisensi tersurat (disclaimer DOL); pembaruan "periodik" — [OSHA](https://www.osha.gov/severe-injury-reports). Jenis: real. Tugas: NLP klasifikasi penyebab/tubuh, risk modelling per NAICS (filter NAICS migas adalah inferensi, belum diuji). Kesiapan: SIAP DIPAKAI HARI INI (teks, ZIP).
- **BSEE:** Landing `data.bsee.gov/Main/Incidents.aspx` 404; hanya "Incidents of Non-Compliance" tampak di navigasi; isi: [TV].
- **UK HSE hydrocarbon releases:** `hse.gov.uk/offshore/hydrocarbon.htm` 404; [TV].
- **IOGP safety data:** tidak dibuka [TV].
- **Indonesia:** tidak ditemukan dataset terbuka. Hanya angka dalam berita/rilis: incident rate hulu migas 0,55 (2020) turun ke 0,11 (2024) (SKK Migas via CNBC Indonesia); 36 pekerja mengalami kecelakaan 2023 — [V-2nd] [CNBC Indonesia](https://www.cnbcindonesia.com/news/20250527180504-4-636750/tingkat-insiden-di-hulu-migas-terus-menurun-cek-datanya); [Fortune Indonesia](https://www.fortuneidn.com/news/36-pekerja-alami-kecelakaan-di-2023-skk-migas-audit-seluruh-kkks-00-29s55-lt95cv). Klasifikasi ringan/sedang/berat/fatal dan metrik IR/FR/SR dari ESDM — [V-2nd] [ESDM](https://migas.esdm.go.id/post/Mengenal-Keselamatan-Migas-Indonesia). Portal data.go.id / SKK Migas belum dicek.
- Kaggle "Academic Laboratory Safety Incidents Dataset" (zohrehkhodadad; 32.379 B; CC BY-SA 4.0) — [V-LP via API list], non-migas, kecil.

### Inferences
- Untuk "unsafe acts", SH17 (+ D-Fire untuk api/asap) bisa menghasilkan hasil model preliminary dalam hitungan hari; klaim migas harus berupa domain-shift (manufaktur/konstruksi ke fasilitas migas).

### Gaps
- BSEE, UK HSE, IOGP, OGI, Hard Hat Workers (Roboflow) belum diverifikasi; tidak ada data insiden migas Indonesia yang bisa diunduh.

## 8. Agregator

### Takeaway
PHM Society dan Kaggle API terbuka untuk dibaca otomatis; IEEE DataPort butuh login; Roboflow Universe tidak dibuka.

### Cited Findings
- **PHM Society Data Challenges:** https://data.phmsociety.org/ ; challenge 2019, 2021, 2022, 2023 (NA dan Asia-Pacific), 2024, 2025, 2026 (NA dan Europe); dataset tambahan: NASA PCoE mirror (https://data.phmsociety.org/nasa/) dan Servomotor-Driven Ballscrew Degradation (https://data.phmsociety.org/servomotor_dataset/); halaman tidak menyatakan topik/lisensi tiap challenge (hanya tautan Terms of Use kosong) — [V-LP](https://data.phmsociety.org/). Topik tiap challenge: [TV].
- **NASA PCoE:** lihat 2.1 (mirror PHM Society). **UCI ML Repository:** metadata via API resmi (lihat 1.2, 2.6, 2.9-2.12); halaman HTML 403 untuk fetch otomatis.
- **Kaggle:** API `https://www.kaggle.com/api/v1/datasets/list?search=...` dan `.../datasets/view/{owner}/{slug}` terbuka (dipakai di bagian 2, 4, 5, 7); unduh butuh akun. Lisensi banyak "Unknown"; periksa tiap dataset.
- **IEEE DataPort:** FLAME dan Three-Phase Flow Facility (lihat 3.1, 7.5) butuh login IEEE; DOI bergaya 10.21227/....
- **Roboflow Universe:** https://universe.roboflow.com/ tidak dibuka [TV]; lisensi per proyek bervariasi; banyak proyek korosi/PPE; kualitas label tidak seragam.

### Gaps
- Judul dan data tiap PHM challenge belum dibaca; Roboflow belum diaudit.

## 9. Perbandingan, peringkat, dan pasangan terbaik

### 9.1 Tabel perbandingan (semua dataset di file)
Singkatan: R = real field, L = lab/testbed, S = simulated. Kesiapan: A = siap pakai hari ini; B = perlu preprocessing/cek lisensi; C = perlu akses/cek manual; D = tidak disarankan/tidak ditemukan. Status verifikasi ada di bagian masing-masing.

| Dataset | Sub-area | R/L/S | Ukuran/format | Lisensi | Akses | Label | Tugas ML | Kesiapan |
|---|---|---|---|---|---|---|---|---|
| 3W v2.0.0 | Sumur | R+S+hand-drawn | 2.228 instance, Parquet | CC BY 4.0 | GitHub, bebas | 10 kelas event | klasifikasi, early detection | A |
| 3W v1 (UCI 540) | Sumur | R+S | 1.984 instance, CSV | tidak dibaca | UCI/GitHub | event | klasifikasi | B |
| ESPset | ESP | R | 6.032 sinyal, CSV | CC BY 4.0 | Mendeley | 5 kelas | diagnosis vibrasi | A |
| Rod pump/ESP run-life | Artificial lift | - | - | - | tidak ditemukan | - | - | D |
| NASA PCoE (IMS, C-MAPSS, FEMTO) | PdM | L/S | ZIP bervariasi | tidak eksplisit | mirror PHM | RUL/health | RUL | A |
| CWRU | PdM bearing | L | .mat | tidak dinyatakan | web | fault seeded | klasifikasi | A |
| XJTU-SY | PdM bearing | L | 15 bearing | tanpa formal | cloud pihak ketiga | run-to-failure | RUL | A |
| Paderborn | PdM bearing | L | - | [TV] | link gagal | - | - | C |
| MAFAULDA | PdM | L | - | [TV] | link gagal | - | - | C |
| MetroPT / MetroPT-3 | PdM kompresor | R | 1,5 jt baris, 15 fitur | CC BY 4.0 | Zenodo/UCI | 4 event (dari laporan) | anomali, failure pred | A |
| Kaggle pump_sensor_data | PdM pompa | R | 124 MB CSV | Unknown | Kaggle | status mesin | anomali | B |
| Azure PdM | PdM | S | 80,4 MB | Unknown | Kaggle | failures | failure pred | B |
| AI4I 2020 | PdM | S | 10.000 baris | UCI (DOI) | UCI | 5 mode | klasifikasi | A |
| UCI Hydraulic (447) | PdM pompa/valve | L | 2.205 siklus, 43.680 atribut | UCI | UCI | 4 kondisi | multi-target | A |
| UCI Naval (316) | PdM turbin | S | 11.934 baris | UCI | UCI | koefisien | regresi | A |
| UCI Gas Turbine (551) | Emisi | R | 36.733 baris | UCI | UCI | tanpa fail | soft sensor | A (Chamber 3) |
| SKAB | Proses/pompa | L | 35 CSV | GPL-3.0 | GitHub | anomaly/changepoint | outlier | A |
| Backblaze | analog fleet | R | GB, CSV | atribusi, no resale | web | failure | survival | B |
| Wind SCADA (Kelmarsh/CARE) | PdM | R | - | [TV] | timeout | - | - | C |
| Cranfield MFF | Proses multiphase | L (pilot) | 16,2 MB .mat | tidak tampil | MathWorks / IEEE DP (login) | 6 seeded faults | FDD | A/C |
| PRONTO | Proses | L | 1,7 GB | CC BY 4.0 | Zenodo | fault vs normal | FDD | B |
| TEP (Rieth) | Proses | S | 4 RData, hingga 837 MB | CC0-style | Dataverse | fault 1-20 | anomali | A |
| SWaT/WADI | ICS | L | - | request | form | serangan | anomali | C |
| HAI | ICS | L (HIL) | ~1 GB, CSV | CC BY(-SA) tidak konsisten | GitHub LFS | serangan | anomali | A |
| DAMADICS | Proses | - | - | - | mati | - | - | D |
| UAH Gas Pipeline ICS | ICS | L | ARFF | tanpa lisensi | web | serangan | IDS | B |
| NAB | Anomali umum | R/art | 58 file | MIT | GitHub | window | anomali | A (relevansi rendah) |
| Exathlon | IT ops | R | - | CC BY-NC-SA | GitHub | 6 anomali | anomali | B (relevansi rendah) |
| PHMSA flagged/raw | Pipeline | R | ZIP tabel | [TV] | web (403 otomatis) | penyebab | klasifikasi | C |
| Kaggle usdot pipeline-accidents | Pipeline | R | 208 KB | CC0 | Kaggle | penyebab/kolom [TV] | klasifikasi | B |
| EGIG | Pipeline | R agregat | PDF 3,9 MB | tidak dinyatakan | web | - | prior frekuensi | - |
| CER / AER | Pipeline | R | - | [TV] | - | - | - | C |
| Mendeley burst (77t4k43y7g) | Korosi | L+S | 102+351 baris | CC0 | Mendeley | burst ratio | regresi | A |
| Kaggle corrosion-rate dkk. | Korosi/pipeline | ? | <30 KB | beragam | Kaggle | [TV] | regresi | B/D |
| Kaggle gas pipeline acoustic (ziya07) | Leak | S? | ~2 MB | CC0 | Kaggle | posisi leak | regresi | D |
| SDNET2018 | Retak | R (beton) | 504 MB JPEG | CC BY 4.0 | USU | C/U | klasifikasi | A |
| DeepCrack | Retak | R | tidak dinyatakan | non-komersial | GitHub | mask piksel | segmentasi | B |
| NEU-DET (mirror Kaggle) | Cacat baja | R | 27,7 MB | Unknown | Kaggle | 6 kelas [TV] | klasifikasi/deteksi | B |
| Kaggle synthetic metal defects | Cacat | S | 377 MB | CC BY 4.0 | Kaggle | [TV] | deteksi | B |
| Severstal / GC10-DET / Crack500 | Cacat/retak | R | [TV] | [TV] | belum dibuka | - | - | C |
| MVTec AD | Anomali visual | R/L | >5.000 citra | CC BY-NC-SA 4.0 | web | mask | unsupervised AD | A (non-migas) |
| GDXray(+) | NDT las | L | >21.100 citra | riset only | Dropbox | bbox/seri | deteksi cacat | B |
| VT Corrosion Condition State | Korosi | R? | [TV] | [TV] | DOI redirect, 403 | segmentasi | segmentasi | C |
| Kaggle corrosion-detect (MIT) | Korosi | ? | 8,5 MB | MIT | Kaggle | [TV] | deteksi | B |
| Oil spill SAR (Kaggle, 3 set) | Spill | R | 67 MB-1,2 GB | CC BY(-SA) | Kaggle | segmentasi | segmentasi | B |
| Airbus oil storage | Tangki | R | 101 MB | CC BY-NC-SA | Kaggle | bbox | deteksi | B |
| CUI / gauge reading | Inspeksi | - | - | - | tidak ditemukan | - | - | D |
| DataDRILL | Kick | S | 2 CSV ~0,6 MB | CC BY 4.0 | Zenodo | kick [kelas TV] | deteksi kick | A |
| Volve | Drilling | R | ~40.000 file | Equinor Open Data | Databricks | tidak berlabel | ROP, anomali | B |
| Lost circulation Azadegan | Drilling | R | >65.000 rec | tidak publik | - | - | - | D |
| Stuck pipe / Utah FORGE | Drilling | - | - | [TV] | - | - | - | D/C |
| SH17 | PPE | R | 8.099 citra, YOLO | CC BY-NC-SA 4.0 | Kaggle/GitHub | 17 kelas | deteksi | A |
| Pictor-v3 | PPE | R | 1.472 citra | tidak dinyatakan | Google Drive | worker/hat/vest | deteksi | B |
| Kaggle PPE sets (4) | PPE | R | 74 MB-3,9 GB | CC BY/NC/Apache/Unknown | Kaggle | [TV] | deteksi | B |
| Hard Hat Workers (Roboflow) | PPE | R | [TV] | [TV] | - | - | - | C |
| D-Fire | Api/asap | R | >21.000 citra, YOLO | cek LICENSE | OneDrive/Kaggle | fire/smoke bbox | deteksi | A/B |
| FLAME | Api | R (drone) | ~42 GB | CC BY 4.0 | IEEE DP (login) | api/non-api, mask | klasifikasi, segmentasi | B |
| OGI gas leak | Gas leak | - | - | - | tidak ditemukan | - | - | D |
| OSHA Severe Injury | HSE | R | ZIP, 2015-2025 | tanpa lisensi tersurat | web | OIICS + narasi | NLP, risiko | A |
| BSEE / UK HSE / IOGP | HSE migas | R | - | [TV] | landing 404 / belum dibuka | - | - | C |
| Data Indonesia (SKK Migas/ESDM) | HSE | R agregat | berita | - | tidak ada dataset | - | - | D |

### 9.2 Peringkat top-10 untuk proyek mahasiswa 4 minggu (relevansi migas dibobot)
Kriteria: ukuran manageable, lisensi/DOI jelas, tanpa permintaan akses, label siap, dan relevansi migas. Bobot relevansi migas tidak dihitung kuantitatif; peringkat adalah penilaian peneliti.

| # | Dataset | Alasan | Catatan jujur |
|---|---|---|---|
| 1 | 3W v2.0.0 | satu-satunya data sumur migas nyata berlabel, CC BY 4.0, DOI, toolkit | missing/frozen variable banyak; split per instance/sumur |
| 2 | SDNET2018 | retak, CC BY 4.0, DOI, 504 MB | beton, BUKAN migas (analog) |
| 3 | SH17 | PPE, 8.099 citra, DOI | NC-SA; manufaktur, bukan migas |
| 4 | MetroPT-3 | kompresor nyata, CC BY 4.0 | kereta metro; hanya 4 event |
| 5 | DataDRILL | satu-satunya data kick berlisensi jelas | SIMULASI, kecil |
| 6 | D-Fire | api/asap, label bbox | lisensi perlu dicek; non-migas |
| 7 | PHMSA flagged/raw | insiden pipeline migas nyata | landing 403 otomatis; verifikasi manual |
| 8 | OSHA Severe Injury Reports | narasi HSE nyata | filter NAICS migas belum diuji |
| 9 | UCI Hydraulic Systems | pompa/valve multi-target, DOI | lab rig |
| 10 | NEU-DET (Kaggle) | cacat permukaan baja, kecil (27,7 MB) | lisensi "Unknown"; sitasi paper asli harus dicari |
Cadangan: ESPset (CC BY 4.0, migas, kecil) dan Cranfield MFF (proses multiphase) bila tim ingin menambah komponen migas.

### 9.3 Pasangan terbaik per sub-area
- **Predictive maintenance / well anomaly:** 3W v2.0.0 + MetroPT-3 (atau ESPset). 3W migas nyata; MetroPT analog non-migas (dinyatakan jelas).
- **Pipeline/korosi:** PHMSA insiden (migas nyata, tabular) + Mendeley burst 77t4k43y7g (kecil). Leak detection sensor dan CO2 corrosion rate: TIDAK ada data migas terbuka terverifikasi.
- **Visual inspection:** SDNET2018 + NEU-DET (atau korosi Kaggle MIT setelah audit). Semuanya NON-migas (beton, baja pelat); klaim hanya domain-transfer.
- **Drilling safety:** DataDRILL (simulasi) + Volve (nyata, butuh labeling). Kick/lost circulation/stuck pipe nyata berlabel: tidak ada.
- **HSE/unsafe acts:** SH17 + D-Fire (visual, non-migas) dan OSHA Severe Injury (teks, lintas industri). Data insiden migas (BSEE, UK HSE) dan Indonesia belum dapat diakses/diverifikasi.

### 9.4 Daftar pustaka APA top-10 (saran; periksa ulang sebelum submit)
- Ahmad, H. M., & Rahimi, A. (2024). SH17: A dataset for human safety and personal protective equipment detection in manufacturing industry. *Journal of Safety Science and Resilience*. https://doi.org/10.1016/j.jnlssr.2024.09.002
- Arifeen, M., Petrovski, A., Hasan, M. J., Kotenko, I., Sletov, M., & Hassard, P. (2024). *DataDRILL: Predicting formation pressure and detecting kicks in drilling rigs* (Version 1) [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.12759014
- Maguire, M., Dorafshan, S., & Thomas, R. J. (2018). *SDNET2018: A concrete crack image dataset for machine learning applications* [Dataset]. Utah State University. https://doi.org/10.15142/T3TD19
- Occupational Safety and Health Administration. (2025). *Severe injury reports* [Dataset]. U.S. Department of Labor. https://www.osha.gov/severe-injury-reports
- Pipeline and Hazardous Materials Safety Administration. (n.d.). *Pipeline incident flagged files* [Dataset]. U.S. Department of Transportation. https://www.phmsa.dot.gov/data-and-statistics/pipeline/pipeline-incident-flagged-files (diakses lewat data.gov: https://catalog.data.gov/dataset/pipeline-incident-flagged-files; landing tidak terbuka otomatis)
- Vargas, R. E. V., de Melo Junior, A. J., de Campos Lima, C. B., et al. (2026). 3W Dataset 2.0.0: A realistic and public dataset with rare undesirable real events in oil wells. *Scientific Data, 13*, 949. https://doi.org/10.1038/s41597-026-07225-z
- Veloso, B., Gama, J., Ribeiro, R., & Pereira, P. (2022). *MetroPT: A benchmark dataset for predictive maintenance* [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.6854240
- Venâncio, P. V. A. B., Lisboa, A. C., & Barbosa, A. V. (2022). An automatic fire detection system based on deep convolutional neural networks for low-power, resource-constrained devices. *Neural Computing and Applications*. https://doi.org/10.1007/s00521-022-07467-z (DOI disimpulkan dari URL artikel; D-Fire: https://github.com/gaiasd/DFireDataset)
- UCI Condition Monitoring of Hydraulic Systems: UCI Machine Learning Repository. (n.d.). *Condition monitoring of hydraulic systems* (Dataset ID 447) [Dataset]. https://doi.org/10.24432/C5CW21 (nama penulis tidak dibaca dari metadata; lengkapi dari halaman UCI)
- NEU-DET: sitasi paper asli [TV]; sementara: Kaggle mirror https://www.kaggle.com/datasets/kaustubhdikshit/neu-surface-defect-database (provenance harus dilacak ke paper aslinya sebelum dikutip).

### 9.5 Rencana hasil model preliminary (inferensi, belum dijalankan)
- Opsi tercepat: 3W v2.0.0 dengan windowing dan model tree-based, split per instance/sumur; SDNET2018 dengan transfer learning CNN, split per foto asli. Tidak ada angka performa yang diklaim di dokumen ini.

### Gaps (global)
- Belum dibuka: Crack500, Severstal, GC10-DET, Roboflow, VT corrosion, BSEE, UK HSE, IOGP, CER/AER, Utah FORGE, CUI, gauge, OGI, CO2 corrosion, DAS leak. PHMSA, EGIG detail, D-Fire LICENSE perlu dicek manual oleh tim. Format sitasi UCI dan NEU-DET belum lengkap.

