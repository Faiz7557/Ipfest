# Lanskap Teknis ML untuk Upstream Optimization (Chamber 1 IPFEST 2027) dan Kandidat Masalah

Catatan riset, disusun 2026-12-06. Konteks case: Chamber 1 "Digitalized Upstream Optimization & Integrated Smart Field Management", partner SLB. Booklet menekankan: "Rather than pursuing model complexity for its own sake, participants are expected to integrate engineering understanding with AI-powered approaches" dan menyebut tiga contoh eksplisit: "machine learning models for well log interpretation and reservoir characterization, AI-powered drilling optimizers that improve rate of penetration (ROP) and reduce non productive time (NPT), or production forecasting and optimization tools" (sumber: booklet lokal `00_lomba_dan_case/sumber_asli/booklet_preliminary_case.txt`). Deadline abstrak: 5 Januari 2027 23:59 GMT+7, artinya sisa waktu sekitar 4 minggu dari tanggal catatan ini, bukan 6 minggu.

Legenda tingkat verifikasi (dipakai di setiap butir):
- **[T]** = halaman sumber dibuka dan angkanya dibaca langsung.
- **[C]** = hanya dari cuplikan hasil pencarian; halaman belum dibuka. Wajib dicek sebelum dikutip di abstrak.
- **[I]** = dari ingatan peneliti (referensi klasik/DOI); belum diverifikasi daring pada sesi ini.

Keterbatasan sesi: kuota web search habis di tengah riset (batas bersama semua agen). Beberapa topik tidak sempat dicari dan ditulis di bagian Gaps: hazard pemboran Indonesia, seismic foundation model, time-series foundation model untuk produksi, stick-slip/rig-state, workover candidate selection, detail dataset FORCE.

---

## 1. Well logs dan reservoir characterization

### Takeaway
Pada benchmark publik dengan blind well, skor terbaik jauh lebih rendah daripada klaim paper random-split: F1 terbaik SEG 2016 hanya 0.6388 (baseline SVM 0.427) dan FORCE 2020 "tidak ada tim yang jauh di atas 80%"; pemenangnya hampir selalu gradient boosting dengan feature engineering berbasis fisika, bukan deep learning. Foundation model untuk log (2025) baru mencapai 74-78% akurasi litologi lintas sumur dan belum punya uncertainty quantification, sehingga celah yang realistis untuk tim mahasiswa adalah validasi yang jujur (blind well), fitur fisika, dan uncertainty, bukan arsitektur baru.

### Cited Findings

