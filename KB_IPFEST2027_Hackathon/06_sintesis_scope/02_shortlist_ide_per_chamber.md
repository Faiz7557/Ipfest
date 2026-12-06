# Sebelas ide lolos saringan data dan kebaruan

Shortlist ide per chamber untuk abstrak IPFEST 2027 Hackathon, disusun 6 Desember 2026 dari catatan riset di knowledge base ini tanpa riset web baru. Peta masalah yang mendasarinya ada di [01_peta_masalah_dan_scope_feasible.md](01_peta_masalah_dan_scope_feasible.md).

**Cara membaca.** Tanpa tanda berarti angka dibaca peneliti langsung dari sumbernya. **(cuplikan)** berarti hanya dari cuplikan hasil pencarian dan belum boleh dikutip. **(klaim vendor)** berarti angka pemasaran. Urutan ide, "hasil awal 1–2 minggu", dan "bentuk demo final" adalah **penilaian dan usulan penyusun**, bukan fakta dari sumber. Angka dampak adalah angka literatur atau angka masalah, bukan janji hasil tim. Singkatan yang sering muncul: ML (machine learning), SHAP (SHapley Additive exPlanations, cara menjelaskan sumbangan tiap fitur), conformal prediction (cara membuat interval prediksi dengan jaminan cakupan), leave-one-well-out (melatih pada semua sumur kecuali satu, lalu menguji pada sumur yang ditinggalkan).

## Ringkasan

Catatan riset memuat 35 kandidat; sebelas di antaranya lolos dua saringan sekaligus, yaitu ada data publik yang bisa diunduh sekarang dan ada sudut yang belum diisi produk SLB atau juara lomba sebelumnya. Urutan di dalam tiap chamber berubah dari urutan catatan asalnya setelah catatan lain ikut ditimbang: deteksi alat pelindung diri turun karena Pertamina dan SLB sudah menjalankannya, sedangkan inspeksi korosi visual dan tekanan pecah pipa naik karena tidak ditemukan di halaman SLB yang dibaca dan punya unsur rekayasa yang jelas. Tiga ide teratas lintas chamber menurut penilaian penyusun adalah (1) peringatan dini gangguan sumur produksi pada dataset 3W dengan protokol evaluasi yang jujur, (2) prakiraan dan deteksi anomali flaring per lokasi di Indonesia dari data satelit VIIRS dengan lapisan emisi, dan (3) prakiraan produksi hibrida Arps dan ML dengan interval terkalibrasi. Ide pertama paling kuat datanya dan bukti Indonesianya tetapi paling tipis kebaruannya; ide kedua paling baru tetapi paling lemah validasinya. Bukti tidak memutuskan mana yang lebih baik di mata juri; itu bergantung pada seberapa besar juri menimbang kebaruan terhadap ketelitian teknis, dan pada keahlian tim. Semua ide memakai pola yang sama, yang dituntut booklet dan tulisan SLB: baseline rekayasa sebagai titik awal, ML mengoreksi sisanya, validasi pada sumur atau lokasi yang belum dilihat, dan ketidakpastian yang dilaporkan.

## Chamber 1: data paling siap, sehingga pembedanya harus datang dari cara validasi

Urutan catatan asal: litofasies, sonik geser, prakiraan Arps dan ML, lalu deteksi dini 3W. Urutan di sini memindahkan 3W ke Chamber 2 (di sana ia kandidat nomor satu), menurunkan sonik geser karena data kontesnya hanya tiga sumur latih, dan menaikkan prakiraan produksi karena manajemen SLB menyatakan produksi kini lebih dari separuh portofolionya (sumber sekunder berupa transkrip pihak ketiga; lihat [bank angka](03_bank_angka_dan_sitasi.md)).

### 1A. Interpretasi log sumur yang tahu kapan harus menolak menjawab