**Workflow konvensional dan keterbatasannya**
- Dasar saturasi air konvensional adalah persamaan Archie (1942) untuk clean sand; untuk shaly sand dipakai Waxman-Smits (1968), Simandoux, Indonesia equation (Poupon-Leveaux), Dual Water [I] — [Archie 1942, DOI 10.2118/942054-G](https://doi.org/10.2118/942054-G); [Waxman & Smits 1968, DOI 10.2118/1863-A](https://doi.org/10.2118/1863-A).
- Archie tidak memperhitungkan konduktivitas clay sehingga Sw bisa overestimate pada low-resistivity pay; paper Trisakti 2025 menyebut Talang Akar (South Sumatra) sebagai unit low-resistivity yang menonjol [C] — [Trisakti JEESET](https://e-journal.trisakti.ac.id/index.php/jeeset/article/view/22328/12628).
- Contoh kuantitatif ketergantungan pada pilihan model: pada Galaksi Field (Talang Akar, Asri Basin) Waxman-Smits memberi Sw 28.85-87.30% vs Archie 67.58-90.90% pada reservoir yang terbukti produktif [C; pemetaan URL ke tesis UGM belum pasti] — [UGM ETD](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1663175), kandidat lain [UGM ETD](https://etd.repository.ugm.ac.id/penelitian/detail/248532).
- Studi lain pada reservoir tipe Talang Akar justru menilai Sw Waxman-Smits "optimistic" (0.27-0.51), jadi hasil bertentangan antar studi dan pilihan model shaly-sand sangat menentukan [C] — [UGM ETD](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1535425).
- Paper IPA (offshore Indonesia): perbedaan MWD vs wireline resistivity di shaly-sand; koreksi dual laterolog "led to errors in water saturation (Sw) of over 10 per cent" [C] — [IPA archive, datapages](https://archives.datapages.com/data/ipa/data/024/024002/181_ipa024b0181.htm).
- Interpretasi facies manual digambarkan sebagai "a very tedious and time consuming process" [C] — [Bestagini dkk., SEG 2017](https://re.public.polimi.it/bitstream/11311/1063267/1/seg_2017_ml.pdf); dan "the definition of a facies is rather subjective as it depends on the attributes we choose" [C] — [arXiv 1706.00613](https://arxiv.org/pdf/1706.00613).

**Benchmark publik: SEG 2016 facies contest**
- Klasemen akhir (median F1-micro dari 100 realisasi): LA_Team 0.6388, PA Team 0.6250, ispl 0.6231, esaTeam 0.6225, semuanya "Boosted trees"; baseline SVM Brendon Hall 0.427. Blind wells: STUART dan CRAWFORD [T] — [github.com/seg/2016-ml-contest](https://github.com/seg/2016-ml-contest).
- Tutorial asal kontes: Hall 2016, The Leading Edge [I] — [DOI 10.1190/tle35100906.1](https://doi.org/10.1190/tle35100906.1); ringkasan hasil: Hall & Hall 2017 [I] — [DOI 10.1190/tle36030267.1](https://doi.org/10.1190/tle36030267.1).
- "All of the top 10 models actually used ... XGBoost" dan pemenang memakai fitur augmented yang juga dipakai tim teratas lain [C] — [arXiv 1808.09856](https://arxiv.org/abs/1808.09856).
- Chen & Zeng 2018: physics-motivated feature augmentation memberi perbaikan "about 5% better than the current best existing F1 score" pada dataset SEG 2016 [T, hanya abstrak] — [arXiv 1808.09856](https://arxiv.org/abs/1808.09856).

**Benchmark publik: FORCE 2020 lithology**
- Dataset: 118 sumur Norwegian Sea, label lithofacies dibuat manual oleh geoscientist (Explocrowd), lisensi CC BY 4.0, Bormann dkk. 2020 [T] — [Zenodo DOI 10.5281/zenodo.4351156](https://zenodo.org/records/4351156).
- "A total of 329 teams signed up for the competition and 148 teams submitted predictions on the open test dataset"; skor memakai penalty matrix (salah label tertentu dihukum lebih berat) [T] — [GitHub bolgebrygg/Force-2020-Machine-Learning-competition](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition).
- Skor final blind (semakin mendekati 0 semakin baik): peringkat 1 -0.4690, peringkat 2 -0.4792, peringkat 3 -0.4954, peringkat 10 -0.5221 [T] — [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition).
- Pergeseran peringkat antara open test dan blind sangat besar: juara final berada di peringkat 24 leaderboard terbuka; peringkat 2 leaderboard turun ke peringkat 5 final [T] — [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition).
- Penyelenggara: 2200 solusi dinilai terhadap blind dataset 10 sumur; skor sangat rapat sehingga "top 7 teams are actually all winners"; tidak ada tim yang jauh di atas skor 80% pada blind dataset [C; halaman sodir.no menolak fetch, HTTP 403] — [sodir.no hasil FORCE 2020](https://sodir.no/en/force/Previous-events/2020/results-of-the-FORCE-2020-lithology-competition).

**Benchmark publik: prediksi sonic (DTC/DTS)**
- SPWLA PDDA 2020 (1 Maret - 7 Mei 2020): prediksi DTC dan DTS dari tujuh log konvensional; data latih 20,525 titik (resolusi half-foot) dari tiga sumur; benchmark Random Forest RMSE 17.93; "the top five models from the contest, on average, beat the performance of our benchmark model by 27% in the RMSE score"; metode peserta teratas mencakup neural network, LSTM, ensemble trees [C, sumber sekunder scite.ai] — [scite.ai ringkasan Yu dkk. 2021](https://scite.ai/authors/mohammad-aviandito-zzene3). Paper aslinya: Yu dkk. 2021, Petrophysics 62(4) [I, DOI dari ingatan] — [DOI 10.30632/PJV62N4-2021a4](https://doi.org/10.30632/PJV62N4-2021a4).
- Kompetisi DTSM 2021 dengan data TGS (di artikel JPT; ini SPE GCS ML Challenge 2021 [I untuk nama kompetisi]): 234 sumur, target shear slowness, test final 20 sumur, 19 tim; RMSE juara 22.906, peringkat 2 23.747, peringkat 3 24.391, peringkat 10 28.039, terakhir 34.721. Lima tim teratas semuanya memakai lokasi sumur sebagai fitur; model: XGBoost (tim 1 dan 3), neural network rolling window (tim 2), AutoML yang memilih random forest (tim 4). Pelajaran: reviewer sulit mereproduksi banyak submission; data mentah butuh preprocessing berat [T] — [JPT, Generating Shear Sonic Logs by Machine Learning](https://jpt.spe.org/generating-shear-sonic-logs-by-machine-learning-lessons-learned-from-a-competition).
- Wang dkk. 2023 pada data SPWLA 2020: NGBoost menghasilkan distribusi probabilitas per prediksi (varians dipakai untuk menilai kualitas log sintetis); SHAP menunjukkan neutron porosity dan gamma ray yang lebih tinggi menaikkan slowness prediksi, konsisten dengan petrofisika [T, abstrak; RMSE tidak tercantum] — [arXiv 2308.12625](https://arxiv.org/abs/2308.12625).

**Benchmark publik: properti petrofisika**
- SPWLA PDDA 2021 (Oktober 2021 - Maret 2022): target shale volume, porosity, fluid saturation dari GR, density, neutron, resistivity, sonic; ringkasan terbit di Petrophysics 2024 [C] — [DOI 10.30632/pjv65n1-2024a6](https://doi.org/10.30632/pjv65n1-2024a6); kode salah satu peserta: [GitHub Iron486](https://www.github.com/Iron486/SPWLA_PDDA_SIG_machine_learning_competition).
- Permeability: studi lapangan 2023 memakai ANN, Random Forest, SVM dengan rock typing Flow Zone Indicator (FZI), dicocokkan ke core [T, abstrak tanpa metrik] — [arXiv 2305.07145](https://arxiv.org/abs/2305.07145).

**Foundation model untuk well log (2024-2026)**
- WLFM (September 2025): pretraining pada log multi-kurva dari 1200 sumur (VQ tokenizer, masked-token modeling, stratigraphy-aware contrastive learning). Akurasi litologi: WLFM-1200 74.13% ± 4.30, fine-tuned 78.10% ± 0.83; baseline CNN 68.95%, LSTM 69.10%, CNN-LSTM 69.85%, Transformer 65.01%. Porosity MSE 0.0041 (fine-tuned 0.0038). Menambah data pretraining 400 ke 1200 sumur menaikkan akurasi litologi 70.1% ke 74.1%. Keterbatasan yang diakui: offset sistematik di interval dangkal/ultra-dalam, lemah pada lapisan tipis berselang-seling dan noisy, serta tidak ada uncertainty quantification [T] — [arXiv 2509.18152](https://arxiv.org/html/2509.18152v1).
- TGS (IMAGE 2025): ViT masked autoencoder 60M parameter dilatih pada sekitar 1.1 juta well log Amerika Utara untuk imputasi kurva hilang dan prediksi formation top berbasis prompt [C] — [TGS IMAGE 2025 PDF](https://www.tgs.com/hubfs/2025%20IMAGE%20Preliminary/IMAGE2025_Well%20log%20foundation%20model%20-%20Making%20promptable%20AI%20models%20for%20well%20log%20interpretation_DA_03142025_Final.pdf).
- TGS cross-modal MAE (2026): konteks seismik menurunkan error rekonstruksi well log 52% [C] — [TGS technical library](https://www.tgs.com/technical-library/towards-a-cross-modal-masked-autoencoder-for-subsurface-data).
- Time-series foundation model untuk prediksi log dan deteksi anomali (Desember 2024) [C, hanya judul/abstrak] — [arXiv 2412.05681](https://arxiv.org/abs/2412.05681).

**Formation top dan well-to-well correlation**
- Pendekatan otomatis yang banyak dipakai: dynamic time warping (DTW), segmentasi unsupervised, klasifikasi supervised; kendalanya butuh suite log digital terstandar. Pendekatan recommender system (matrix factorization) melaporkan error turun seiring bertambahnya data latih [C] — [arXiv 2202.08869](https://arxiv.org/pdf/2202.08869); contoh paten DTW: [US11914099](https://patents.google.com/patent/US11914099).

### Inferences
- Angka akurasi "90%+" pada paper litologi/facies satu lapangan hampir pasti berasal dari random split per titik kedalaman. Pembanding yang jujur untuk abstrak adalah angka blind-well: F1 0.64 (SEG 2016), sekitar 80% (FORCE 2020), 74-78% (WLFM 2025).
- Pergeseran peringkat FORCE 2020 (peringkat 24 menjadi juara) adalah bukti publik terkuat bahwa leaderboard/validasi yang tidak blind menyesatkan. Ini bahan argumen "engineering understanding over model complexity".
- Pola pemenang konsisten: gradient boosting + fitur turunan fisika/geologi (gradien terhadap kedalaman, fitur tetangga, lokasi sumur). Deep learning tidak terbukti menang pada data tabular log berukuran kompetisi.
- Rata-rata RMSE lima besar PDDA 2020 sekitar 13.1 jika dihitung dari "27% lebih baik dari 17.93" (hitungan turunan, bukan angka yang dilaporkan).
- Celah yang diakui sendiri oleh paper foundation model (tidak ada uncertainty, lemah di thin beds) cocok dengan problem Indonesia (laminated shaly sand, low-resistivity pay).

### Gaps
- Tidak ditemukan sumber yang mengkuantifikasi waktu interpretasi manual (jam/minggu per sumur) atau variabilitas antar-interpreter. Klaim "ML menghemat X% waktu" tidak boleh ditulis tanpa sumber.
- Pembagian sumur FORCE 2020 (98 train / 10 open test / 10 blind) dan jumlah kelas litologi (12) hanya dari ingatan [I]; Zenodo hanya menyebut total 118 sumur. Metode juara (diduga XGBoost) belum terverifikasi.
- Jumlah sumur dan kelas facies SEG 2016 (diingat: 10 sumur Hugoton-Panoma, 9 facies) belum terverifikasi [I].
- Tabel skor resmi PDDA 2020 dan PDDA 2021 belum dibuka (paper Petrophysics berbayar/anggota).
- Prediksi NMR, seismic facies, dan seismic foundation model tidak sempat dicari (kuota search habis).
- Biaya akuisisi shear sonic/core yang bisa dihemat lewat log sintetis: tidak ada angka bersumber.

---

## 2. Drilling: ROP, NPT, stuck pipe, lost circulation, kick

### Takeaway
Bukti lapangan terbaik untuk ML ROP adalah uji Permian (SPE/IADC-204043-MS, 2021): ROP naik 19-33% terhadap control footage, namun pembandingnya offset well pilihan dan sampelnya kecil. Untuk stuck pipe, hasil yang dilaporkan hampir semuanya replay data historis dengan jumlah sumur sedikit; model hybrid fisika+data mengalahkan model murni data pada dataset kecil, dan false alarm adalah risiko adopsi utama.

### Cited Findings

**Model konvensional**
- Model ROP klasik: Bourgoyne & Young 1974 (regresi multi-parameter) [I] — [DOI 10.2118/4238-PA](https://doi.org/10.2118/4238-PA); Mechanical Specific Energy oleh Teale 1965 [I] — [DOI 10.1016/0148-9062(65)90022-7](https://doi.org/10.1016/0148-9062(65)90022-7); pemakaian MSE real-time untuk memaksimalkan ROP, Dupriest & Koederitz 2005 [I] — [DOI 10.2118/92194-MS](https://doi.org/10.2118/92194-MS).
- Perbandingan langsung model analitik vs ML dibahas di disertasi Soares (UT Austin 2018), termasuk bab "Analytical and Machine Learning ROP Modeling Comparison" dan diskusi bias-variance [C, angka belum dibaca] — [core.ac.uk](https://core.ac.uk/download/211336384.pdf). Versi jurnal Soares & Gray 2019 [I] — [DOI 10.1016/j.petrol.2018.08.083](https://doi.org/10.1016/j.petrol.2018.08.083); Hegde dkk. 2017 [I] — [DOI 10.1016/j.petrol.2017.09.020](https://doi.org/10.1016/j.petrol.2017.09.020).
- Magzoub dkk. 2026 (PLoS ONE): Gradient Boosting, Random Forest, KNN dibandingkan dengan Bingham dan Bourgoyne-Young; Random Forest "Scenario 1" R2 = 0.9494 dan AAPE = 1.96% [C, abstrak] — [Strathprints](https://strathprints.strath.ac.uk/97759/).

**NPT: porsi waktu dan biaya**
- Gulf of Mexico 1993-2002 (data James K. Dodson Co.): "trouble time" menyerap 24-27% anggaran pemboran operator. Rincian penyebab: rig equipment failure 21.9%, weather waits 14.4%, lost circulation 12.7%, stuck pipe 11.5%. Biaya trouble time $71/ft (shallow shelf) dan $98/ft (deep shelf) [C] — [Offshore Magazine](https://www.offshore-mag.com/drilling-completion/article/16756938/gulf-of-mexico-trouble-time-creates-major-drilling-expenses).
- Studi Niger Delta: NPT sekitar 31% dari total biaya pemboran per sumur; kontributor geologi terbesar wellbore instability dan lost circulation [C] — [katalog.lib.cas.cz](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........b1700ec1b6b9e76d6e07c4df2716b331).
- Studi 1994 yang dikutip paper Mesir: sampai 40% waktu pemboran sumur masuk kategori non-produktif [C] — [JPME](https://jpme.journals.ekb.eg/article_417765_ef3d6b651d5b0533f1f50e10eeeb6670.pdf).
- NPT terkait wellbore instability (WBI, kick, stuck pipe, lost circulation) sampai 36% menurut studi global Welling and Company; satu operator menyebut 44% NPT terkait manajemen annular pressure [C; halaman asal di antara hasil pencarian belum dipastikan] — kandidat sumber [World Oil Nov 2009](https://www.worldoil.com/magazine/2009/november-2009/columns/drilling-advances), [Hart Energy](https://hartenergy.com/exclusives/geopressure-data-improves-wells-21960).
- Klaim vendor tanpa rujukan: stuck pipe 25% atau lebih dari NPT pemboran [C, glosarium vendor, tidak layak kutip] — [GA Drilling](https://www.gadrilling.com/glossary/non-productive-time-npt).

**ROP dengan ML: hasil lapangan**
- SPE/IADC-204043-MS (2021, cloud-based ML real-time, Permian): "ROP improvements of 19-33% compared with control footage, and 5-33% overall compared with offset wells". Midland Operator 1: 205 ft/hr vs 149 ft/hr offset (36%); Midland Operator 2: rotary ROP +31% (374 vs 246 ft/hr); Delaware: 95 vs 75 ft/hr (27%); stand test ikut rekomendasi vs diabaikan: +19%. Akurasi prediksi dalam target 15% MAPE termasuk formasi yang tidak ada di data latih. Uji model pada 10 sumur, tiga operator shale [T, via ringkasan OGJ 5 Juli 2021] — [Oil & Gas Journal](https://www.ogj.com/drilling-production/article/14206503/machine-learning-ai-enhances-permian-basin-drilling).
- Detail teknik yang relevan untuk tim: input kunci adalah differential pressure motor (bukan WOB), fitur lag MSE 10 ft terakhir sebagai proxy kekerasan formasi karena gamma ray MWD tertinggal sekitar 30 ft di belakang bit; batasan operasional (DP, torque, standpipe pressure, WOB) ditentukan pengguna; cek efek samping dengan data shock MWD (axial 4.6g, lateral 5.3g vs ambang 10g) [T] — [Oil & Gas Journal](https://www.ogj.com/drilling-production/article/14206503/machine-learning-ai-enhances-permian-basin-drilling).
- Caveat yang disebut sumber: metode bergantung pada asumsi keausan bit dan karakter formasi serupa; setpoint auto-driller yang salah memicu konflik parameter; pembanding adalah offset well terpilih [T] — [Oil & Gas Journal](https://www.ogj.com/drilling-production/article/14206503/machine-learning-ai-enhances-permian-basin-drilling).
- Data publik Volve (real-time drilling log WITSML) dipakai untuk riset ROP: Pacis dkk. 2022 melaporkan transfer learning menurunkan kebutuhan data latih "from a typical 70 percent down to just 10 percent", dan continuous retraining lebih baik daripada satu kali transfer [C] — [UiS Brage](https://uis.brage.unit.no/uis-xmlui/handle/11250/3140522). Tunkiel dkk. 2021: pipeline RNN dengan continuous learning pada real-time log Volve [C] — [UiS Brage](https://uis.brage.unit.no/uis-xmlui/handle/11250/2836099); log Volve sudah diparse ke CSV [C] — [repositori Tunkiel](https://www.ux.uis.no/~atunkiel).
- GRU-Informer untuk prediksi ROP real-time (2024) [C, hanya judul] — [PMC10810870](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10810870/).

**Stuck pipe early warning**
- Weatherford/SPE (2017): metode stuck-pipe-risk real-time memberi peringatan rata-rata 38 menit sebelum sticking pada empat sumur shale dan lebih dari 2 jam pada satu sumur carbonate, "No false alerts were recorded"; indikator diturunkan dari 36 insiden historis; "there is no single leading indicator in all stuck-pipe incidents" [C] — [Weatherford technical paper](https://www.weatherford.com/documents/papers/2017/stuck-pipe-prediction-by-use-of-automated-real-time-modeling-and-data-analysis/).
- Utah FORGE (SPE-214783-MS 2023, SPE-220725-MS 2024, IADC/SPE-217737-MS 2024): lima sumur dalam pertama semuanya mengalami stuck pipe. Model hybrid fuzzy logic + fisika: 88% peringatan benar, 12% salah di empat sumur. Forewarning sumur 56-32: 11 menit (RNN), 13 menit (autoencoder), 22 menit (hybrid fuzzy clustering). Model murni data sering mendekati garis random-guess karena dataset kecil. "excessive false positives lead to model discreditation, and ultimately either disuse or dismissal" [T] — [Oil & Gas Journal, 10 Okt 2024](https://www.ogj.com/drilling-production/drilling-operations/article/55233437/ml-hybrid-risk-models-predict-stuck-pipe).
- SPE 221094: model dilatih pada 19 sumur historis, diuji pada 22 sumur lain, mendeteksi semua insiden dengan peringatan sampai 2 jam lebih awal [C] — [JPT Wellbore Tubulars 2025](https://jpt.spe.org/wellbore-tubulars-2025).
- Crossformer (2025): dilatih hanya pada data pemboran normal, reconstruction error sebagai skor risiko; prediksi multi-step lebih cocok daripada single-step [T, abstrak tanpa angka] — [arXiv 2503.07440](https://arxiv.org/abs/2503.07440).
- Klasifikasi retrospektif melaporkan akurasi sangat tinggi (decision tree 99.59% di level lapangan); ini bukan peringatan real-time [C; URL asal belum dipastikan] — kandidat [Springer s13202-020-00857-w](https://link.springer.com/10.1007/s13202-020-00857-w), [Nazarbayev Univ.](https://nur.nu.edu.kz/bitstreams/d9314308-4258-45af-81bd-be18f9c138eb/download).

**Lost circulation dan kick**
- Review 2025 (Amish & Khodja, Arabian Journal of Geosciences): metode konvensional dan intelligent untuk deteksi dan prediksi lost circulation [C] — [Springer s12517-024-12142-9](https://link.springer.com/article/10.1007/s12517-024-12142-9).
- Studi deep learning pada dataset carbonate 65,376 record membandingkan CNN, GRU, LSTM untuk klasifikasi tingkat loss; studi lain membandingkan SVM, random forest, K-NN dari parameter permukaan saja [C, metrik tidak tercuplik] — [PMC9218981](https://pmc.ncbi.nlm.nih.gov/articles/PMC9218981).
- Kick: LSTM pada data lapangan deepwater mencapai 87% akurasi test dan mendeteksi lebih awal daripada metode tank-volume (Process Safety and Environmental Protection 146, 2021) [C] — [LSU repository](https://repository.lsu.edu/petroleum_engineering_pubs/670).
- Kick: LSTM autoencoder 2025 melaporkan false alarm rate rata-rata 4.56% dan deteksi rata-rata 9.2 menit lebih awal daripada deteksi manual [C; pemetaan URL belum pasti] — kandidat [MDPI Processes 13(7) 2162](https://www.mdpi.com/2227-9717/13/7/2162).
- Trade-off inti: deteksi lebih dini menaikkan peluang false alarm; keterbatasan riset: sedikit data downhole dengan pengukuran pressure dan flow [C] — [tesis Memorial University](https://research.library.mun.ca/14569/1/thesis.pdf).

### Inferences
- Yang diperdebatkan dari klaim "ROP naik X%": (a) pembanding offset well tidak terkontrol (bit, BHA, formasi, kru berbeda), (b) sampel kecil dan dipilih, (c) vendor yang melaporkan, (d) ROP sesaat bukan tujuan akhir; yang penting cost per foot dan umur bit. Stand test A/B dalam sumur yang sama (+19%) adalah desain yang paling bisa dipertahankan.
- R2 0.95 dan AAPE 2% untuk ROP (PLoS ONE 2026) kontras dengan target operasional MAPE 15% di uji lapangan. Kesenjangan ini kemungkinan besar efek random split pada data deret kedalaman yang autokorelasinya tinggi.
- Untuk tim mahasiswa, optimasi parameter (WOB, RPM, flow) tidak bisa divalidasi offline karena tidak ada counterfactual. Framing yang jujur: prediksi ROP leave-one-well-out + rekomendasi dalam batas operasi + deteksi founder point via MSE, bukan klaim "ROP naik".
- Stuck pipe sangat menarik bagi juri (dampak NPT besar) tetapi data berlabel publik sangat sedikit; pendekatan "train on normal, flag anomaly" + fitur fisika (hookload/torque vs model torque-and-drag) paling masuk akal.

### Gaps
- Tidak ada statistik NPT khusus Indonesia yang ditemukan. Hazard khas (shallow gas Mahakam, lost circulation di carbonate Baturaja/Kujung, overpressure, reactive shale) hanya pengetahuan umum peneliti [I] dan belum bersumber karena kuota search habis.
- Stick-slip/drilling dysfunction detection, rig-state classification, lithology-while-drilling: tidak sempat dicari.
- Angka head-to-head Bourgoyne-Young vs ML (error masing-masing) belum dibaca dari disertasi Soares.
- Paper asli SPE/IADC-204043-MS belum dibuka di OnePetro ([DOI 10.2118/204043-MS](https://doi.org/10.2118/204043-MS)); angka dari ringkasan OGJ.
- Ketersediaan dan lisensi data pemboran Utah FORGE dan Volve diserahkan ke peneliti dataset.

---

## 3. Production: forecasting, VFM, artificial lift, waterflood, anomaly detection

### Takeaway
Literatur forecasting produksi ML sering menilai akurasi retrospektif, bukan kemampuan forecast out-of-sample; satu studi 2025 pada Volve menunjukkan error melonjak dari test ke forecast (XGBoost MAE 34.4 menjadi 87.7) dan interval conformal hanya mencakup 70.34% padahal target 95%. Dampak bisnis paling konkret ada di artificial lift (uplift produksi di atas 5% pada pilot gas lift; prediksi kegagalan ESP berhari-hari sampai berminggu-minggu sebelumnya) dan VFM (error 2-6%), tetapi sebagian besar angka berasal dari vendor/pilot.

### Cited Findings

**Metode konvensional dan batasnya**
- Arps 1945 (exponential/hyperbolic/harmonic decline) [I] — [DOI 10.2118/945228-G](https://doi.org/10.2118/945228-G). Asumsi: bottomhole pressure konstan, boundary-dominated flow, drainage area tetap, skin konstan; pelanggaran asumsi dapat membuat reserves overestimate [C] — [Springer s13202-017-0380-9](https://link.springer.com/article/10.1007/s13202-017-0380-9).
- b > 1 membuat kumulatif produksi divergen pada waktu besar; Fetkovich (1980) mengaitkan b > 1 dengan aliran yang masih transient [C] — [World Oil 2018](https://worldoil.com/magazine/2018/march-2018/features/new-rate-decline-eur-model-for-unconventional-reservoirs/); Fetkovich 1980 [I] — [DOI 10.2118/4629-PA](https://doi.org/10.2118/4629-PA).
- Pilihan terminal decline: "A high Dmin will understate reserves and conversely a low Dmin will overstate them" [C] — [OGJ, Shale gas recoveries](https://ogj.com/general-interest/companies/article/17213098/shale-gas-recoveries).
- DCA, Rate Transient Analysis, dan simulasi reservoir punya keterbatasan nyata untuk sumur dengan intelligent completion [C] — [Springer s13202-025-01964-2](https://link.springer.com/article/10.1007/s13202-025-01964-2).
- Metode analitik seperti DCA dan CRM bisa mengabaikan geometri subsurface dan hanya berlaku pada flow regime tertentu; model time-series murni ML bisa overfit bila data latih jarang [T, abstrak] — [arXiv 2209.11885](https://arxiv.org/abs/2209.11885).

**Forecasting dengan ML**
- Idris dkk. 2025 (Volve PF14, PF12; Norne E1H; LSTM, BiLSTM, GRU, XGBoost; fitur productivity index; inductive conformal prediction). Kritik terhadap literatur: "predictive accuracy over genuine forecasting ability". PF14 MAE test/forecast: LSTM 19.468/29.638, BiLSTM 19.815/33.906, GRU 30.084/57.688, XGB 34.437/87.742. LSTM terbaik di PF14 tetapi hasil berbeda di PF12; "no single model is a one-size-fits-all". Coverage ICP LSTM di PF14 hanya 70.34% terhadap target 95%. Catatan kualitas: paper punya inkonsistensi internal (nilai XGB identik di dua tabel sumur; calibration set sama dengan test set) [T] — [arXiv 2508.14078](https://arxiv.org/html/2508.14078v1).
- Tesis Stanford (Alali 2023), Volve dan Norne: TFT dan N-BEATS mengungguli ARIMA, LightGBM, BlockRNN; data tidak menunjukkan trend/seasonality yang jelas [C; fetch gagal] — [Stanford Digital Repository](https://purl.stanford.edu/hx482sd3557). Rujukan metode: TFT [I] — [arXiv 1912.09363](https://arxiv.org/abs/1912.09363); N-BEATS [I] — [arXiv 1905.10437](https://arxiv.org/abs/1905.10437).
- KAN vs TFT vs Bi-LSTM Attention pada sumur Volve 15/9-F-11 dan 15/9-F-14 (2025) [C, angka belum dibaca] — [MDPI Energies 18(13) 3584](https://www.mdpi.com/1996-1073/18/13/3584).
- Tutorial JPT/TWA: LSTM "performs very poorly" saat memprediksi tiga output sekaligus pada satu kasus [C] — [JPT TWA, LSTM for production part 3](https://jpt.spe.org/twa/lstm-for-production-part-3).
- Hybrid fisika: LSTM multi-sumur dengan DCA tertanam (2025) [C] — [MDPI Eng 6(8) 172](https://mdpi.com/2673-4117/6/8/172); DNN dengan constraint monotonik agar kumulatif produksi ekstrapolasi tetap masuk akal, karena model data-driven "tend to produce physically unreasonable cumulative production profiles when extrapolated beyond the data range" (2025) [C] — [Engineering and Technology Journal](https://etj.researchcommons.org/journal/vol44/iss3/2); tesis Calgary 2024: constraint fisika membantu sumur baru dengan riwayat pendek [C] — [PRISM Calgary](https://prism.ucalgary.ca/items/3d0f637c-d491-4e2c-abed-ee47f23894bb).
- Arps dan post-Arps untuk produced water: error prediksi rata-rata 10-15% (Stanford Geothermal Workshop 2026) [C] — [Agyei 2026](https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2026/Agyei.pdf).
- Volve: perbandingan model hybrid, murni data, dan fisika (baseline CRMIP) untuk produksi, plus AutoML CNN untuk seismik (2021) [T, abstrak tanpa angka] — [arXiv 2103.02598](https://arxiv.org/abs/2103.02598).

**Virtual flow metering (VFM)**
- Review Bikmukhametov & Jäschke 2020: potensi ML di VFM "is not fully revealed"; rekomendasi: kuantifikasi uncertainty dan gabungan first-principles + ML [C] — [preprint NTNU](https://jaschke.folk.ntnu.no/preprints/2020/Bikmukhametov_JPSE/VFM-Review.pdf); jurnal [I] — [DOI 10.1016/j.petrol.2019.106487](https://doi.org/10.1016/j.petrol.2019.106487).
- Error VFM neural network di literatur: 2.2-4.2% dan 2.4-4.7% pada karya representatif; gradient boosted trees 2-6% pada berbagai skenario [C] — [arXiv 2103.08713 (ar5iv)](https://ar5iv.arxiv.org/html/2103.08713).
- Multi-task learning lintas 55 sumur di 4 aset: "25-50% error reduction on average" pada aset yang sulit bagi single-task [T, abstrak] — [arXiv 2103.08713](https://arxiv.org/abs/2103.08713).
- Nonstationarity: model VFM steady-state perlu diperbarui/rekalibrasi berkala agar akurat jangka panjang [C] — [arXiv 2202.03236](https://arxiv.org/pdf/2202.03236). Gray-box (model data mempelajari error model mekanistik) [C] — [arXiv 2103.12513](https://arxiv.org/abs/2103.12513), [arXiv 2110.05034](https://arxiv.org/pdf/2110.05034). Bayesian neural network untuk VFM probabilistik [C] — [arXiv 2102.01391](https://arxiv.org/pdf/2102.01391).
- Prediksi liquid rate dan water cut real-time dari sensor ESP dengan ML [C, hanya judul] — [PMC10099455](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10099455/).

**ESP dan gas lift**
- Petroleum Development Oman (2019): prediksi kegagalan ESP diuji terhadap kegagalan historis, akurat "days to months in advance"; estimasi penghematan 28.35% dari total unscheduled ESP deferment (estimasi, bukan terukur) [C] — [Weatherford technical paper](https://www.weatherford.com/documents/papers/2019/esp-well-and-component-failure-prediction-in-advance-using-engineered-analytics-a-breakthrough-in/).
- Pilot 30 ESP: satu kegagalan diprediksi tepat 12 hari sebelumnya [C] — [JPT, AI can reduce ESP failures](https://jpt.spe.org/artificial-intelligence-can-reduce-esp-failures).
- Disertasi Oklahoma: makin sulit memprediksi kegagalan sebenarnya bila horizon lebih dari tiga hari [C] — [ShareOK](https://shareok.org/handle/11244/336890).
- Gas lift, ExxonMobil Bakken: pilot 30 sumur dengan uplift produksi rata-rata lebih dari 5%, diperluas ke 200+ sumur gas lift dan plunger [C; fetch halaman kosong] — [JPT URTeC](https://jpt.spe.org/urtec-exxonmobils-machine-learning-workflow-boosts-bakken-output).
- Ringkasan industri: algoritma SLB Production Optimizer memberi estimasi kenaikan produksi 15%, workflow ML ExxonMobil 7% [C, sumber sekunder] — [OGJ](https://www.ogj.com/members/article/55234052/ml-models-improve-field-level-artificial-lift). Klaim vendor Baker Hughes "up to 10%" [C, pemasaran] — [bakerhughes.com](https://bakerhughes.com/es/node/48766).

**Waterflood dan CRM**
- LEMIGAS SCOG 2025 (Universitas Islam Riau): CRM-P dan CRM-IP digabung Random Forest dan XGBoost pada dua model sintetis dan Volve; XGBoost R2 0.76-0.98, MAPE 0.5-10%; CRM-IP lebih realistis daripada CRM-P [T] — [DOI 10.29017/scog.v48i4.1928](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/view/1928).
- LEMIGAS 2025: untuk forecasting CO2-EOR pada Volve, XGBoost mengungguli CRM konvensional secara signifikan [C] — [SCOG 1930](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/download/1930/1551).
- Studi kasus SLB (ML + CRM): 7,300 barrel incremental oil pada tahun pertama dan tambahan 15,000 barrel per 2024 [C; isi halaman tidak terbaca saat fetch] — [SLB case study](https://www.slb.com/resource-library/case-study-with-navigation/di/enhancing-waterflooding-efficiency-through-integrated-workflows-and-advanced-analytics).
- Rujukan CRM klasik: Sayarpour dkk. 2009 [I] — [DOI 10.1016/j.petrol.2009.09.006](https://doi.org/10.1016/j.petrol.2009.09.006).

**Anomaly detection data produksi**
- 3W Dataset (Petrobras): versi pertama 2019, time series multivariat berlabel ahli untuk kejadian tak diinginkan di sumur minyak; versi publik saat ini 2.0.0; tujuan: deteksi dini agar ada waktu tindakan korektif [T, abstrak] — [arXiv 2507.01048](https://arxiv.org/abs/2507.01048); repositori [GitHub ricardovvargas/3w_dataset](https://github.com/ricardovvargas/3w_dataset); paper asli Vargas dkk. 2019 [I] — [DOI 10.1016/j.petrol.2019.106223](https://doi.org/10.1016/j.petrol.2019.106223).
- Studi komparatif 2024 (one-class): LOF mencapai F1 87.0% dengan feature extraction dan 85.9% tanpa, pada instance nyata; 91.5%/92.0% pada instance simulasi; melampaui benchmark 3W [C] — [Springer s13202-023-01710-6](https://link.springer.com/content/pdf/10.1007/s13202-023-01710-6.pdf).

### Inferences
- Pola kegagalan utama forecasting: (1) evaluasi in-sample atau one-step-ahead yang terlihat bagus tetapi runtuh pada forecast multi-bulan, (2) memakai input yang tidak diketahui di masa depan (BHP, choke terukur), (3) non-stationarity akibat perubahan operasi (choke, workover, injeksi), (4) jumlah sumur publik sangat sedikit (Volve hanya beberapa producer).
- Baseline Arps wajib ada. Studi produced water menunjukkan Arps sudah berada di error 10-15%, jadi ML harus menang jelas pada skema time-split yang sama atau tidak layak diklaim.
- Hybrid (Arps/CRM sebagai prior + ML untuk residual) dan constraint monotonik pada kumulatif adalah bentuk "engineering understanding" yang murah diimplementasikan dan mudah dijelaskan ke juri.
- Coverage 70% terhadap target 95% pada conformal prediction menunjukkan ruang kontribusi nyata: UQ yang benar untuk deret waktu (calibration set terpisah, adaptive conformal) dengan ukuran kecil dan bisa dikerjakan mahasiswa.
- Data "rate" harian Volve adalah hasil alokasi, bukan pengukuran multiphase meter; ini membatasi klaim VFM pada data tersebut (pengetahuan umum peneliti, perlu dicek oleh peneliti dataset).

### Gaps
- Tidak ditemukan head-to-head DCA vs LSTM/TFT pada sumur Volve yang sama dengan angka.
- Angka numerik tesis Stanford (Alali 2023) dan arXiv 2103.02598 belum terbaca.
- Workover candidate selection dengan ML: tidak sempat dicari. Satu petunjuk Indonesia: Pertamina EP memakai ML untuk identifikasi idle well untuk reaktivasi di Cepu (lihat bagian 7).
- Nodal analysis, material balance, dan simulasi numerik: tidak ada sumber khusus yang dikumpulkan tentang keterbatasannya; hanya pernyataan umum di atas.
- Isi 3W 2.0.0 (jumlah instance, kelas kejadian, sumur) belum diverifikasi dari teks penuh.

---

## 4. Integrated smart field / digital oilfield

### Takeaway
Nilai closed-loop reservoir management paling sering dilaporkan sebagai kenaikan NPV pada studi simulasi (2-33% tergantung pembanding), sedangkan angka produksi lapangan yang terverifikasi independen jarang dan kecil (contoh 1.5%). Review ITB 2025 menyimpulkan keberhasilan smart field bergantung pada tata kelola dan kesiapan SDM sama besarnya dengan teknologi.

### Cited Findings
- Deep reinforcement learning untuk closed-loop reservoir management (Stanford): NPV naik 15% (kasus 2D) dan 33% (3D) relatif terhadap robust optimization pada prior model, dan 2-7% terhadap CLRM tradisional [C] — [Stanford Digital Repository](https://purl.stanford.edu/kc218fg2056).
- SLB SPE-192926 (smart flow control valves): NPV +25% dari optimasi reaktif; optimasi proaktif menunda water breakthrough 2-4 tahun; frekuensi update valve minimal 50 kali valve konvensional [C] — [SLB technical paper](https://www.slb.com/resource-library/technical-paper/co/spe-192926).
- Estimasi lama Cambridge Energy Research Associates: digital oilfield menambah 2-8% produksi dan 1-6% recovery [C; URL asal belum dipastikan] — kandidat [Hart Energy](https://hartenergy.com/ep/exclusives/connectivity-drives-productivity-17294).
- Kuwait Oil Company (North Kuwait): produksi mingguan naik, tetapi angka spesifik belum tersedia karena validasi butuh waktu untuk memperhitungkan decline [C] — [Oil & Gas Journal](https://www.ogj.com/pipelines-transportation/pipelines/article/17232468/kocs-digital-oil-field-initiative-increases-north-kuwait-production).
- Blog SLB: satu pelanggan melaporkan kenaikan produksi keseluruhan 1.5% [C; URL blog di hasil pencarian tidak rapi] — [software.slb.com](https://www.software.slb.com/).
- Yasutra 2025 (ITB, SCOG 48(3)): review 36 paper, empat era: pilots (2005-2010), integration (2011-2015), enterprise adoption (2016-2020), AI-driven operations (2021-2025). Contoh Indonesia: dashboard SSDP Pertamina Hulu Rokan (Zona 4), ML identifikasi idle well Pertamina EP di Cepu, inisiatif digital oilfield lapangan mature offshore South East Sumatra (2019). Kesimpulan: keberhasilan terukur bergantung pada leadership, governance, workforce readiness [T, abstrak tanpa angka] — [DOI 10.29017/scog.v48i3.1870](https://doi.org/10.29017/scog.v48i3.1870).
- Rujukan konsep CLRM: Jansen, Brouwer, Douma 2009 [I] — [DOI 10.2118/119098-MS](https://doi.org/10.2118/119098-MS).

### Inferences
- Posisi ML dalam smart field: (a) surrogate/proxy model pengganti simulasi mahal di loop optimasi, (b) soft sensor (VFM) pengisi celah pengukuran, (c) deteksi anomali untuk surveillance by exception, (d) rekomendasi setpoint (gas lift, choke, injeksi). Semua butuh loop validasi oleh engineer.
- Untuk abstrak, klaim "integrated" yang bisa dipertahankan adalah rantai sempit dan nyata (contoh: log ke facies ke properti, atau surveillance ke diagnosis ke rekomendasi), bukan digital twin lapangan penuh.

### Gaps
- Tidak ditemukan review peer-reviewed dengan angka uplift produksi terkonsolidasi untuk digital twin atau integrated asset modeling.
- Studi "5% improvement" di lapangan offshore Pertamina yang muncul di cuplikan pencarian tidak dapat dikonfirmasi dari abstrak review Yasutra 2025.

---

## 5. Metode lintas-topik: physics-informed, hybrid, UQ, explainability, validasi bebas leakage

### Takeaway
Bukti publik menunjukkan tiga praktik yang paling membedakan kerja yang "technically sound": validasi blind well/time-split, fitur atau constraint fisika, dan uncertainty yang dikalibrasi. Ketiganya murah secara komputasi dan langsung menjawab kriteria booklet.

### Cited Findings
- Leakage dan pergeseran domain: di FORCE 2020, peringkat leaderboard terbuka tidak memprediksi peringkat blind (juara final dari peringkat 24) [T] — [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition).
- Nested leave-one-well-out (feature dan model selection di dalam loop sehingga sumur uji tidak pernah terlihat) dipakai untuk estimasi error generalisasi sebenarnya [C] — [arXiv 1705.06556](https://arxiv.org/pdf/1705.06556).
- Pedoman umum: split harus dilakukan sebelum feature selection, scaling, atau preprocessing lain [C] — [arXiv 2108.02497](https://arxiv.org/pdf/2108.02497).
- Paper LEMIGAS tentang "trap" ML untuk parameter petrofisika menggambarkan pengacakan sampel dari beberapa sumur ke train/test [C, hasil belum dibaca] — [SCOG 1586](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/download/1586/pdf).
- Fitur fisika: augmentasi fitur bermotivasi fisika menaikkan F1 sekitar 5% di atas skor terbaik SEG 2016 [T, abstrak] — [arXiv 1808.09856](https://arxiv.org/abs/1808.09856); MSE sebagai fitur lag di model ROP lapangan [T] — [Oil & Gas Journal](https://www.ogj.com/drilling-production/article/14206503/machine-learning-ai-enhances-permian-basin-drilling).
- Hybrid mengalahkan murni data pada data kecil: stuck pipe FORGE (88% benar/12% salah untuk hybrid; model murni data mendekati random) [T] — [Oil & Gas Journal 2024](https://www.ogj.com/drilling-production/drilling-operations/article/55233437/ml-hybrid-risk-models-predict-stuck-pipe); VFM physics-aware lebih akurat dan explainable [C] — [Bikmukhametov & Jäschke, Computers & Chemical Engineering 2020 preprint](https://jaschke.folk.ntnu.no/preprints/2020/Bikmukhametov_CombinedMLandFirstPrinciplesModels/Bikmukhametov_FirstPrinciples_and_MachineLearningModels.pdf).
- Physics-informed GNN: constraint fisika memperbaiki kinerja dan interpretabilitas dibanding CRM dan GNN tanpa constraint [T, abstrak tanpa angka] — [arXiv 2209.11885](https://arxiv.org/abs/2209.11885).
- UQ: NGBoost memberi distribusi per prediksi untuk log sonic [T] — [arXiv 2308.12625](https://arxiv.org/abs/2308.12625); conformal prediction pada produksi gagal mencapai coverage nominal (70.34% vs 95%) karena asumsi exchangeability dilanggar deret waktu dan calibration set tidak terpisah [T] — [arXiv 2508.14078](https://arxiv.org/html/2508.14078v1).
- Explainability: SHAP pada model sonic menunjukkan arah pengaruh fitur konsisten dengan prinsip borehole acoustics [T] — [arXiv 2308.12625](https://arxiv.org/abs/2308.12625); rujukan SHAP [I] — [arXiv 1705.07874](https://arxiv.org/abs/1705.07874); rujukan PINN [I] — [DOI 10.1016/j.jcp.2018.10.045](https://doi.org/10.1016/j.jcp.2018.10.045).
- Drift: model VFM perlu rekalibrasi berkala [C] — [arXiv 2202.03236](https://arxiv.org/pdf/2202.03236); continuous retraining ROP lebih baik daripada transfer sekali [C] — [UiS Brage](https://uis.brage.unit.no/uis-xmlui/handle/11250/3140522).
- Reproducibility: reviewer kompetisi sonic 2021 kesulitan mereproduksi banyak submission karena requirement tidak dibagikan [T] — [JPT](https://jpt.spe.org/generating-shear-sonic-logs-by-machine-learning-lessons-learned-from-a-competition).

### Inferences
- Protokol validasi minimum yang layak ditulis di abstrak: GroupKFold per sumur (leave-one-well-out) untuk log dan drilling; time-based split dengan forecast horizon tetap untuk produksi; semua scaling/imputasi di-fit di dalam fold; laporkan gap random-split vs blind sebagai temuan.
- SHAP paling berguna sebagai uji kewajaran fisika (arah pengaruh fitur), bukan sebagai bukti kausal.
- "Abstain" berbasis uncertainty (model menolak memberi jawaban di interval berisiko dan menyerahkan ke interpreter) adalah fitur produk yang mudah didemokan dan sesuai kebutuhan operasional.

### Gaps
- Tidak ditemukan studi yang mengkuantifikasi selisih random split vs leave-one-well-out khusus well log. Tim bisa mengukur sendiri pada FORCE 2020 dan menjadikannya preliminary finding.

---

## 6. Arah baru 2024-2026

### Takeaway
Foundation model well log dan agen LLM sudah muncul, tetapi bukti kuantitatifnya masih tipis: WLFM hanya unggul beberapa poin akurasi atas CNN-LSTM, dan laporan praktisi 2026 menunjukkan agen LLM melanggar urutan fisika kecuali dikekang kode deterministik. Tidak ditemukan evaluasi time-series foundation model khusus produksi migas.

### Cited Findings
- WLFM 2025: perbaikan relatif 6.1% atas CNN-LSTM pada akurasi litologi; few-shot 10 sumur berlabel memberi porosity MSE 0.0053 [T] — [arXiv 2509.18152](https://arxiv.org/html/2509.18152v1).
- Agen interpretasi well log (JPT TWA, 19 Januari 2026): agen menangani LAS, conditioning, Vsh/porosity/Sw, pay zone, laporan. Failure mode: terus menghitung setelah selesai, memuat ulang LAS yang sama, menghitung Sw sebelum porosity sehingga menghasilkan NaN yang tetap dilaporkan sukses. Pelajaran: "Prompts cannot enforce control"; kontrol, state, dan urutan dependensi harus di kode; tidak ada hasil kuantitatif [T] — [JPT TWA](https://jpt.spe.org/twa/designing-agentic-ai-systems-for-subsurface-workflows-lessons-from-automating-well-log-interpretation).
- GAIA (November 2025): sistem agentic RAG untuk pengembangan lapangan geothermal dengan digital twin, berbasis Gemma 3 27B [C] — [arXiv 2511.03852](https://arxiv.org/abs/2511.03852v1).
- Preprint 2026 tentang agen untuk klasifikasi litologi dari well log (GeoMind, GeoDecider) [C; pemetaan ID belum pasti] — [arXiv 2604.21501](https://arxiv.org/html/2604.21501), [arXiv 2605.03383](https://arxiv.org/html/2605.03383v1).
- "Subsurface Model Programming": LLM frontier membaca dan mengedit deck simulasi reservoir dinamis, diverifikasi dengan simulator open-source [C] — [arXiv 2611.29612](https://arxiv.org/pdf/2611.29612).
- Framework LLM + prompt engineering + multimodal untuk decision support reservoir (2025) [C, hanya judul] — [arXiv 2509.11376](https://arxiv.org/pdf/2509.11376).
- Time-series foundation model: TimesFM (decoder-only, pretraining 100 miliar time point) [C] — [arXiv 2310.10688](https://arxiv.org/html/2310.10688v4); Chronos [I] — [arXiv 2403.07815](https://arxiv.org/abs/2403.07815). Satu petunjuk khusus migas: "Generative AI-driven forecasting of oil production" (2024) [C, hanya judul, isi belum dibaca] — [arXiv 2409.16482](https://arxiv.org/pdf/2409.16482).
- GNN untuk well interference: GraphSAGE + GRU untuk shale gas (SPE ATCE 2023) [C] — [ringkasan blog](https://ziming-zx.github.io/2023-10-26-GraphSAGE); Xu & Leung 2024, spatial-temporal GCN dengan penanganan start time berbeda [C] — [ringkasan blog](https://ziming-zx.github.io/2024-10-30-STGFE); graph attention network (IEEE Access, Januari 2024) [C] — [DOAJ](https://doaj.org/article/7189371261d548a5a4e1d99b6e460c20); AST-GCN pada reservoir carbonate Timur Tengah: RMSE, MAE, MedAE lebih rendah 41.2%, 64.2%, 75.2% dibanding simulasi numerik reservoir untuk forecasting pola sumur [C; tahun belum dipastikan] — [MDPI Energies 16(1) 407](https://www.mdpi.com/1996-1073/16/1/407/html).
- Workflow ML gas lift untuk lapangan unconventional (2026) [C, hanya judul] — [arXiv 2607.25885](https://arxiv.org/pdf/2607.25885).

### Inferences
- Untuk tim mahasiswa, foundation model lebih aman diposisikan sebagai pembanding atau arah lanjutan, bukan inti solusi: datanya (ratusan sampai jutaan sumur) tidak tersedia publik dan keunggulannya kecil.
- Agen LLM cocok sebagai lapisan antarmuka demo final (orkestrasi tool deterministik + penjelasan), dengan syarat komputasi petrofisika tetap di kode. Artikel JPT 2026 bisa dikutip sebagai dasar desain.
- Evaluasi zero-shot time-series foundation model terhadap Arps pada data produksi publik tampak belum banyak dikerjakan; ini kandidat novelty murah, dengan catatan klaim "belum ada" tidak terverifikasi.

### Gaps
- Seismic foundation model: tidak sempat dicari. Ingatan peneliti: ada "Seismic Foundation Model" (Sheng dkk. 2023, arXiv 2309.02791) [I, belum diverifikasi].
- Evaluasi TimesFM/Chronos pada data sumur migas: tidak ditemukan sumber terverifikasi.

---

## 7. Relevansi Indonesia

### Takeaway
Konteks Indonesia yang bisa dibuktikan dengan sumber: lapangan mature dengan water cut sangat tinggi dan target lifting yang sulit dicapai, low-resistivity pay di mana hasil Sw sangat bergantung pada model, dan studi ML lokal yang sudah ada tetapi skalanya kecil (belasan sampai puluhan sumur) dengan validasi k-fold. Angka decline nasional saling bertentangan antar sumber.

### Cited Findings

**Kondisi lapangan**
- Juru bicara SKK Migas (2015): 1995-2013 lapangan menghasilkan sekitar 10% minyak dan 90% air [C] — [Tempo](https://en.tempo.co/amp/698015/skk-migas-indonesias-oil-gas-fields-only-produce-10-of-oil).
- Sekitar 80% lapangan Pertamina "mature" dengan water cut 70-95% [C; URL asal belum dipastikan] — kandidat [Jakarta Post, 6 Maret 2025](https://www.thejakartapost.com/business/2025/03/06/navigating-cost-pressures-in-indonesias-upstream-oil-and-gas-industry.html).
- Decline: SKK Migas menyebut natural decline sekitar 1.2% pada 2023 dibanding 6-7% tahun-tahun sebelumnya [C] — [Jakarta Post, 4 Jan 2024](https://www.thejakartapost.com/business/2024/01/04/rate-of-indonesia-oil-production-decline-has-slightly-improved-skk-migas); bertentangan dengan laporan Mordor Intelligence (sekitar 70% dari 44,985 sumur minyak mature, decline 21% per tahun) [C, laporan pasar] — [Mordor Intelligence](https://www.mordorintelligence.com/industry-reports/indonesia-oil-and-gas-upstream-market).
- Target lifting 2026 sebesar 610,000 bpd dinilai sulit dicapai karena mayoritas lapangan tua, water cut tinggi, dan sumur kadang berhenti mendadak [C] — [Bisnis.com, 26 Des 2025](https://ekonomi.bisnis.com/read/20251226/44/1939784/ladang-migas-ri-mayoritas-tua-target-lifting-minyak-2026-diprediksi-sulit-dicapai).
- Output PHR turun ke sekitar 133,000 b/d, jauh di bawah target 2026 sebesar 163,000 b/d (S&P Global, Agustus 2026) [C] — [S&P Global](https://www.spglobal.com/energy/en/news-research/latest-news/crude-oil/082726-indonesias-2026-oil-output-target-at-risk-as-key-fields-struggle).
- Judul berita: output Blok Rokan bisa turun 30% per tahun menurut pimpinan operator [C, hanya judul; konteks belum dibaca] — [Jakarta Post, 30 Juli 2026](https://www.thejakartapost.com/business/2026/07/30/rokan-block-oil-output-could-plunge-30-a-year-operator-chief-says.html).

**Low-resistivity pay dan litologi kompleks**
- Lihat bagian 1: Talang Akar/Asri Basin (Archie 67.58-90.90% vs Waxman-Smits 28.85-87.30%), Sepinggan/Kutai Basin (Indonesia equation 56.03-61.07% vs Juhasz 65.1-67% pada Well-B), Upper Sihapas/Central Sumatra (Sw 38-79% di enam sumur; penyebab: mineral konduktif dan laminated shale) [C; pemetaan URL per studi belum pasti] — [UGM ETD 1545219](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1545219), [UGM ETD 1290175](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1290175), [UGM ETD 1535429](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1535429).

**Studi kasus ML Indonesia**
- Medco E&P, IPA 2025 (49th Convention), "Revolutionizing Failure Detection with Machine Learning": prediksi kegagalan ESP dari data sensor, output model fisika real-time, dan riwayat kegagalan; 19 sumur, data 2021-2024; Random Forest akurasi 86% pada 10-fold cross-validation; potensi mengurangi loss sampai 17,000 barrel per tahun atau sampai $2,100,000 per tahun termasuk biaya rig [T, halaman publikasi IPA] — [IPA publications](https://www.ipa.or.id/en/publications/revolutionizing-failure-detection-with-machine-learning); arsip [IPA25-E-394](https://archives.datapages.com/data/ipa/data/2025/html/IPA25-E-394.html) [C, pemetaan ID belum pasti].
- ITB + Pertamina Hulu Rokan: clustering unsupervised (K-Means, BIRCH, Gaussian Mixture) pada log gamma ray dari 66 sumur di 16 interval reservoir, lapangan NVS [C; URL belum dipastikan] — kandidat [SCOG 2032](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/download/2032/1571/6937).
- LEMIGAS: SVM untuk prediksi litologi dari well log, VISA field, East Kalimantan [C; URL belum dipastikan] — kandidat [SCOG 1969](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/download/1969/1635/7274).
- LEMIGAS 2026: lapangan carbonate GTR (Sunda Basin), Decision Tree, Random Forest, XGBoost, KNN untuk facies, porosity, permeability; Random Forest dan XGBoost terbaik [C; URL belum dipastikan] — kandidat [SCOG 2001](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/download/2001/1662/7301).
- Pertamina Research + UPN Veteran Yogyakarta (2021): ANN prediksi pore pressure dari wireline dan drilling data, R2 0.9789 [C] — [RINarxiv BRIN](https://rinarxiv.brin.go.id/lipi/preprint/view/281/322).
- Indonesian Journal on Geoscience 2021: regresi parametrik dan nonparametrik untuk memprediksi log hilang, sumur dari Ardjuna dan Jatibarang [C] — [IJOG](https://ijog.geologi.esdm.go.id/index.php/IJOG/article/view/720/348).
- IPA 2024: IPA24-E-173 (supervised ML untuk dual casing exit milling di offshore Mahakam) dan IPA24-SG-297 (perluasan surveillance SCADA dengan ML di Rokan) [C, hanya judul] — [IPA Convex 2024 program](https://convex.ipa.or.id/wp-content/uploads/2024/05/Oral-2.pdf).
- Universitas Pertamina + Pertamina Hulu Kalimantan Timur: Isolation Forest vs COPOD untuk deteksi anomali data operasi ESP [C] — [JGEET UIR](https://journal.uir.ac.id/index.php/JGEET/article/download/23849/9152/94821).
- Tesis ITB: LSTM pada sensor downhole ESP, akurasi rata-rata di atas 90%, prediksi sampai 5 hari ke depan (2022) [C] — [Digilib ITB 66250](https://digilib.itb.ac.id/gdl/view/66250); klasifikasi dari satu minggu data sensor sebelum kegagalan (2024) [C] — [Digilib ITB 82045](https://digilib.itb.ac.id/gdl/view/82045).
- Universitas Diponegoro 2025: prediksi kegagalan ESP dengan decision tree dan KNN, akurasi di atas 90% [C] — [Undip repository](https://doc-pak.undip.ac.id/id/eprint/26891/1/multiscience.2025137.pdf).
- Contoh smart field Indonesia (PHR SSDP Zona 4, Pertamina EP idle well Cepu, South East Sumatra) [T, abstrak] — [DOI 10.29017/scog.v48i3.1870](https://doi.org/10.29017/scog.v48i3.1870).

### Inferences
- Angka yang paling aman untuk "impact" versi Indonesia adalah studi Medco (17,000 bbl/tahun, $2.1 juta/tahun, 19 sumur) karena berasal dari operator Indonesia di forum IPA; statusnya "potensi", bukan realisasi terukur.
- Studi ML lokal umumnya: data privat, belasan sampai puluhan sumur, k-fold tanpa pemisahan per sumur. Celah yang bisa diisi tim: metodologi validasi dan uncertainty yang ditunjukkan pada data publik, lalu argumen transfer ke kondisi Indonesia.
- Cerita Indonesia yang kuat untuk well log: low-resistivity pay, di mana Archie menyebut zona produktif sebagai basah. ML yang dikalibrasi ke core/test bisa menandai "kandidat pay terlewat". Perlu hati-hati: tidak ada dataset publik Indonesia berlabel untuk ini (serahkan ke peneliti dataset).
- Cerita Indonesia untuk produksi: lapangan mature dengan artificial lift (ESP, SRP) dan water cut tinggi. Surveillance by exception dan prioritisasi workover lebih relevan daripada forecasting sumur baru.

### Gaps
- Hazard pemboran Indonesia dan studi ML stuck pipe/ROP dari PHM, PHR, Pertamina: tidak ditemukan (pencarian pertama nihil, pencarian lanjutan terblokir kuota).
- Tidak ada angka resmi SKK Migas terbaru untuk porsi produksi dari lapangan mature atau rata-rata water cut nasional.
- Makalah IPA/IATMI penuh berada di balik keanggotaan; hanya judul/abstrak yang terbaca.

---

## 8. Kandidat framing masalah (peringkat kelayakan untuk mahasiswa, data publik)

### Takeaway
Tiga framing paling layak dalam sisa waktu sekitar 4 minggu: (1) lithofacies blind-well dengan uncertainty pada FORCE 2020, (2) prediksi shear sonic dengan baseline rock-physics dan UQ, (3) forecasting produksi hybrid Arps+ML dengan evaluasi out-of-sample jujur pada Volve. Framing drilling paling menarik secara dampak tetapi paling berisiko karena data berlabel sedikit dan optimasi tidak bisa divalidasi offline.

### Cited Findings

Urutan dari paling layak ke paling berisiko. Semua "expected impact" mengutip sumber di bagian 1-7; angka dampak adalah angka literatur, bukan janji hasil tim.

**F1. Lithofacies classification yang tahan blind well, dengan uncertainty dan "abstain"**
- Problem: interpretasi lithofacies manual lambat dan subjektif; model ML yang dilaporkan akurat sering gagal di sumur baru.
- Baseline konvensional: cutoff/crossplot GR-density-neutron dan picking manual; baseline ML: SVM/GBM random split.
- Pendekatan ML: LightGBM/XGBoost + fitur fisika (gradien kedalaman, fitur tetangga, rasio log), GroupKFold per sumur, kalibrasi probabilitas + conformal set, zona "abstain" diserahkan ke interpreter, SHAP untuk uji kewajaran.
- Data: FORCE 2020, 118 sumur, CC BY 4.0 — [Zenodo](https://zenodo.org/records/4351156).
- Metrik: penalty-matrix score FORCE, akurasi/F1 pada blind well, selisih random-split vs leave-one-well-out, coverage.
- Dampak acuan: skor blind terbaik -0.4690 dan plafon sekitar 80% — [GitHub FORCE](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition), [sodir.no](https://sodir.no/en/force/Previous-events/2020/results-of-the-FORCE-2020-lithology-competition); penghematan waktu interpretasi tidak punya angka bersumber.
- Risiko utama: label noise; data Norwegia (klastik laut) berbeda dari litologi Indonesia; novelty harus datang dari validasi+UQ, bukan skor.

**F2. Prediksi shear sonic (DTS) / log hilang dengan baseline rock-physics dan uncertainty**
- Problem: DTS sering tidak diakuisisi padahal dibutuhkan untuk geomekanika dan seismic tie.
- Baseline konvensional: relasi empiris Greenberg-Castagna/Castagna dari DTC (disebut sebagai latar di artikel JPT) — [JPT](https://jpt.spe.org/generating-shear-sonic-logs-by-machine-learning-lessons-learned-from-a-competition).
- Pendekatan ML: gradient boosting/NGBoost dengan prediksi rock-physics sebagai fitur (hybrid residual), interval prediksi, SHAP.
- Data: data kontes SPWLA PDDA 2020; alternatif Volve/FORCE yang memiliki DTS (cek peneliti dataset).
- Metrik: RMSE pada sumur blind; coverage interval.
- Dampak acuan: benchmark RF RMSE 17.93 dan lima besar 27% lebih baik (PDDA 2020) — [scite.ai](https://scite.ai/authors/mohammad-aviandito-zzene3); RMSE juara 22.9 pada kontes 2021 — [JPT](https://jpt.spe.org/generating-shear-sonic-logs-by-machine-learning-lessons-learned-from-a-competition); contoh UQ+SHAP — [arXiv 2308.12625](https://arxiv.org/abs/2308.12625).
- Risiko utama: data PDDA 2020 hanya tiga sumur latih; nilai bisnis (biaya logging yang dihemat) tidak punya angka bersumber.

**F3. Forecasting produksi hybrid Arps + ML dengan evaluasi out-of-sample dan interval terkalibrasi**
- Problem: Arps mengasumsikan kondisi operasi konstan; ML murni terlihat akurat in-sample tetapi runtuh saat forecast.
- Baseline konvensional: Arps (exponential/hyperbolic) per sumur.
- Pendekatan ML: Arps sebagai prior + gradient boosting/LSTM pada residual dengan fitur operasi (choke, on-stream hours, injeksi), constraint monotonik kumulatif, conformal adaptif dengan calibration set terpisah.
- Data: produksi harian Volve; Norne sebagai pembanding (cek peneliti dataset).
- Metrik: MAE/RMSE pada jendela forecast blind, coverage interval, skill score terhadap Arps.
- Dampak acuan: LSTM forecast MAE 29.6 vs XGB 87.7 (PF14); coverage 70.34% vs target 95% — [arXiv 2508.14078](https://arxiv.org/html/2508.14078v1); Arps sendiri di error 10-15% untuk produced water — [Agyei 2026](https://pangea.stanford.edu/ERE/db/GeoConf/papers/SGW/2026/Agyei.pdf).
- Risiko utama: sangat sedikit sumur; satu lapangan; godaan memakai input masa depan (BHP terukur).

**F4. Deteksi dini kejadian tak diinginkan di sumur produksi (surveillance by exception)**
- Problem: gangguan sumur terdeteksi terlambat sehingga terjadi deferment.
- Baseline konvensional: alarm ambang tetap dan pemantauan manual.
- Pendekatan ML: fitur statistik jendela geser + one-class/klasifikasi; evaluasi per sumur; ukur lead time.
- Data: 3W Dataset Petrobras — [GitHub](https://github.com/ricardovvargas/3w_dataset), [arXiv 2507.01048](https://arxiv.org/abs/2507.01048).
- Metrik: F1 per kelas kejadian, lead time, false alarm per sumur-hari.
- Dampak acuan: F1 87.0% (LOF, instance nyata) — [Springer 2024](https://link.springer.com/content/pdf/10.1007/s13202-023-01710-6.pdf); analog Indonesia: potensi 17,000 bbl/tahun dan $2.1 juta/tahun dari prediksi kegagalan ESP — [IPA 2025 Medco](https://www.ipa.or.id/en/publications/revolutionizing-failure-detection-with-machine-learning).
- Risiko utama: tumpang tindih dengan Chamber 2 (early warning abnormal operating conditions); sumur offshore Brasil berbeda dari sumur ESP/SRP onshore Indonesia.

**F5. Estimasi Vsh, porosity, Sw: hybrid persamaan petrofisika + ML, dengan sudut low-resistivity pay**
- Problem: Sw sangat bergantung pada pilihan model (Archie vs shaly-sand) sehingga pay bisa terlewat.
- Baseline konvensional: Archie dan Indonesia equation dengan parameter tetap.
- Pendekatan ML: model memprediksi koreksi terhadap hasil persamaan (residual learning) dengan target interpretasi/core; uncertainty; flag interval "Archie basah tetapi model ragu".
- Data: data kontes SPWLA PDDA 2021 — [DOI 10.30632/pjv65n1-2024a6](https://doi.org/10.30632/pjv65n1-2024a6); Volve (petrophysical interpretation tersedia; cek peneliti dataset).
- Metrik: RMSE per properti pada sumur blind; perubahan net pay.
- Dampak acuan: rentang Sw Archie 67.58-90.90% vs Waxman-Smits 28.85-87.30% pada reservoir produktif — [UGM ETD](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1663175).
- Risiko utama: label adalah interpretasi orang lain (bukan kebenaran); tidak ada data publik low-resistivity Indonesia.

**F6. Virtual flow meter dari sensor wellhead/downhole**
- Problem: well test jarang; rate antar-test tidak terukur.
- Baseline konvensional: korelasi choke (Gilbert-type) dan alokasi dari well test.
- Pendekatan ML: gradient boosting/NN gray-box (korelasi choke sebagai fitur), rekalibrasi berkala.
- Data: data produksi Volve (tekanan, temperatur, choke); cek peneliti dataset.
- Metrik: MAPE terhadap rate acuan pada periode uji setelah periode latih.
- Dampak acuan: error literatur 2-6% dan pengurangan error 25-50% dengan multi-task — [arXiv 2103.08713](https://arxiv.org/abs/2103.08713).
- Risiko utama: rate Volve hasil alokasi (target tidak murni); drift.

**F7. Prediksi ROP leave-one-well-out dengan fitur MSE + rekomendasi parameter dalam batas operasi**
- Problem: pemilihan WOB/RPM/flow bergantung pengalaman driller; model klasik perlu kalibrasi per formasi.
- Baseline konvensional: Bourgoyne-Young/Bingham dan surveillance MSE.
- Pendekatan ML: random forest/GBM dengan fitur lag MSE, validasi per sumur, continuous learning, sweep parameter dengan batas dan peringatan founder.
- Data: real-time drilling log Volve — [repositori Tunkiel](https://www.ux.uis.no/~atunkiel).
- Metrik: MAPE ROP pada sumur blind (acuan operasional 15%); bukan klaim kenaikan ROP.
- Dampak acuan: 19-33% terhadap control footage pada uji lapangan — [OGJ/SPE-204043](https://www.ogj.com/drilling-production/article/14206503/machine-learning-ai-enhances-permian-basin-drilling); transfer learning menurunkan kebutuhan data 70% ke 10% — [UiS](https://uis.brage.unit.no/uis-xmlui/handle/11250/3140522).
- Risiko utama: optimasi tidak bisa divalidasi offline; pembersihan WITSML berat untuk 4 minggu.

**F8. Konektivitas injector-producer dan realokasi injeksi: CRM + ML**
- Problem: lapangan mature water cut tinggi; alokasi injeksi tidak efisien.
- Baseline konvensional: CRM-P/CRM-IP atau analisis pola manual.
- Pendekatan ML: CRM untuk konektivitas dan time constant, ML untuk residual/fractional flow, optimasi sederhana dengan constraint.
- Data: Volve (injector dan producer) dan model sintetis.
- Metrik: R2/MAPE history match pada periode uji; estimasi incremental oil (model).
- Dampak acuan: XGBoost R2 0.76-0.98, MAPE 0.5-10% — [SCOG 2025](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/view/1928); 7,300 bbl incremental tahun pertama pada kasus SLB — [SLB](https://www.slb.com/resource-library/case-study-with-navigation/di/enhancing-waterflooding-efficiency-through-integrated-workflows-and-advanced-analytics).
- Risiko utama: sudah dikerjakan tim Indonesia lain pada data yang sama (novelty rendah); klaim incremental oil tidak bisa diverifikasi.

**F9. Stuck pipe early warning: anomaly detection pada data pemboran normal + fitur fisika**
- Problem: stuck pipe salah satu penyumbang NPT; tanda awal sulit dibaca manual.
- Baseline konvensional: pemantauan tren hookload/torque/pressure oleh driller dan model torque-and-drag.
- Pendekatan ML: autoencoder/forecasting error pada operasi normal, digabung indikator fisika; ambang dinamis.
- Data: Utah FORGE drilling data (publik, geothermal) dan/atau Volve; cek peneliti dataset.
- Metrik: lead time, true/false warning rate.
- Dampak acuan: hybrid 88% benar/12% salah, forewarning 11-22 menit — [OGJ 2024](https://www.ogj.com/drilling-production/drilling-operations/article/55233437/ml-hybrid-risk-models-predict-stuck-pipe); stuck pipe 11.5% dan lost circulation 12.7% dari trouble time, trouble time 24-27% anggaran — [Offshore Magazine](https://www.offshore-mag.com/drilling-completion/article/16756938/gulf-of-mexico-trouble-time-creates-major-drilling-expenses).
- Risiko utama: kejadian berlabel sangat sedikit (lima sumur); sumur geothermal granit berbeda dari sedimen Indonesia; risiko false alarm.

**F10. Formation top picking / korelasi antar sumur semi-otomatis**
- Problem: picking top manual lambat dan tidak konsisten antar interpreter.
- Baseline konvensional: korelasi manual; DTW sederhana.
- Pendekatan ML: DTW + klasifikasi batas dengan konteks jendela; propagasi dari seed pick dengan confidence.
- Data: sumur dengan top berlabel (FORCE/Volve; ketersediaan top belum diverifikasi).
- Metrik: MAE kedalaman top pada sumur blind.
- Dampak acuan: tidak ada angka akurasi bersumber yang ditemukan; rujukan metode — [arXiv 2202.08869](https://arxiv.org/pdf/2202.08869).
- Risiko utama: tidak ada benchmark angka; ketersediaan label belum pasti.

**F11. Asisten petrofisika agentic (LLM mengorkestrasi tool deterministik + model ML)**
- Problem: workflow LAS ke Vsh/porosity/Sw ke pay summary berulang dan rawan salah urutan.
- Baseline konvensional: pengerjaan manual di software petrofisika.
- Pendekatan ML: lapisan kontrol deterministik (state, dependensi, stopping) + LLM untuk orkestrasi dan narasi; model F1/F5 sebagai tool.
- Data: sama dengan F1/F5.
- Metrik: kesesuaian hasil dengan pipeline referensi; tingkat pelanggaran dependensi; waktu penyelesaian.
- Dampak acuan: tidak ada angka kuantitatif; dasar desain dan failure mode — [JPT TWA 2026](https://jpt.spe.org/twa/designing-agentic-ai-systems-for-subsurface-workflows-lessons-from-automating-well-log-interpretation).
- Risiko utama: mudah terkesan "model complexity for its own sake"; lebih cocok sebagai lapisan demo final daripada inti abstrak.

**F12. Rantai terintegrasi satu lapangan (log ke facies/properti ke indikator kualitas reservoir ke forecast)**
- Problem: keputusan reservoir, sumur, dan permukaan dibuat terpisah.
- Baseline konvensional: workflow per disiplin.
- Pendekatan ML: gabungan F1/F5 + F3 pada Volve dengan propagasi uncertainty.
- Data: Volve (log, produksi, drilling).
- Metrik: metrik tiap tahap + konsistensi antar tahap.
- Dampak acuan: CLRM 2-7% NPV di atas pendekatan tradisional (studi simulasi) — [Stanford](https://purl.stanford.edu/kc218fg2056).
- Risiko utama: cakupan terlalu luas untuk tim tiga orang; tiap tahap menjadi dangkal.

### Inferences
- Peringkat kelayakan menimbang: ketersediaan data berlabel publik, adanya benchmark angka untuk dibandingkan, kemungkinan menghasilkan preliminary finding dalam 4 minggu, dan kemudahan demo. Peringkat dampak bisnis berbeda: F9, F7, F4, F8 lebih tinggi daripada F1, F2.
- Kombinasi yang menyeimbangkan kelayakan dan cerita: F1 atau F5 sebagai inti (ada benchmark keras, ada cerita low-resistivity pay Indonesia), dengan F11 sebagai antarmuka demo final. Alternatif berorientasi produksi: F3 + F4 (surveillance dan forecast untuk lapangan mature).
- Preliminary finding yang bisa dihasilkan cepat dan bernilai tinggi untuk bagian "expected results": tabel selisih skor random-split vs leave-one-well-out pada FORCE 2020, atau skill score ML vs Arps pada jendela forecast blind Volve.
- Framing drilling (F7, F9) sebaiknya hanya dipilih bila peneliti dataset mengonfirmasi data pemboran yang sudah bersih; jika tidak, waktu habis di parsing.

### Gaps
- Ketersediaan, lisensi, dan isi persis tiap dataset (Volve, FORGE, PDDA, 3W) adalah tugas peneliti dataset; butir "Data" di atas belum diverifikasi kecuali FORCE 2020 (Zenodo) dan 3W (abstrak).
- Tidak ada angka bersumber untuk: biaya rig harian Indonesia, biaya logging shear sonic, jam kerja interpretasi per sumur. Tanpa itu, konversi metrik ML ke rupiah/dolar harus ditulis sebagai asumsi.
- Novelty tiap framing belum dicek terhadap pemenang hackathon/lomba serupa.
- Semua butir bertanda [C] dan [I] perlu dibuka ulang sebelum dikutip di abstrak; kuota search habis sebelum verifikasi selesai.