- **Masalah:** model klasifikasi litofasies yang tampak akurat sering gagal di sumur baru, dan interpreter tidak tahu kapan hasilnya tidak boleh dipercaya.
- **Alur konvensional dan batasnya:** cutoff dan crossplot gamma ray, densitas, dan neutron dengan picking manual; lambat dan subjektif. Baseline ML yang umum memakai pembagian acak yang membocorkan informasi antar sumur.
- **Pendekatan ML dan unsur rekayasa:** gradient boosting (LightGBM atau XGBoost) dengan fitur bermotivasi fisika (gradien terhadap kedalaman, rasio log, fitur tetangga), kalibrasi probabilitas, himpunan conformal, dan zona "abstain" yang diserahkan ke interpreter; SHAP dipakai untuk memeriksa apakah model memakai log yang masuk akal secara petrofisika.
- **Dataset:** FORCE 2020, 118 sumur Laut Utara, lisensi CC BY 4.0, 170 MB, siap hari ini ([Zenodo](https://zenodo.org/records/4351156)). Pasangan untuk regresi properti: SPWLA PDDA 2021, lisensi CC BY-NC-SA, siap hari ini ([GitHub pddasig](https://github.com/pddasig)).
- **Validasi dan metrik:** leave-one-well-out per kelompok sumur; skor matriks penalti FORCE; selisih skor pembagian acak terhadap skor sumur buta; cakupan himpunan conformal; porsi kedalaman yang ditolak.
- **Hasil awal 1–2 minggu:** tabel yang menunjukkan berapa besar skor turun dari pembagian acak ke sumur buta, dan kurva akurasi terhadap porsi yang ditolak.
- **Angka dampak:** di FORCE 2020 juara akhir hanya peringkat 24 di papan terbuka dan skor buta terbaik -0,4690 ([GitHub FORCE](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)); SLB menargetkan tambahan digital pada evaluasi formasi naik dari sekitar 14% ke 60% pada 2030 ([Reuters via SRN News](https://srnnews.com/slb-expects-additional-10-billion-in-annual-digital-spending-by-2030/)). Penghematan waktu interpretasi tidak punya angka bersumber.
- **Melengkapi produk SLB:** lapisan kepercayaan untuk model fondasi log sumur dan Techlog; catatan portofolio menilai SLB mengatasi pergeseran antar lapangan dengan pelatihan ulang manual (penilaian peneliti).
- **Risiko kebaruan:** tinggi. Litologi FORCE termasuk topik yang terlalu sering dipakai; kebaruan hanya dari validasi dan penolakan.
- **Risiko teknis utama:** label FORCE berderau dan hanya "lightly cleaned"; batuan klastik laut Norwegia berbeda dari litologi Indonesia.
- **Bentuk demo final:** unggah berkas log, tampil jalur fasies dengan pita keyakinan dan interval merah "serahkan ke interpreter".

### 1B. Prakiraan produksi hibrida: kurva Arps sebagai dasar, ML mengoreksi sisanya

- **Masalah:** kurva penurunan Arps mengandaikan kondisi operasi tetap, sedangkan ML murni tampak akurat pada data uji tetapi runtuh saat benar-benar memprakirakan ke depan.
- **Alur konvensional dan batasnya:** Arps eksponensial atau hiperbolik per sumur; tidak menangkap perubahan choke, jam operasi, dan injeksi.
- **Pendekatan ML dan unsur rekayasa:** Arps sebagai prior; gradient boosting atau LSTM pada residual dengan fitur operasi; kendala kumulatif yang monoton; conformal adaptif dengan himpunan kalibrasi terpisah.
- **Dataset:** produksi harian Volve, lisensi Equinor Open Data; akses resmi lewat Databricks Marketplace, sehingga perlu registrasi ([Equinor](https://www.equinor.com/energy/volve-data-sharing)); cermin di Hugging Face 16,3 GB ([Hugging Face](https://huggingface.co/datasets/oskrgab/petrodb-raw-volve)). Pasangan untuk uji generalisasi: Sodir FactPages, lisensi NLOD, CSV langsung, tetapi hanya tingkat lapangan ([FactPages](https://factpages.sodir.no/en/field/TableView/Production/Saleable/Monthly)).
- **Validasi dan metrik:** jendela prakiraan buta sesudah periode latih; galat absolut rata-rata dan skor keterampilan terhadap Arps; cakupan interval.
- **Hasil awal 1–2 minggu:** perbandingan Arps, ML murni, dan hibrida pada jendela buta dua atau tiga sumur Volve, dengan cakupan interval yang dicapai.
- **Angka dampak:** pada sumur Volve PF14, galat XGBoost naik dari 34,4 (uji) ke 87,7 (prakiraan) dan cakupan conformal hanya 70,34% terhadap target 95% ([arXiv 2508.14078](https://arxiv.org/html/2508.14078v1)); hampir 90% investasi hulu tahunan dipakai menahan penurunan ([IEA](https://www.iea.org/reports/the-implications-of-oil-and-gas-field-decline-rates/executive-summary)).
- **Melengkapi produk SLB:** masukan bagi AiPSO dan OptiFlow untuk sumur tua minim instrumen; sejalan dengan pernyataan Gassen "By the end of the decade, most global production will come from mature fields," ([SLB](https://www.slb.com/newsroom/features/2026/slb-at-ceraweek-2026)).
- **Risiko kebaruan:** sedang. Prakiraan Volve dengan LSTM terlalu sering dipakai; sudut "evaluasi prakiraan yang jujur dan interval yang benar-benar mencakup" masih jarang.
- **Risiko teknis utama:** sedikit sumur dan satu lapangan; godaan memakai masukan masa depan seperti tekanan dasar sumur terukur.
- **Bentuk demo final:** pilih sumur, tampil prakiraan dengan pita ketidakpastian, garis Arps pembanding, dan dampak ke cadangan serta arus kas dengan simulasi Monte Carlo.

### 1C. Estimasi volume shale, porositas, dan saturasi air: persamaan petrofisika ditambah koreksi ML

- **Masalah:** saturasi air sangat bergantung pada pilihan model (Archie atau model pasir berserpih), sehingga zona produktif bisa terlewat.
- **Alur konvensional dan batasnya:** persamaan Archie dan persamaan Indonesia dengan parameter tetap.
- **Pendekatan ML dan unsur rekayasa:** model memprediksi koreksi terhadap hasil persamaan (pembelajaran residual) dengan target interpretasi atau core; menandai interval "basah menurut Archie tetapi model ragu".
- **Dataset:** SPWLA PDDA 2021, CC BY-NC-SA, siap hari ini ([GitHub pddasig](https://github.com/pddasig)); ringkasan kontes di jurnal Petrophysics (cuplikan, [DOI](https://doi.org/10.30632/pjv65n1-2024a6)).
- **Validasi dan metrik:** galat akar kuadrat rata-rata per properti pada sumur buta; perubahan ketebalan pay bersih.
- **Hasil awal 1–2 minggu:** galat hibrida terhadap baseline pemenang kontes (0,0525 menurut catatan dataset) dan terhadap persamaan saja.
- **Angka dampak:** rentang saturasi air Archie 67,58–90,90% terhadap Waxman-Smits 28,85–87,30% pada reservoir produktif ([UGM](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1663175); status baca tidak terkonfirmasi di catatan). Kasus SLB di Pertamina Hulu Mahakam: korelasi sumur buta 0,69 terhadap 0,54 (klaim vendor, [SLB](https://www.slb.com/resource-library/case-study-with-navigation/so/pertamina-hulu-mahakam-utilizes-machine-learning-to-reduce-property-modeling)).
- **Melengkapi produk SLB:** "Petrophysics advisor" di katalog Tela dan Techlog.
- **Risiko kebaruan:** sedang; SLB sudah mengerjakan pemodelan properti dengan ML di Indonesia.
- **Risiko teknis utama:** label adalah interpretasi orang lain, bukan kebenaran; tidak ada data publik resistivitas rendah Indonesia, jadi cerita "pay terlewat di Indonesia" tidak bisa dibuktikan.
- **Bentuk demo final:** tampilan log dengan kurva persamaan, kurva terkoreksi, dan bendera zona ragu.

### 1D. Prediksi laju pengeboran lintas sumur dengan fitur energi mekanik spesifik

- **Masalah:** pemilihan beban pada mata bor, putaran, dan laju alir bergantung pengalaman driller; model klasik perlu kalibrasi per formasi.
- **Alur konvensional dan batasnya:** model Bourgoyne-Young atau Bingham dan pemantauan energi mekanik spesifik.
- **Pendekatan ML dan unsur rekayasa:** random forest atau gradient boosting dengan fitur energi mekanik spesifik tertinggal; rekomendasi parameter hanya di dalam batas operasi.
- **Dataset:** Utah FORGE 58-32, 1,24 MB, CC BY 4.0, siap hari ini ([GDR 1113](https://gdr.openei.org/submissions/1113)); uji alih ke sumur 16A(78)-32, 113 MB ([GDR 1283](https://gdr.openei.org/submissions/1283)).
- **Validasi dan metrik:** latih di satu sumur, uji di sumur lain; galat persentase absolut rata-rata laju pengeboran. Bukan klaim kenaikan laju.
- **Hasil awal 1–2 minggu:** model laju pengeboran berjalan dalam hitungan hari (penilaian catatan dataset).
- **Angka dampak:** uji lapangan Permian 19–33% terhadap footage kontrol (status baca tidak terkonfirmasi, [Oil & Gas Journal](https://www.ogj.com/drilling-production/article/14206503/machine-learning-ai-enhances-permian-basin-drilling)); adopsi pengeboran otonom baru sekitar 3% ([Reuters via SRN News](https://srnnews.com/slb-expects-additional-10-billion-in-annual-digital-spending-by-2030/)).
- **Melengkapi produk SLB:** advisor di samping DrillOps.
- **Risiko kebaruan:** tinggi. Juara ReEnergize 2025 dari ITB sudah memakai prediksi laju pengeboran pada data Utah FORGE ([ITB](https://itb.ac.id/news/itb-student-team-wins-national-competition-with-innovation-to-improve-geothermal-drilling-efficiency-using-machine-learning/62661)).
- **Risiko teknis utama:** optimasi tidak bisa divalidasi tanpa pengeboran nyata; batuan granit panas bumi bukan sedimen minyak dan gas.
- **Bentuk demo final:** penggeser parameter pengeboran dengan prediksi laju dan peringatan batas.

## Chamber 2: satu dataset nyata yang kuat, sisanya harus jujur sebagai analog

Urutan catatan asal: 3W, alat pelindung diri, korosi visual, risiko insiden pipa, tekanan pecah. Urutan di sini menurunkan alat pelindung diri ke posisi terakhir karena catatan SLB memasukkannya ke daftar "hindari" (Site safety advisor) dan catatan Indonesia menunjukkan Pertamina sudah memakai Intelligent CCTV; tekanan pecah naik karena datanya berlisensi paling bersih dan unsur fisikanya paling jelas.

### 2A. Peringatan dini gangguan sumur produksi dengan alarm palsu yang dilaporkan

- **Masalah:** kejadian seperti hidrat, penutupan katup pengaman bawah permukaan yang tidak semestinya, dan ketidakstabilan aliran baru terlihat setelah produksi terganggu.
- **Alur konvensional dan batasnya:** batas alarm tetap per sensor dan pengamatan operator; rawan banjir alarm.
- **Pendekatan ML dan unsur rekayasa:** fitur jendela geser dengan gradient boosting sebagai baseline kuat dan LSTM sebagai pembanding; fitur berbasis fisika (selisih tekanan di choke, tren suhu terhadap kondisi pembentukan hidrat); SHAP per alarm.
- **Dataset:** 3W v2.0.0 dari Petrobras, 2.228 instance, 42 sumur nyata, 27 variabel, 1 Hz, CC BY 4.0, 1,74 GB, siap hari ini ([arXiv 2507.01048](https://arxiv.org/html/2507.01048v1); [GitHub petrobras/3W](https://github.com/petrobras/3W)).
- **Validasi dan metrik:** leave-one-well-out pada instance nyata; F1 per kelas kejadian; waktu peringatan sebelum kejadian mapan; alarm palsu per sumur per hari.
- **Hasil awal 1–2 minggu:** selisih F1 antara pembagian acak dan leave-one-well-out, serta kurva alarm palsu terhadap waktu peringatan untuk dua atau tiga kelas kejadian.
- **Angka dampak:** Indonesia mencatat 859 unplanned shutdown pada 2023 dengan potensi kehilangan 8.157 barel per hari ([Dunia Energi](https://www.dunia-energi.com/?p=61257)); studi Medco pada 19 sumur menyebut potensi 17.000 barel per tahun atau US$2,1 juta per tahun ([IPA 2025](https://www.ipa.or.id/en/publications/revolutionizing-failure-detection-with-machine-learning)). Catatan Chamber 2 menulis "sekitar 800" untuk 2023 dari CNBC Indonesia; angka 859 dari Dunia Energi lebih spesifik dan lebih kuat.
- **Melengkapi produk SLB:** OptiSite mengklaim "predicted 88 percent of failures with up to 21 days warning" tanpa menyebut alarm palsu ([SLB](https://www.slb.com/news-and-insights/newsroom/updates/2025/tech-spotlight-slb-launches-industry-first-ai-solution-for-entire-production-networks)); ide ini menawarkan protokol evaluasi yang bisa dipasang pada Agora Lift operations advisor.
- **Risiko kebaruan:** tinggi pada topik, rendah pada protokol. Peneliti Indonesia sudah menerbitkan LSTM dengan F1 92% pada 3W ([SCOG 2025](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/view/1819)); yang belum umum adalah evaluasi per sumur dan pelaporan alarm palsu, yang didukung audit November 2026 (akurasi 93,3% menjadi 59,1%, [arXiv 2611.19965](https://arxiv.org/abs/2611.19965)).
- **Risiko teknis utama:** 65,90% nilai variabel hilang dan 9,77% membeku; data simulasi tanpa derau; jumlah sumur per kelas kejadian belum diperiksa.
- **Bentuk demo final:** pemutaran ulang data sensor dengan alarm yang muncul, alasan alarm, dan perkiraan produksi tertunda yang terhindar.
- **Catatan lintas chamber:** ide yang sama bisa diajukan di Chamber 1 sebagai pemantauan sumur atau menjadi dasar ide 3B.

### 2B. Inspeksi korosi dari foto dengan tingkat keparahan yang mengarahkan urutan inspeksi

- **Masalah:** temuan korosi dari inspeksi visual manual lambat, tidak seragam antar inspektur, dan tidak langsung menjadi urutan prioritas.
- **Alur konvensional dan batasnya:** inspeksi visual manual dan analisis risiko sesuai Peraturan Menteri ESDM 32/2021 ([BPK](https://peraturan.bpk.go.id/Details/215446/permen-esdm-no-32-tahun-2021)).
- **Pendekatan ML dan unsur rekayasa:** segmentasi citra dan klasifikasi tingkat keparahan; luas area terkorosi menjadi masukan peringkat risiko inspeksi.
- **Dataset:** hanya analog. SDNET2018 (retak beton, CC BY 4.0, 504 MB, [DOI](https://doi.org/10.15142/T3TD19)); NEU-DET (cacat pelat baja, cermin Kaggle berlisensi "Unknown", [Kaggle](https://www.kaggle.com/datasets/kaustubhdikshit/neu-surface-defect-database)).
- **Validasi dan metrik:** uji lintas dataset; ketepatan segmentasi; F1 per tingkat keparahan.
- **Hasil awal 1–2 minggu:** model segmentasi dasar dan uji lintas dataset yang menunjukkan penurunan kinerja di luar domain latih.
- **Angka dampak:** fasilitas ONWJ berasal dari 1966 ([Katadata](https://katadata.co.id/amp/berita/energi/6628cea75ec18/skk-migas-akui-kinerja-sektor-migas-belum-optimal-ini-penyebabnya)); 50% fatalitas hulu terjadi saat inspeksi dan pemeliharaan ([Ditjen Migas](https://migas.esdm.go.id/post/dirtekling-serukan-penguatan-komitmen-keselamatan-pada-forkom-keselamatan-migas-2025)). Biaya korosi global US$2,5 triliun hanya dari cuplikan; jangan dikutip sebelum dicek.
- **Melengkapi produk SLB:** visi komputer untuk inspeksi visual tidak ditemukan di halaman OptiSite yang dibaca; sejalan dengan "We should aim for fully unmanned production platforms." ([SLB](https://www.slb.com/newsroom/features/2026/slb-at-ceraweek-2026)).
- **Risiko kebaruan:** sedang; deteksi korosi dengan jaringan konvolusi generik terlalu sering dipakai, sehingga pembedanya harus pada kaitan ke prioritas inspeksi.
- **Risiko teknis utama:** tidak ada data minyak dan gas; label keparahan subjektif dan tidak setara antar dataset.
- **Bentuk demo final:** unggah foto, tampil area korosi, tingkat keparahan, dan daftar prioritas inspeksi. Ini opsi yang paling terlihat untuk demo.

### 2C. Tekanan pecah pipa terkorosi: kode standar ditambah koreksi ML dan interval

- **Masalah:** kode penilaian pipa terkorosi bersifat konservatif, sehingga perbaikan bisa dilakukan terlalu dini; sebaliknya prediksi yang tidak konservatif berbahaya.
- **Alur konvensional dan batasnya:** ASME B31G dan DNV-RP-F101, yang terdokumentasi konservatif (cuplikan, [Springer 2025](https://link.springer.com/10.1007/s42452-025-07391-6)).
- **Pendekatan ML dan unsur rekayasa:** model residual, yaitu ML memprediksi koreksi atas hasil B31G atau DNV; conformal prediction untuk interval; pelaporan porsi prediksi yang tidak konservatif.
- **Dataset:** Mendeley Data 77t4k43y7g, 102 uji pecah dan 351 simulasi elemen hingga, lisensi CC0, siap hari ini ([Mendeley Data](https://data.mendeley.com/datasets/77t4k43y7g)).
- **Validasi dan metrik:** uji silang yang memisahkan uji fisik dari simulasi; galat persentase; cakupan interval; porsi prediksi tidak konservatif.
- **Hasil awal 1–2 minggu:** perbandingan B31G, DNV, ML murni, dan hibrida pada uji fisik, dengan interval.
- **Angka dampak:** kebocoran pipa gas TGI 2 Januari 2026 menjatuhkan produksi Rokan ke 50–60 ribu barel per hari ([Petromindo](https://www.petromindo.com/news/article/rokan-block-output-drops-to-50-60-kbopd-after-gas-pipeline-leak)) dan total kehilangan Rokan 2026 sekitar 4–5 juta barel ([Katadata](https://katadata.co.id/amp/berita/energi/6a9574a5e43b6/bahlil-targetkan-lifting-minyak-capai-612-ribu-barel-per-hari-pada-2027)). Penyebab teknis kebocoran itu tidak dipublikasikan, jadi kaitannya dengan korosi tidak boleh diklaim.
- **Melengkapi produk SLB:** OptiSite pipeline integrity memodelkan pertumbuhan korosi dari data inspeksi in-line; ide ini mengisi langkah sesudahnya, yaitu keputusan perbaikan dengan ketidakpastian.
- **Risiko kebaruan:** rendah–sedang; pembanding literatur ada (cuplikan) tetapi tidak ada preseden lomba di catatan.
- **Risiko teknis utama:** data kecil dan heterogen; demo kurang visual.
- **Bentuk demo final:** masukkan geometri cacat, tampil tekanan aman menurut kode, prediksi terkoreksi dengan interval, dan keputusan perbaiki atau pantau.

### 2D. Deteksi alat pelindung diri dan zona bahaya dari kamera

- **Masalah:** pelanggaran aturan keselamatan baru tercatat setelah insiden.
- **Alur konvensional dan batasnya:** pengawasan manual dan indikator tertinggal.
- **Pendekatan ML dan unsur rekayasa:** deteksi objek untuk orang dan alat pelindung diri; logika poligon zona bahaya yang aktif saat peralatan bergerak. Unsur rekayasa lemah.
- **Dataset:** SH17, 8.099 citra dari manufaktur, CC BY-NC-SA ([GitHub SH17](https://github.com/ahmadmughees/SH17dataset)).
- **Validasi dan metrik:** ketepatan rata-rata per kelas; recall pelanggaran; peringatan palsu per jam.
- **Hasil awal 1–2 minggu:** detektor dasar pada SH17.
- **Angka dampak:** 52 fatalitas pada 2025 dan 85% melibatkan pelanggaran Life-Saving Rules ([IOGP](https://www.iogp.org/blog/oil-and-gas-safety/safety-directorate-reflections/monthly-reflections-june-2026/)); 8 kecelakaan fatal di Indonesia sampai awal November 2025 ([Ditjen Migas](https://migas.esdm.go.id/post/dirtekling-serukan-penguatan-komitmen-keselamatan-pada-forkom-keselamatan-migas-2025)).
- **Melengkapi produk SLB:** hampir tidak; Agora Site safety advisor sudah mendeteksi perilaku tidak aman.
- **Risiko kebaruan:** tinggi; Pertamina sudah memakai Intelligent CCTV ([detikFinance](https://finance.detik.com/energi/d-8204401/inovasi-digital-di-industri-migas-dipandang-langkah-positif-untuk-efisiensi)).
- **Risiko teknis utama:** kesenjangan domain antara data manufaktur dan lingkungan minyak dan gas; privasi.
- **Bentuk demo final:** video dengan kotak deteksi dan peringatan zona. Mudah didemokan, sulit dibedakan.

## Chamber 3: ruang paling kosong, dengan kebenaran lapangan paling tipis

Urutan catatan asal: prakiraan flare bulanan dan risiko melampaui batas regulasi, model pengganti intensitas karbon, lalu peringatan dini trip kompresor. Urutan di sini mempertahankan flaring per lokasi di atas tetapi mengecilkannya ke resolusi tahunan (catatan dataset menemukan data bebas hanya tahunan), dan menaikkan trip kompresor ke posisi kedua karena catatan penutup celah SLB menunjukkan itulah celah yang paling jelas di portofolio SLB.

Satu temuan baru mengubah bobot ide metana. Data IEA yang dibaca langsung menunjukkan metana minyak dan gas Indonesia didominasi venting (540,89 kt, 63%), bukan kebocoran fugitive (212,15 kt, 25%); opsi pengurangan terbesar adalah unit pemulihan uap (133,72 kt), bukan survei kebocoran (75,39 kt untuk survei triwulanan) ([IEA Methane Tracker](https://www.iea.org/data-and-statistics/data-tools/methane-tracker)). Penilaian penyusun: ide yang berfokus pada deteksi kebocoran menyasar bagian yang lebih kecil dari masalah Indonesia.

### 3A. Prakiraan dan deteksi anomali flaring per lokasi di Indonesia dari data satelit

- **Masalah:** volume flaring dilaporkan manual oleh operator, dan regulator mengakui belum ada sistem pelaporan emisi terintegrasi ([Ditjen Migas](https://migas.esdm.go.id/post/Potensi-Gas-Nasional-Meningkat-Ditjen-Migas-Dorong-Penguatan-Manajemen-Emisi-Metana)).
- **Alur konvensional dan batasnya:** laporan periodik operator dan estimasi teknik; estimasi satelit tahunan Bank Dunia; prakiraan persistensi (tahun depan sama dengan tahun ini).
- **Pendekatan ML dan unsur rekayasa:** gradient boosting pada volume tahun-lokasi berikutnya dari nilai tertinggal, jumlah deteksi, dan fraksi langit cerah; deteksi lokasi yang menyimpang dari tren; konversi volume ke emisi dengan efisiensi pembakaran yang dijadikan rentang, bukan angka tunggal. Unsur rekayasa datang dari neraca gas dan efisiensi flare.
- **Dataset:** catatan lokasi flare tahunan VIIRS Nightfire, 27.229 lokasi hulu selama 2012–2025, 27,8 MB, CC BY-NC 4.0, siap hari ini; Indonesia 237–298 lokasi aktif per tahun ([Zenodo](https://zenodo.org/records/23091822)). Pasangan: berkas Excel Bank Dunia per negara dan per lokasi; lisensi tidak dinyatakan dan isinya belum dibuka peneliti ([World Bank](https://www.worldbank.org/en/programs/gasflaringreduction/global-flaring-data)).
- **Validasi dan metrik:** latih pada lokasi di luar Indonesia, uji pada lokasi Indonesia tahun 2023–2025; galat terhadap persistensi; cakupan interval.
- **Hasil awal 1–2 minggu:** profil flaring Indonesia per lokasi (jumlah lokasi, konsentrasi volume pada lokasi terbesar, tren 2012–2025) dan skor model terhadap persistensi. Catatan lanskap menilai temuan awal bisa keluar dalam hitungan hari.
- **Angka dampak:** flaring global 167 bcm pada 2025 senilai sekitar US$54 miliar ([World Bank](https://www.worldbank.org/en/news/press-release/2026/06/23/global-gas-flaring-rises-energy-security)); Indonesia 0,794 bcm pada 2025 menurut VIIRS dan 1,711 bcm versi kalibrasi Cedigaz ([Zenodo](https://zenodo.org/records/23091822)); flare nyata hanya menghancurkan 91,1% metana, bukan 98% yang biasa diasumsikan ([Stanford](https://eao.stanford.edu/publications/journal-articles/inefficient-and-unlit-natural-gas-flares-both-emit-large-quantities)).
- **Melengkapi produk SLB:** lapisan penyaringan tingkat negara di hulu Emissions advisor (yang memantau flare dari video per lokasi) dan Methane Digital Platform (yang menelan data pihak ketiga).
- **Risiko kebaruan:** rendah; tidak ada preseden juara di catatan.
- **Risiko teknis utama:** tidak ada kebenaran lapangan per lokasi; VIIRS sangat bias untuk flare kecil (rasio median 0,06 pada kelas terkecil, [Brandt 2020](https://iopscience.iop.org/article/10.1088/2515-7620/ab8e17)); fraksi langit cerah Indonesia hanya 0,11–0,36; data tahunan tidak bisa menguji batas enam bulanan Permen ESDM 17/2021; tidak memakai "operational parameters" yang disebut case.
- **Bentuk demo final:** peta lokasi flare Indonesia dengan tren, prakiraan, bendera anomali, dan estimasi emisi.

### 3B. Peringatan dini trip kompresor sebagai pendahulu flaring non-rutin

- **Masalah:** trip kompresor memaksa gas dibakar; satu kejadian memicu flaring 1–10 jam (cuplikan, [JPT](https://jpt.spe.org/integrated-machine-learning-and-big-data-analytics-helps-prevent-events-that-could-lead-to-flaring)).
- **Alur konvensional dan batasnya:** alarm ambang sistem kontrol; model komponen utama yang tidak adaptif menangkap sekitar 70% kejadian dengan banyak alarm palsu (cuplikan).
- **Pendekatan ML dan unsur rekayasa:** deteksi anomali multivariat dengan penanganan pergeseran; prediksi waktu menuju trip; atribusi penyebab dengan SHAP; konversi trip terhindar menjadi jam flaring dan emisi dengan asumsi yang ditulis terbuka.
- **Dataset:** tidak ada dataset kejadian flaring berlabel di mana pun. Analog: tantangan trip kompresor Shell, 131.904 baris kali 405 kolom, lisensi belum terverifikasi (cuplikan, [GitHub](https://github.com/aihack20/shell_challenge)); MetroPT-3, CC BY 4.0, hanya 4 kejadian ([Zenodo](https://zenodo.org/api/records/6854240)); 3W untuk gangguan sumur.
- **Validasi dan metrik:** pembagian berdasarkan waktu; recall pada tingkat alarm palsu tetap; waktu peringatan; jam flaring terhindar (simulasi).
- **Hasil awal 1–2 minggu:** kurva recall terhadap alarm palsu pada data analog dan satu contoh atribusi penyebab.
- **Angka dampak:** Peraturan Menteri ESDM 17/2021 membatasi flaring rutin lapangan minyak paling banyak 2 MMSCFD rata-rata harian enam bulan ([Ditjen Migas](https://www.migas.esdm.go.id/post/optimalisasi-pemanfaatan-sumber-energi-pemerintah-teken-aturan-tentang-pelaksanaan-pengelolaan-gas-suar-pada-kegiatan-usaha-migas)); SLB sendiri menulis "unplanned shutdown can force flaring" ([SLB Insights](https://www.slb.com/insights/3-ways-ai-advances-health-safety-and-sustainability-in-the-energy-industry)).
- **Melengkapi produk SLB:** mengisi celah yang dicatat peneliti: SLB punya prakiraan flaring dengan simulator pengganti dan pemantauan flare dari video, tetapi peringatan dini kejadian flaring berbasis data tidak ditemukan.
- **Risiko kebaruan:** rendah terhadap SLB; sedang terhadap lomba lain karena deteksi anomali peralatan sudah umum.
- **Risiko teknis utama:** hubungan dari trip ke volume flare harus diasumsikan; tumpang tindih dengan Chamber 2 sehingga sudut emisi harus tegas; lisensi data analog belum jelas.
- **Bentuk demo final:** panel sensor kompresor dengan hitung mundur risiko trip, penyebab utama, dan emisi yang terhindar.

### 3C. Model pengganti intensitas karbon per barel dengan ketidakpastian dan prakiraan sepanjang umur lapangan

- **Masalah:** intensitas karbon per barel dihitung dengan model lembar kerja yang butuh banyak masukan dan lambat untuk portofolio atau skenario.
- **Alur konvensional dan batasnya:** menjalankan OPGEE (Oil Production Greenhouse Gas Emissions Estimator) per lapangan, atau faktor emisi inventaris.
- **Pendekatan ML dan unsur rekayasa:** bangkitkan data sintetis dengan menyapu parameter OPGEE (rasio air-minyak, rasio gas-minyak, rasio flaring, kedalaman, umur); latih model pengganti; SHAP untuk pendorong utama; interval; lalu prakirakan intensitas sepanjang kurva penurunan produksi.
- **Dataset:** OPGEE v3.0b, berkas Excel bermakro; lisensi belum terkonfirmasi; label adalah keluaran model ([Stanford](https://eao.stanford.edu/research-project/opgee-oil-production-greenhouse-gas-emissions-estimator)). Jangkar: tujuh aset Indonesia di basis data RMI, berhak cipta penuh dan tidak boleh diambil otomatis ([RMI](https://ociplus.rmi.org/supply-chain/country/IDN)).
- **Validasi dan metrik:** galat terhadap OPGEE pada data tahan; kalibrasi interval; percepatan waktu hitung.
- **Hasil awal 1–2 minggu:** model pengganti pada beberapa ribu baris sintetis dan peringkat pendorong intensitas.
- **Angka dampak:** studi global mencakup 8.966 lapangan di 90 negara ([Stanford](https://eao.stanford.edu/publications/journal-articles/global-carbon-intensity-crude-oil-production-new-data-enable-targeted)); preseden model pengganti yang "1e+5 times faster than the Excel-based OPGEE" ([arXiv 2401.10170](https://arxiv.org/abs/2401.10170)); Peraturan Presiden 110/2025 memasukkan sub-sektor minyak dan gas ke sistem gas rumah kaca nasional ([Ashurst](https://www.ashurstperkinscoie.com/en/insights/major-overhaul-of-indonesias-carbon-regulatory-framework/)). Rata-rata global 10,3 g CO2e/MJ hanya dari cuplikan.
- **Melengkapi produk SLB:** prakiraan intensitas karbon per barel tidak ditemukan di materi SLB yang dibaca; Digital Sustainability memprakirakan emisi tingkat aset.
- **Risiko kebaruan:** sedang; model pengganti OPGEE sudah ada di literatur, jadi nilai tambah harus dari ketidakpastian dan prakiraan.
- **Risiko teknis utama:** model hanya meniru model; tidak ada data ukur; masukan lapangan Indonesia langka.
- **Bentuk demo final:** penggeser parameter lapangan dengan intensitas karbon, pendorong utama, dan lintasan sampai akhir umur lapangan. Paling kuat bila digabung sebagai lapisan di atas 3A.

### 3D. Peringkat risiko untuk memprioritaskan survei kebocoran metana

- **Masalah:** survei seragam memeriksa semua komponen padahal emisi sangat terkonsentrasi.
- **Alur konvensional dan batasnya:** jadwal survei pencitraan gas optik yang seragam.
- **Pendekatan ML dan unsur rekayasa:** model peringkat peluang suatu lokasi menjadi pemancar besar dari atributnya; dievaluasi sebagai kebijakan inspeksi.
- **Dataset:** katalog plume publik digabung data infrastruktur publik; tidak ada data tingkat komponen; ketersediaan belum diverifikasi peneliti.
- **Validasi dan metrik:** recall pada k lokasi teratas; emisi ditemukan per kunjungan dibanding acak.
- **Hasil awal 1–2 minggu:** tidak pasti; penggabungan spasial plume ke infrastruktur harus selesai dahulu.
- **Angka dampak:** 0,05–1,66% lokasi sumur menyumbang 50–79% emisi ([Stanford](https://eao.stanford.edu/publications/journal-articles/us-oil-and-gas-system-emissions-nearly-one-million-aerial-site)); di PT Badak NGL lebih dari 247 kebocoran signifikan dari 21.000 komponen, balik modal 4 bulan ([World Bank](https://www.worldbank.org/en/news/feature/2026/06/02/where-the-gas-went-fixing-leaks-to-boost-savings-and-energy-security-in-indonesia)).
- **Melengkapi produk SLB:** lapisan prioritas sebelum survei kebocoran SLB.
- **Risiko kebaruan:** rendah.
- **Risiko teknis utama:** label bias oleh cakupan survei; kejadian singkat (median sekitar 2,4 jam, [Cusworth 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936207)); menyasar porsi fugitive yang lebih kecil daripada venting di Indonesia.
- **Bentuk demo final:** peta lokasi dengan skor risiko dan rute survei.

## Peringkat lintas chamber: tiga teratas berbeda sifat risikonya

Peringkat ini penilaian penyusun. Kriterianya: kesiapan data, kekuatan bukti masalah di Indonesia, ruang kebaruan terhadap SLB dan juara sebelumnya, kejelasan unsur rekayasa, peluang hasil awal dalam 1–2 minggu, dan alih ke babak final.

| Peringkat | Ide | Data | Bukti Indonesia | Kebaruan | Unsur rekayasa | Alasan singkat |
|---|---|---|---|---|---|---|
| 1 | 2A Peringatan dini gangguan sumur (3W) | Nyata, siap | Paling kuat (859 shutdown; Rokan 2026) | Tipis pada topik, ada pada protokol | Sedang–kuat | Satu-satunya ide dengan data minyak dan gas nyata berlabel sekaligus bukti Indonesia terbaru; bisa disudutkan ke tiga chamber; hasil awal cepat |
| 2 | 3A Flaring per lokasi Indonesia (VIIRS), dengan lapisan 3C | Nyata Indonesia, tahunan | Kuat pada celah pelaporan | Paling lebar | Sedang | Satu-satunya ide dengan data Indonesia nyata dan tanpa preseden; kalah pada validasi dan alih ke final |
| 3 | 1B Prakiraan produksi hibrida | Perlu registrasi | Kuat (target lifting meleset) | Sedang | Kuat (Arps) | Paling dekat dengan ilmu perminyakan dan domain final; literatur sudah menunjukkan celah evaluasi yang bisa diisi |
| 4 | 1A Log sumur dengan penolakan | Nyata, siap | Lemah (data Norwegia) | Tipis | Sedang | Data dan pembanding terbaik; risiko terlihat generik |
| 5 | 2C Tekanan pecah pipa hibrida | Kecil, lisensi bersih | Sedang (pipa tua; penyebab TGI tidak diketahui) | Sedang | Paling kuat (B31G, DNV) | Pola "kode ditambah ML" paling rapi; demo kurang menarik |
| 6 | 3B Trip kompresor sebagai pendahulu flaring | Analog, lisensi belum jelas | Sedang | Lebar terhadap SLB | Sedang | Paling sesuai kalimat case; rantai ke emisi berupa asumsi |
| 7 | 2B Inspeksi korosi visual | Analog bukan minyak dan gas | Sedang (aset tua) | Sedang | Lemah–sedang | Demo paling terlihat; klaim hanya alih domain |
| 8 | 3C Model pengganti intensitas karbon | Label keluaran model | Lemah | Sedang | Kuat (OPGEE) | Lebih baik sebagai lapisan 3A daripada ide utama |
| 9 | 1C Petrofisika hibrida | Nyata, siap, non-komersial | Lemah | Sedang | Kuat | Label bukan kebenaran; cerita Indonesia tidak terbukti |
| 10 | 1D Laju pengeboran lintas sumur | Nyata, siap | Lemah | Tipis (sudah juara lomba lain) | Kuat | Optimasi tidak bisa divalidasi |
| 11 | 2D Alat pelindung diri | Analog | Kuat | Paling tipis | Lemah | Sudah dipakai Pertamina dan SLB |
| 12 | 3D Prioritas survei kebocoran | Belum terverifikasi | Sedang | Lebar | Lemah | Data tidak siap; menyasar porsi kecil masalah Indonesia |

Yang tidak diputuskan bukti: urutan peringkat 1 dan 2. Bila juri menimbang seperti rubrik kompetisi SLB 2023 (55% teknis dan arsitektur, 10% originalitas, [SLB](https://www.slb.com/events/slb-machine-learning-innovation-competition-2023)), ide 2A lebih aman. Bila juri IPFEST memberi bobot besar pada innovation dan relevansi Indonesia, ide 3A lebih menonjol. Catatan riset tidak memuat rubrik rinci IPFEST 2027 selain empat unsur Content (conciseness, relevance, comprehensiveness, innovation).

Satu gabungan layak dipertimbangkan (penilaian penyusun): 2A sebagai mesin, dengan narasi dampak yang menghitung produksi tertunda dan flaring yang terhindar. Ini memakai jembatan lintas chamber tanpa menambah data baru, tetapi abstrak tetap harus memilih satu chamber.

## Pertanyaan terbuka yang harus dijawab tim sebelum memilih

1. **Keahlian tim.** Siapa yang kuat di deret waktu, citra, atau statistik? Peringkat di atas belum memperhitungkannya.
2. **Jumlah sumur per kelas kejadian di 3W.** Leave-one-well-out hanya bermakna bila tiap kelas muncul di beberapa sumur; ini belum diperiksa di catatan.
3. **Isi berkas VIIRS dan Excel Bank Dunia untuk Indonesia.** Peneliti hanya membuka halaman muka, belum berkasnya. Tim perlu mengunduh dan memeriksa baris Indonesia sebelum mengandalkan ide 3A.
4. **Lisensi non-komersial.** VIIRS (CC BY-NC), PDDA 2021 (CC BY-NC-SA), dan SH17 (CC BY-NC-SA) melarang pemakaian komersial. Apakah lomba berhadiah dengan mitra korporat dianggap komersial tidak dibahas di catatan.
5. **Jalur akses Volve.** Akses resmi lewat Databricks; lisensi cermin Kaggle belum terbaca.
6. **Sebelas entri katalog Tela yang belum terbaca**, dan makalah SLB 2024–2026 di OnePetro untuk topik yang dipilih, sebelum menulis klaim "melengkapi".
7. **Apakah pilihan chamber mengikat domain babak final.** Catatan lomba menilai case final kemungkinan berbeda dari ide abstrak, tetapi ini dugaan.
8. **Tanggal rilis case final.** Tiga sumber menulis tiga rentang: 20–26 Januari, 20–27 Januari, dan 20–26 Februari.
9. **Apakah abstrak boleh menyebut nama produk SLB.** Catatan menyarankan selaras dengan alur kerja mitra tanpa nada promosi; cakupan aturan anonimitas perlu dibaca ulang di [peta lomba](../00_lomba_dan_case/01_peta_lomba.md).
10. **Konversi satuan untuk ide 3A.** Menghubungkan volume VIIRS (bcm per tahun) dengan batas regulasi (MMSCFD) memerlukan konversi yang belum dilakukan di catatan.

Angka siap kutip untuk semua ide ada di [03_bank_angka_dan_sitasi.md](03_bank_angka_dan_sitasi.md). Profil mitra ada di [../01_mitra_SLB/00_ringkasan_SLB.md](../01_mitra_SLB/00_ringkasan_SLB.md). Templat abstrak ada di [../00_lomba_dan_case/03_template_abstrak_dan_checklist.md](../00_lomba_dan_case/03_template_abstrak_dan_checklist.md).
