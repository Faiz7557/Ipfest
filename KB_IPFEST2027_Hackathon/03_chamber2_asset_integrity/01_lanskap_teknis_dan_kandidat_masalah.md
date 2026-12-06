# Lanskap Teknis ML untuk Asset Integrity, Automated Inspection & Safety Management (Chamber 2 IPFEST 2027) dan Kandidat Masalah

Tanggal riset: 2026-12-06. Catatan untuk penulis laporan.

**Cara membaca tingkat verifikasi (penting):**
- **[T]** = angka dibaca langsung dari halaman sumber yang dibuka (abstrak/halaman HTML).
- **[S]** = angka berasal dari ringkasan hasil pencarian (snippet), naskah lengkap BELUM dibuka. Wajib dicek ke naskah asli sebelum masuk abstrak lomba.
- **[V]** = klaim vendor / studi kasus pemasaran, bukan hasil peer-review.
- **[?]** = pemetaan angka ke URL tidak pasti (hasil pencarian mengembalikan beberapa URL sekaligus); URL yang dicantumkan adalah kandidat paling mungkin.
- Anggaran pencarian web habis di tengah riset (batas 200 pencarian per giliran, dipakai bersama agen lain). Beberapa sub-area karena itu hanya punya Gaps, bukan temuan. Ini ditandai eksplisit di tiap bagian.
- Tidak ada file yang diunduh. Tidak ada metrik yang dikarang; yang tidak ditemukan ditulis sebagai gap.

Konteks case (dibaca dari booklet): Chamber 2 meminta "predictive maintenance models that anticipate equipment failures from sensor and maintenance data, automated inspection tools that use computer vision to detect corrosion, cracks, or leaks, or early warning systems that detect abnormal operating conditions and unsafe acts before they escalate into incidents such as gas releases, fires, or well kicks", dengan tujuan "shift asset management from reactive repair to proactive, data-driven decision-making". Booklet juga menekankan "Rather than pursuing model complexity for its own sake, participants are expected to integrate engineering understanding with AI-powered approaches". Deadline abstrak: 5 Januari 2027 23:59 GMT+7. Sumber: `00_lomba_dan_case/sumber_asli/booklet_preliminary_case.txt`.

---

## 1. Predictive maintenance (ESP, rod pump, kompresor, turbin, pompa, valve, heat exchanger)

### Takeaway
Literatur ESP dan rotating equipment melaporkan peringatan dini dalam skala "beberapa hari" dan penurunan false alarm yang besar, tetapi hampir semuanya proof-of-concept, satu lapangan, atau klaim vendor; lead time yang dapat dipertahankan adalah "several days", bukan angka maksimum tunggal. Klasifikasi dynamometer card rod pump adalah sub-masalah yang paling matang secara akademik (akurasi ~82% dengan preprocessing tradisional, hingga 95.8% dengan normalisasi multi-skala), dengan kelemahan konsisten pada kelas langka dan kondisi majemuk.

### Cited Findings

**Konvensional vs prediktif (bukti kuantitatif)**
- Studi Kimberlite (wawancara 50 operator offshore global, Juni-Agustus 2016): operator dengan pendekatan "predictive, data-based maintenance" mengalami 36% lebih sedikit unplanned downtime dibanding pendekatan reaktif (2016) [S] — [paper Oktober 2016 berbasis data Kimberlite](https://nisusacorp.com/sites/default/files/2017-12/impact-of-digital-on-unplanned-downtime-study.pdf)
- Sistem rules-based konvensional pada gas turbine compressor memicu "more than 1,000 alerts ... for each compressor unit every month, most of which were false alarms"; model ML dilaporkan mendeteksi >88% anomaly events dengan pengurangan false alarm 99% (2023) [S][V] — [Baker Hughes / C3 AI case study](https://dam.bakerhughes.com/m/193a08720430d965/original/BHC3-Case-Study-AI-for-Reliability-033123.pdf)
- Pada deployment offshore rotating equipment, alert dari model masih memerlukan review manusia untuk diklasifikasi true/false positive (tahun tidak terkonfirmasi) [S] — [JPT: Framework for AI- and ML-based predictive maintenance for offshore rotating equipment](https://jpt.spe.org/framework-for-ai-and-ml-based-predictive-maintenance-for-offshore-rotating-equipment)
- Monitoring tradisional kompresor sentrifugal "susceptible to data outliers, resulting in frequent false alarms"; metode LSTM-PCA diklaim mengurangi false alarm pada data proses kompresor sentrifugal (2024) [S] — [PMC11623196](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11623196/)
- Deployment semi-supervised autoencoder pada dua turbine-driven gas compression train di satu platform offshore; ada contoh early warning sebelum shutdown, lead time tidak disebut di ringkasan [S][V] — [C3 AI blog](https://developer.c3.ai/blog/reliability/optimizing-asset-monitoring-ai-data-science-path-increased-reliability)

**ESP (electrical submersible pump)**
- Pilot pada 30 ESP: satu failure diprediksi akurat 12 hari sebelum terjadi; model ML terpisah menandai anomali signifikan 12 hari sebelum failure satu ESP. Catatan: angka 12 hari berasal dari SATU pompa (tahun tidak terkonfirmasi) [S] — [JPT: Artificial Intelligence Can Reduce ESP Failures](https://jpt.spe.org/artificial-intelligence-can-reduce-esp-failures)
- SPE-197806-MS (ADIPEC 2019): model tingkat sumur menangkap failure-prone wells dengan precision 90% dan accuracy 76%; model tingkat komponen membedakan pump failure dengan precision 92% dan accuracy 88%; estimasi manfaat "28.35% savings from total unscheduled ESP deferment"; blind test menangkap failure historis "days to months in advance" [S] — [Weatherford paper page](https://www.weatherford.com/documents/papers/2019/esp-well-and-component-failure-prediction-in-advance-using-engineered-analytics-a-breakthrough-in/)
- Tesis Ph.D.: jendela prediksi 3 jam sampai 7 hari sebelum failure; "as the prediction period extends beyond three days, it becomes more challenging to predict the true failures" [S] — [ShareOK repository](https://shareok.org/handle/11244/336890)
- SPE 229219: kombinasi physics-based expert rules dengan ML untuk meningkatkan deteksi failure-related events (tahun tidak terkonfirmasi, kemungkinan 2025) [S] — [JPT: Machine Learning Provides Reliable ESP Condition Monitoring](https://jpt.spe.org/machine-learning-provides-reliable-esp-condition-monitoring-restricted)
- Run life ESP: review atas paper terpublikasi menemukan rata-rata run life yang dilaporkan berkisar 10 sampai 66 bulan, mean 27 bulan; di North Sea "approaching four years" (data era 2000-an sampai 2010-an) [S][?] — [OGJ: ESP-1 Run-time analysis](https://www.ogj.com/drilling-production/production-operations/article/17209199/esp1-run-time-analysis-assesses-pump-performance); [Springer JPEPT 2021](https://link.springer.com/content/pdf/10.1007/s13202-021-01271-6.pdf)
- Analisis DIFA North Sea atas >130 failure (2006-2013): mayoritas disebabkan damaged/burned Motor Lead Extension (MLE), burned motor, dan damaged penetrator [S][?] — [dokumen Al-Sadah 2014 (salinan Scribd)](https://www.scribd.com/document/366511557/alsadah2014)
- Biaya workover ESP North Sea: USD 2 million per workover (studi kasus vendor) [S][V] — [SLB case study, North Sea scale squeeze](https://www.slb.com/resource-library/case-study-with-navigation/al/lift-iq-north-sea-scale-squeeze-cs)
- MTBF ESP di lapangan mature North Sea naik dari 794 ke 2,335 hari setelah program monitoring + engineered system [S][V] — [SLB case study](https://www.slb.com/resource-library/case-study-with-navigation/al/lift-iq-maximus-maxforte-north-sea-cs)
- Layanan production life cycle management "averts multiple workovers and saves USD 13 million, offshore Cameroon" [S][V] — [SLB case study](https://www.slb.com/resource-library/case-study-with-navigation/al/lift-iq-cameroon-cs)

**Rod pump: klasifikasi dynamometer card**
- Frontiers in Earth Science (2022), DOI 10.3389/feart.2022.852633: data Changqing Oilfield, 1,226 sumur, 864,576 record dynamometer card (tiap 10 menit, 1 Juni-31 Juli 2020), 19,510 sampel berlabel setelah cleaning, 24 kelas kondisi kerja (20 tunggal, 4 majemuk). Akurasi terbaik 95.8% (SE-ResNet50-II dengan multi-scale normalization + 5 kartu time-series). Baseline dengan normalisasi tradisional: Fourier descriptor + SVM 75.4%, geometric moment + SVM 78.3%, AlexNet 82.2%, LeNet5 81.3%, CNN-SVM 81.8% [T] — [Frontiers full text](https://www.frontiersin.org/articles/10.3389/feart.2022.852633/full)
- Kelemahan paper yang sama: recall terendah pada kondisi majemuk (rod vibration + gas influence 83.1%); kelas langka (plunger stuck 56 sampel, pumping while flowing 81 sampel); data hanya satu lapangan dua bulan; protokol evaluasi tidak konsisten (70/30 split vs 10-fold); jumlah kelas di tabel tidak cocok dengan teks (24 vs 25 baris) [T] — [Frontiers full text](https://www.frontiersin.org/articles/10.3389/feart.2022.852633/full)
- Mathematics (2023): 11 model deep learning (2 vision transformer, 9 CNN) untuk 11 kelas dynamograph, dibandingkan dengan human experts; abstrak menyatakan lebih cepat dan lebih akurat daripada junior dan mid-level experts; keterbatasan saat beberapa masalah pompa terjadi bersamaan. Angka akurasi persis tidak berhasil diambil (halaman 403) [S] — [MDPI Mathematics 11(23):4782](https://www.mdpi.com/2227-7390/11/23/4782)
- Sensors (2020): transfer learning + SVM untuk pengenalan otomatis kondisi kerja dari dynamometer card [S] — [PMC7582724](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7582724/)
- Sensors (2021): "it is still common to have doubts concerning the difficulty level of the dynamometer card classification task and best practices"; berguna sebagai referensi benchmarking [S] — [PMC8271678](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8271678/)

### Inferences
- Pola failure mode ML di predictive maintenance konsisten: (a) lead time memendek saat horizon prediksi diperpanjang, (b) false alarm adalah biaya utama dan alasan utama sistem rules-based ditinggalkan, (c) metrik "accuracy" tinggi sering menutupi recall rendah pada kelas langka. Abstrak tim sebaiknya melaporkan precision/recall per kelas dan lead time, bukan accuracy tunggal.
- Angka dampak vendor (99% false-alarm reduction, MTBF hampir 3x) tidak boleh ditulis sebagai "expected result" tim; lebih aman dipakai sebagai konteks "what industry reports" dengan label vendor.
- Untuk tim mahasiswa, rod pump dynamometer card lebih matang secara metodologi daripada ESP, tetapi ketersediaan dataset publiknya harus dikonfirmasi oleh peneliti dataset (paper-paper di atas memakai data lapangan privat).
- Kombinasi physics-based rules + ML (SPE 229219) selaras dengan tuntutan booklet "integrate engineering understanding with AI-powered approaches".

### Gaps
- [BELUM TERVERIFIKASI, tanpa URL] Deskripsi praktik konvensional yang diminta (run-to-failure, time-based preventive maintenance, condition monitoring, RCM, RBI API 580/581, vibration severity ISO 10816/20816) tidak sempat dicarikan sumber primernya karena anggaran pencarian habis. Penulis laporan jangan mengutip detail standar tersebut dari catatan ini; cukup sebut nama standar dan cari halaman resmi API/ISO.
- Tidak ditemukan sumber untuk: gas-lift valve failure prediction, reciprocating compressor valve fault classification, heat exchanger fouling prediction, control valve stiction ML, remaining useful life (RUL) khusus aset migas, dan survival analysis pada maintenance log. Tidak dicari karena anggaran habis, bukan karena literaturnya tidak ada.
- Halaman JPT untuk ESP, kick detection, line-of-fire, dan offshore rotating equipment mengembalikan konten kosong saat dibuka; nomor paper SPE, tahun, dan operator belum terkonfirmasi.
- Tidak ada angka lead time tervalidasi (dalam hari) untuk kompresor sentrifugal atau gas turbine offshore.
- Share biaya maintenance terhadap opex migas: tidak ditemukan sumber primer.

---

## 2. Pipeline dan static equipment (korosi, ILI, burst pressure, leak detection, third-party interference)

### Takeaway
ML umumnya dilaporkan mengungguli model korosi empiris (de Waard-Milliams, NORSOK M-506) dan memberi R2 > 0.99 untuk burst pressure, tetapi buktinya didominasi studi satu lokasi dengan data kecil atau data hasil FEA. Temuan paling penting untuk desain evaluasi: sebuah audit November 2026 menunjukkan akurasi leak detection turun dari 93.3% menjadi 59.1% ketika diuji pada kondisi aliran yang belum pernah dilihat.

### Cited Findings

**Prediksi laju korosi**
- Metode tradisional prediksi laju korosi CO2 dikategorikan sebagai model empiris "(e.g., De Waard-Milliams, Norsok M, Nesic, and Jepson formulas" (review 2025) [S] — [MDPI Processes 13(10):3174](https://www.mdpi.com/2227-9717/13/10/3174)
- Paper 2025 mengusulkan hybrid ML model untuk prediksi korosi pipa gas alam (data pipa di China barat), dibandingkan dengan delapan model prediksi lain; paper yang sama mengutip studi wet-gas di mana model W22 (perbaikan linear-fit atas De Waard 95) mengurangi average error 81.32% dibanding De Waard 95 [S] — [MDPI Applied Sciences 15(4):2023](https://www.mdpi.com/2076-3417/15/4/2023)
- Studi pipa multifasa bawah laut di South China Sea: pendekatan multiple regression dengan prediction error 6.29%, dilaporkan "much better than the Norsok M506 model" (tahun tidak terkonfirmasi) [S][?] — [MDPI Applied Sciences 15(4):2023, bagian tinjauan pustaka](https://www.mdpi.com/2076-3417/15/4/2023)
- Bukti berlawanan: pada data piping kilang, ARIMA dan ARMA "were comparatively the best at predicting the corrosion rates", sedangkan Random Forest menghasilkan percentage error 99% ke atas (IISE 2022) [S] — [NSF PAR 10400297](https://par.nsf.gov/servlets/purl/10400297)
- CUI: model ANN untuk laju korosi di bawah insulasi yang menggabungkan data eksperimen dan lapangan (2019) [S] — [MDPI Sustainability 11(23):6853](https://www.mdpi.com/2071-1050/11/23/6853/html)
- CUI sulit dideteksi: kerusakan "remains unnoticed until insulation is removed or advanced NDT techniques, such as infrared thermography, are used"; pelepasan insulasi mahal dan lama; NDT bisa false positive/negative [S] — [US patent 10533937](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10533937)
- AMPP (2024) menggambarkan pendekatan prediktif CUI yang membantu inspektur memprioritaskan lokasi dan kedalaman inspeksi [S] — [AMPP blog](https://blogs.ampp.org/protectperform/new-modeling-approach-for-predicting-corrosion-under-insulation)

**Burst pressure / remaining strength**
- Cai et al. (2022): ANN, SVM, dan linear regression dilatih pada burst test pipa terkorosi single-defect; model ML "present an improved performance for predicting corroded pipe strength"; nilai R2 tidak ada di ringkasan [S] — [TU Delft repository](https://repository.tudelft.nl/record/uuid:f20e0931-1a72-4ead-8f19-298ef157822f)
- Persamaan analitik turunan FEA untuk interacting defects dengan combined loading: R2 0.9921, percentage error −9.39% sampai 4.63% terhadap FEA (2021) [S] — [JMSE 9(3):281](https://mdpi.com/2077-1312/9/3/281)
- Studi lanjutan (2022): R2 0.9998, error −1.16% sampai 1.78%; DNV "was more conservative in its prediction than the new equation" [S] — [JMSE Mar 2022 (DOAJ)](https://doaj.org/article/0e8fedfa83f246f98942a4b4cc9e75d0)
- Satu studi melaporkan R2 0.9992 untuk ANN terhadap hasil burst test eksperimen (2021) [S][?] — [Mathematics 9, 2582 (BCU repository)](https://www.open-access.bcu.ac.uk/14503/1/mathematics-09-02582-v2.pdf)
- B31G dan DNV digambarkan "conservative"; DNV tidak akurat untuk high-toughness pipes dan validasinya berbasis burst test pada grade API 5L X45 sampai X65; ML butuh training set besar yang sulit diperoleh [S][?] — [Springer s42452-025-07391-6 (2025)](https://link.springer.com/10.1007/s42452-025-07391-6)

**Leak detection**
- Metode negative pressure wave memberi data tekanan presisi tinggi tetapi "suffers from long response times and high false alarm rates" [S][?] — [PMC12030892](https://pmc.ncbi.nlm.nih.gov/articles/PMC12030892/)
- Review: leak detection berbasis pressure wave di pipa gas (Measurement, 2024) [S] — [indeks OUCI](https://ouci.dntb.gov.ua/works/42BPWJm4); review leak localization akustik [S] — [PolyU repository](https://ira.lib.polyu.edu.hk/bitstream/10397/97573/1/Hu_Comprehensive_Review_Acoustic.pdf)
- Acoustic emission + ML (SVM, decision tree, naive Bayes) untuk pinhole leak berbagai ukuran (Sensors 2023) [S] — [PMC10057666](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10057666/)
- Satu studi melaporkan model SVM dengan akurasi 98.6% pada rentang kondisi operasi yang luas (tahun tidak terkonfirmasi) [S][?] — [PMC12694107](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12694107/)
- AUDIT PENTING (arXiv 2611.19965, 15 November 2026): model leak detection berbasis tekanan untuk pipa dua fasa gas-liquid mencapai 93.3% accuracy pada evaluasi within-condition, tetapi hanya 59.1% pada leave-one-condition-out di lima belas kondisi aliran yang belum dilihat; false-alarm rate naik ke 34.1% dan missed-detection rate ke 10.2%. Penurunan terjadi pada semua classifier yang diuji; dataset akustik independen menunjukkan penurunan serupa "toward chance-level". Kutipan: "near-perfect reported accuracy did not translate into reliable operation at unseen flow conditions." [T] — [arXiv:2611.19965](https://arxiv.org/abs/2611.19965)

**Third-party interference dengan fiber optic DAS**
- Deteksi ancaman intrusi 85.6% dengan false alarm rate 8.0% (STNet, 2024); pendekatan unsupervised 91.5% dengan false alarm rate 7.2% (2023) [S][?] — [AAAI 2024](https://ojs.aaai.org/index.php/AAAI/article/view/30264/32255); [arXiv:2312.11583](https://arxiv.org/html/2312.11583v2)
- Sistem serat optik 33 km dengan deep neural network (CLDNN) untuk klasifikasi third-party intrusion (2019); metrik tidak ada di ringkasan [S] — [arXiv:1904.11546](https://export.arxiv.org/pdf/1904.11546)
- Deep learning berbasis citra memberi event detection delay enam kali lebih rendah dan execution time dua belas kali lebih rendah dari ML klasik; false alarm sekitar satu per bulan selama uji 1 tahun (Sensors 2021) [S] — [PMC8618866](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8618866/)
- φ-OTDR DAS + 1-D CNN untuk klasifikasi intrusi pipa migas [S] — [PMC12725682](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12725682/)

**Statistik insiden pipa**
- PHMSA mempublikasikan 20-year trends per jenis sistem (gas distribution, gas gathering, gas transmission, hazardous liquids, LNG) untuk serious, significant, dan all reported incidents; halaman bersifat interaktif sehingga angka terkini tidak terambil [S] — [PHMSA Pipeline Incident 20 Year Trends](https://www.phmsa.dot.gov/data-and-statistics/pipeline/pipeline-incident-20-year-trends)
- Peringatan tren: kriteria pelaporan hazardous liquid berbasis volume diturunkan dari 50 barrels ke 5 gallons, sehingga jumlah insiden terlapor naik [S] — [arsip halaman PHMSA](https://webarchive.library.unt.edu/web/20170118202130mp_/http://www.phmsa.dot.gov/pipeline/library/data-stats/pipelineincidenttrends)
- Laporan PHMSA 2011 (data lama): korosi 133 insiden atau 24% dari significant onshore hazardous liquid incidents [S] — [PHMSA Secretary's Infrastructure Report](https://www.phmsa.dot.gov/sites/phmsa.dot.gov/files/docs/Secretarys%20Infrastructure%20Report_Revised%20per%20PHC_103111.pdf)
- EGIG (data 1970-1998, lama): external interference adalah penyebab utama, sekitar 0.280 insiden per 1,000 km-year [S] — [OGJ](https://www.ogj.com/home/article/17221225/database-reflects-recent-trends-in-european-gas-pipeline-failures)
- EGIG 12th Report terbit Desember 2024 (angka tidak terambil) [S] — [MARCOGAZ](https://www.marcogaz.org/?p=20478)

### Inferences
- Klaim "ML mengalahkan de Waard/NORSOK" valid sebagai arah, tetapi tidak sebagai angka universal: ada counter-example (ARIMA mengalahkan Random Forest pada data kilang). Framing yang aman: ML sebagai koreksi residual di atas model mekanistik (hybrid), bukan pengganti.
- Burst pressure adalah kandidat bagus untuk "physics-informed" karena baseline code (B31G, DNV-RP-F101) eksplisit, konservatismenya terdokumentasi, dan data burst test tersebar di tabel paper; nilai tambah tim bisa berupa kuantifikasi ketidakpastian, bukan sekadar R2.
- Audit arXiv 2611.19965 memberi tim sebuah sudut novelty murah: memakai evaluasi condition-blocked / leave-one-well-out dan melaporkan false-alarm rate serta missed-detection rate. Ini berlaku lintas sub-area (3W, rod pump, leak detection).
- Angka false alarm DAS (7-8%) masih tinggi untuk pipa ratusan kilometer; ini menjelaskan mengapa human-in-the-loop tetap diperlukan.

### Gaps
- ILI run-to-run matching dan defect growth dari data MFL/UT: tidak ada temuan (pencarian gagal karena anggaran habis).
- API RP 1130 (CPM), API RP 1175, mass balance, DTS: tidak ada sumber yang berhasil diambil. [BELUM TERVERIFIKASI] jangan mengutip sensitivitas CPM dari catatan ini.
- Angka PHMSA terkini (jumlah significant incidents, share korosi 20 tahun terakhir), tabel penyebab EGIG 11th/12th, dan seluruh statistik CONCAWE: tidak diperoleh. Data PHMSA bisa ditabulasi sendiri dari flagged incident files (serahkan ke peneliti dataset).
- Mekanisme korosi (CO2, H2S, MIC, erosion) dan mekanika ASME B31G / DNV-RP-F101: [BELUM TERVERIFIKASI, tanpa URL primer]; hanya disebut tidak langsung oleh paper di atas.
- Klaim "40% to 60% of maintenance costs are allocated for CUI piping" hanya muncul sebagai kutipan sekunder tanpa laporan primer di [MDPI Sustainability 2019](https://www.mdpi.com/2071-1050/11/23/6853/html); jangan dipakai sebagai fakta.

---

## 3. Automated visual inspection (computer vision)

### Takeaway
Deteksi dan segmentasi korosi dengan keluarga YOLOv8 melaporkan mAP di atas 95% pada dataset buatan sendiri yang tidak dapat dibandingkan satu sama lain; optical gas imaging menunjukkan deteksi biner hampir sempurna tetapi klasifikasi ukuran leak ambruk (39.1% untuk 8 kelas). Vision-language model untuk inspeksi industri aktif diteliti (2024-2026), tetapi tidak ditemukan benchmark khusus korosi dan satu benchmark menyimpulkan teks hanya berperan sebagai prior lemah.

### Cited Findings

**Korosi: deteksi, segmentasi, severity grading**
- Improved YOLOv8 untuk corrosion-grade recognition pada permukaan logam: mAP 96.3%, F1 93.6%, dilaporkan di atas Faster R-CNN (2025) [S] — [PMC12030924](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12030924/)
- Perbandingan YOLOv5 vs YOLOv8 untuk segmentasi korosi: YOLOv8 lebih cepat dan lebih akurat lintas dataset; YOLOv5 tertinggal terutama pada permukaan korosi tidak beraturan (Array, Juli 2024) [S] — [DOAJ record](https://doaj.org/article/d8944116ce084a99a4849cb178770d43)
- Dua tahap YOLOv8 (lokalisasi peralatan) + DDRNet (segmentasi korosi) untuk peralatan gardu: multi-head attention menaikkan mAP 5.8 poin dan mIoU 9.7 poin pada dataset buatan sendiri; 48.7% lebih cepat dari metode satu tahap (Energies, Desember 2024) [S] — [MDPI Energies 17(24):6404](https://www.mdpi.com/1996-1073/17/24/6404)
- YOLOv8-seg + klasifikasi severity (citra SEM): mean IoU 89.91, mask mAP@50 98.6, ROC-AUC 94.69 (preprint Januari 2026, belum peer-review) [S] — [Preprints.org 202601.1978](https://www.preprints.org/manuscript/202601.1978)
- Segmentasi localized corrosion dengan texture refinement module "substantially enhances the efficacy and efficiency" (INL, 2025) [S] — [OSTI 2581229](https://www.osti.gov/pages/servlets/purl/2581229)
- Mobile robot untuk interior pipa baja: ResNet-18, YOLOv8-seg, DeepLabV3 dievaluasi dengan accuracy, sensitivity, F1, mean IoU (2025); angka tidak ada di ringkasan [S] — [MDPI 2624-5558/7/1/21](https://www.mdpi.com/2624-5558/7/1/21/htm)

**Optical gas imaging (leak / gas release)**
- GasNet (Applied Energy 2020; arXiv 2019): CNN pada video infrared; sekitar 1 juta frame berlabel, leak rate 5.3-2051.6 g CH4/h, jarak 4.6-15.6 m; akurasi terbaik sekitar 99%, keseluruhan di atas 95%; >97% untuk leak besar (~710 g CH4/h) pada jarak dekat (~5-7 m); performa turun pada jarak jauh [S] — [arXiv:1904.08500](https://arxiv.org/abs/1904.08500)
- VideoGasNet (2022): leak/non-leak biner mendekati 100%, tetapi klasifikasi tiga kelas sekitar 78% dan delapan kelas turun ke 39.1% [S] — [Stanford EAO publication page](https://eao.stanford.edu/publications/journal-articles/videogasnet-deep-learning-natural-gas-methane-leak-classification)
- Paper 2025 mencatat metode-metode ini bergantung pada dataset dengan background yang relatif sederhana [S] — [Frontiers in Physics 2025](https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2025.1603047/epub)
- Infrared imaging + Gas-Faster R-CNN untuk deteksi methane leak otomatis (2025) [S] — [PMC12473300](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12473300/)

**Vision-language model dan zero-shot anomaly detection**
- Benchmark TGAD (arXiv Juni 2026): teks berperan sebagai "weak class-level prior" dan tidak andal mengarahkan keputusan [S] — [arXiv:2606.01992](https://arxiv.org/abs/2606.01992)
- VMAD (2024): multimodal LLM untuk zero-shot anomaly detection; dataset RIAD 28,040 citra, 24 kategori objek, 15 tipe defect [S] — [arXiv:2409.20146](https://arxiv.org/abs/2409.20146)
- Analisis pendekatan CLIP (WinCLIP, AnomalyCLIP) untuk zero-/few-shot anomaly classification dan segmentation (Januari 2026) [S] — [arXiv:2601.13440](https://arxiv.org/abs/2601.13440)
- GenAU (2026): satu model instruction-following untuk deteksi, segmentasi, klasifikasi multi-tipe, dan deskripsi defect [S] — [arXiv:2607.01049](https://arxiv.org/abs/2607.01049)
- ZSG-IAD (2026): menerima RGB, citra sensor, dan 3D point cloud; menghasilkan laporan terstruktur dan mask defect tingkat piksel [S] — [arXiv:2604.17949](https://arxiv.org/abs/2604.17949)
- InspectorGPT (2026): membandingkan citra query dengan referensi bebas defect, meniru cara kerja inspektur manusia [S] — [arXiv:2608.29783](https://arxiv.org/abs/2608.29783)

### Inferences
- Angka mAP/IoU korosi tidak sebanding antar-paper (dataset privat, domain berbeda: gardu, SEM, permukaan logam lab). Tim sebaiknya tidak menjanjikan angka mAP tertentu; lebih kuat menjanjikan protokol: split per-aset/per-lokasi, laporan recall pada severity tertinggi, dan uji lintas-dataset.
- Pola OGI (biner mudah, kuantifikasi sulit) kemungkinan berlaku juga untuk korosi: "ada/tidak ada korosi" mudah, "grade severity" sulit. Severity grading yang dipetakan ke tindakan (monitor / repair / replace) adalah nilai tambah engineering.
- VLM paling realistis diposisikan sebagai lapisan pelaporan (mengubah deteksi menjadi draf inspection finding) dengan detektor khusus sebagai pengambil keputusan, mengingat temuan TGAD.
- Nilai bisnis inspeksi otomatis terletak pada prioritisasi (di mana insulasi dibuka, di mana rope-access dikirim), bukan menggantikan inspektur.

### Gaps
- Tidak ada temuan (pencarian tidak terlaksana karena anggaran habis) untuk: crack detection, coating failure, CUI via thermal imaging, flange/bolt anomaly, analog gauge reading, spill detection, Mask R-CNN, segmentation transformer, SAM / fine-tuning SAM, few-shot dan synthetic data untuk inspeksi, serta metrik drone / crawler / ROV.
- Tidak ada sumber untuk workflow konvensional (inspeksi manual, rope access, biaya scaffolding, variabilitas antar-inspektur) dan keterbatasannya.
- Tidak ditemukan benchmark VLM khusus korosi atau khusus aset migas.
- Tidak ada angka field validation untuk deteksi korosi di fasilitas migas yang beroperasi.

---

## 4. Process safety early warning (alarm, abnormal event sumur, kick, gas release, well integrity)

### Takeaway
Petrobras 3W Dataset 2.0.0 (2,228 instance, 10 kelas, 42 sumur nyata, lisensi CC BY 4.0) adalah fondasi publik paling kuat di chamber ini, dengan hasil terpublikasi F1 87-92% dan akurasi hingga 94%, tetapi protokol antar-paper berbeda sehingga belum ada angka pembanding tunggal. Untuk kick detection, indikator permukaan konvensional (pit volume, delta flow) terdokumentasi lambat dan sering false alarm, namun bukti ML tervalidasi lapangan masih tipis.

### Cited Findings

**Alarm management dan batasnya**
- ANSI/ISA-18.2 mendefinisikan alarm flood sebagai "10 or more annunciated alarms in any 10-minute period per operator"; EEMUA 191 merekomendasikan alarm rate operasi normal di bawah 1 alarm per 10 menit dan kurang dari sepuluh alarm dalam 10 menit pertama setelah major upset [S] — [Emerson: Alarm Management by the Numbers](https://d1-live.emerson.com/documents/automation/article-alarm-management-by-numbers-deltav-en-38292.pdf); [Chemical Engineering: Alarm Management By the Numbers](https://www.chemengonline.com/alarm-management-numbers/)
- EEMUA 191 Edition 4 terbit November 2024 [S] — [EEMUA contents page](https://eemua.org/getattachment/9d3f8071-55c3-49bf-a74a-3bf6ad4a2e0f/Contents-EEMUA-Publication-191-Edition4-November-2024.pdf)
- Insiden BP Toledo Refinery (temuan CSB): operator menerima jauh lebih dari 10 alarm per 10 menit secara rata-rata "for nearly 12 hours preceding the incident" [S] — [ringkasan laporan CSB](https://psmreport.substack.com/p/chemical-safety-board-report-alarm)

**Undesirable event di sumur: Petrobras 3W**
- 3W Dataset 2.0.0 (arXiv 25 Juni 2025): 2,228 instance (v1.0.0: 1,984); 1,119 real, 1,089 simulated, 20 hand-drawn; 42 sumur nyata (naik dari 21); 27 variabel per instance (antara lain P-PDG, P-TPT, P-MON-CKP, P-JUS-CKP, QGL, T-TPT); 1 Hz; format Apache Parquet; lisensi CC BY 4.0 [T] — [arXiv:2507.01048](https://arxiv.org/html/2507.01048v1)
- Kelas 3W v2: 0 Normal Operation; 1 Abrupt Increase of BSW; 2 Spurious Closure of DHSV; 3 Severe Slugging; 4 Flow Instability; 5 Rapid Productivity Loss; 6 Quick Restriction in PCK; 7 Scaling in PCK; 8 Hydrate in Production Line; 9 Hydrate in Service Line [T] — [arXiv:2507.01048](https://arxiv.org/html/2507.01048v1)
- Keterbatasan yang dinyatakan penulis 3W: pada data nyata, missing variables, frozen variables, dan outlier sengaja tidak ditangani; statistik dataset: 41,109 nilai variabel hilang (65.90%), 6,095 frozen (9.77%), 4,028,400 observasi tanpa label (5.26% dari 76,587,318). Data simulasi berasal dari satu model OLGA dan satu sumur, tanpa noise. Paper tidak melaporkan hasil benchmark [T] — [arXiv:2507.01048](https://arxiv.org/html/2507.01048v1)
- Sumber resmi dataset dan paper asli (JPSE 2019, DOI 10.1016/j.petrol.2019.106223) [S] — [GitHub petrobras/3W](https://www.github.com/petrobras/3W); [UCI dataset 540](https://archive.ics.uci.edu/dataset/540)
- Random forest pada tujuh kelas fault 3W: akurasi 94% untuk deteksi real events; eksperimen lain di paper yang sama hingga 90% (JPSE 197, 107879, 2021) [S] — [salinan penulis (UFRJ)](https://www.smt.ufrj.br/~sergioln/papers/IJ36.pdf)
- LSTM untuk klasifikasi anomali supervised pada 3W (real instances), jendela 60/120/180 detik, empat fitur tekanan dan temperatur; F1 puncak 92% pada jendela 120 detik; LSTM konsisten terbaik dibanding RNN dan GRU. Jurnal LEMIGAS, Indonesia, 21 November 2025, DOI 10.29017/scog.v48i4.1819 [T] — [Scientific Contributions Oil and Gas 48(4)](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/view/1819)
- Anomaly detection sumur produksi: Local Outlier Factor F1 87.0% pada real instances dan 91.5% pada simulated instances dengan feature extraction (JPEPT, DOI 10.1007/s13202-023-01710-6). Ringkasan tidak menyebut 3W secara eksplisit [S] — [Springer PDF](https://link.springer.com/content/pdf/10.1007/s13202-023-01710-6.pdf)
- Random forest + temporal convolutional network untuk deteksi real-time dan regresi probabilitas event (PRICAI 2023); abstrak tidak memberi angka [T] — [arXiv:2310.08737](https://arxiv.org/abs/2310.08737)

**Kick detection saat drilling**
- Review 2025: indikator permukaan seperti pit volume dan delta flow "are often limited by data transmission delays and frequent false alarms" [S] — [MDPI Processes 13(7):2162](https://www.mdpi.com/2227-9717/13/7/2162)
- Dalam review yang sama: model gradient-boosted decision tree dengan data MWD mencapai 50% anomaly detection dengan rata-rata 53% false alarm; LSTM dengan D-exponent dan riser pressure dilaporkan mengurangi false dan missed alarm [S] — [MDPI Processes 13(7):2162](https://www.mdpi.com/2227-9717/13/7/2162)
- 1D CNN autoencoder pada data lapangan: recall 100% dan "31% reduction in the historical false kick rate (FKR)" (tahun dan nomor SPE tidak terkonfirmasi) [S] — [JPT: Autoencoders for Early Kick Detection](https://jpt.spe.org/autoencoders-for-early-kick-detection-improving-safety-in-offshore-oilwell-drilling)
- Studi pilot-scale rig (SPE Journal 2021): klasifikasi tingkat alarm gas kick dari data surface, riser, dan downhole; recall tiap tingkat alarm > 0.9 [S] — [LSU repository](https://repository.lsu.edu/petroleum_engineering_pubs/669)
- SVM-linear: accuracy 0.968, false alarm rate 0.11, missed alarm rate 0.06 (2020) [S][?] — [Springer SN Applied Sciences s42452-020-2962-2](https://link.springer.com/10.1007/s42452-020-2962-2)
- Tesis: sinyal tekanan dan aliran abnormal adalah indikator awal yang kuat, tetapi "solely relying on them can increase susceptibility to false alarm" [S] — [Memorial University thesis](https://research.library.mun.ca/14569/)

**Gas release**
- Lihat temuan optical gas imaging di bagian 3 (GasNet, VideoGasNet).

### Inferences
- 3W adalah kandidat nomor satu untuk tim: data publik berlisensi terbuka, dari operator nyata, selaras langsung dengan frasa booklet "abnormal operating conditions", dan sudah ada paper dari jurnal Indonesia (LEMIGAS 2025) yang membuktikan topik ini dapat dikerjakan tim universitas lokal.
- Celah yang bisa diisi tim pada 3W: (a) evaluasi leave-one-well-out (42 sumur memungkinkan ini), (b) early warning sebelum fase steady fault memakai label transient, (c) robust terhadap 65.90% nilai hilang, (d) keluaran yang bisa dijelaskan kepada production engineer, (e) metrik operasional: false alarm per sumur per hari dan lead time.
- Kelas hydrate dan scaling punya penjelasan fisik yang jelas (termodinamika, penurunan tekanan di choke), cocok untuk fitur physics-informed.
- Kick detection menarik secara naratif (booklet menyebut "well kicks", dan Indonesia punya kasus YYA-1), tetapi bukti lapangan tipis dan data publik berlabel tidak teridentifikasi; risiko tinggi untuk enam minggu.

### Gaps
- Biaya abnormal situation (angka populer "USD 20 billion per year" dari ASM Consortium): TIDAK terverifikasi oleh pencarian; jangan dikutip.
- Tidak ada benchmark 3W tunggal yang membandingkan metode secara apple-to-apple; tabel hasil dari paper Marins 2021 dan arXiv 2310.08737 belum dibaca penuh.
- Tidak ada temuan untuk: multivariate process anomaly detection di fasilitas permukaan (misalnya Tennessee Eastman sebagai proxy), fire/flame detection, lost circulation detection, sustained casing pressure dan annulus monitoring.
- Kelemahan batas alarm konvensional (fixed high/low limit) hanya didukung secara tidak langsung oleh definisi alarm flood; tidak ada sumber primer tentang nuisance alarm rate di fasilitas migas.

---

## 5. Unsafe acts dan HSE (PPE, red zone, line of fire, NLP laporan insiden)

### Takeaway
Data IOGP memberi pembenaran terkuat untuk sub-area ini: 85% insiden fatal 2025 melibatkan pelanggaran Life-Saving Rules, dan "line of fire" (caught-between, struck-by, dropped objects) adalah penyebab utama kematian. Computer vision untuk red zone dan line-of-fire sudah dikomersialkan dan dipublikasikan di SPE, tetapi metrik kuantitatif terverifikasi dan pembahasan privasi tidak berhasil diperoleh.

### Cited Findings

**Indikator dan statistik keselamatan**
- IOGP data 2025: 52 fatality; fatal accident rate naik 75% terhadap 2024 dan 62% terhadap rata-rata 5 tahun; jam kerja terlapor turun 7%; TRIR turun 6%; 5 kejadian multi-fatality (17 korban) dan 35 kejadian single-fatality [T] — [IOGP Safety Directorate Reflections, Juni 2026](https://www.iogp.org/blog/oil-and-gas-safety/safety-directorate-reflections/monthly-reflections-june-2026/)
- Penyebab utama fatality 2025: line of fire (caught-between, struck-by, dropped objects); explosion, fire, burns; falls from height. Aktivitas utama: maintenance, land transport, drilling [T] — [IOGP, Juni 2026](https://www.iogp.org/blog/oil-and-gas-safety/safety-directorate-reflections/monthly-reflections-june-2026/)
- 85% insiden fatal 2025 melibatkan pelanggaran satu atau lebih dari 9 IOGP Life-Saving Rules; sejak 2018 proporsinya 75% sampai 93% per tahun [T] — [IOGP, Juni 2026](https://www.iogp.org/blog/oil-and-gas-safety/safety-directorate-reflections/monthly-reflections-june-2026/)
- IOGP data 2024: 32 fatality dalam 21 insiden; FAR 0.77 (2023: 0.82); TRIR 0.81 (2023: 0.84); LTIR 0.24; jam kerja terlapor naik 26%; "Explosion, fire or burns" penyebab utama [S] — [JPT](https://jpt.spe.org/report-presents-complex-safety-picture-as-fatalities-rise-but-fatality-rate-dips); [IOGP bookstore](https://www.iogp.org/bookstore/product/iogp-safety-performance-indicators-2024-data/)
- Tier 1 dan Tier 2 process safety events adalah "predominantly lagging indicators related to Loss of Primary Containment" [S] — [IOGP Process safety events 2024 data](https://www.iogp.org/bookstore/product/iogp-safety-performance-indicators-process-safety-events-2024-data/)

**Computer vision untuk PPE, red zone, line of fire**
- RFA-YOLO (modifikasi YOLOv4) mendeteksi orang, helm, dan workwear di offshore drilling platform; paper mencatat metode PPE yang ada kebanyakan untuk lokasi konstruksi dan hanya memeriksa helm (Complex & Intelligent Systems, Maret 2023) [S] — [DOAJ record](https://doaj.org/article/7cf1f91c287248f58e8d2d6c4e888b7d)
- SPE 221066: computer vision memetakan jalur pergerakan peralatan di rig floor dari area rotary dan menandai orang yang melanggar line of fire [S] — [JPT](https://jpt.spe.org/computer-vision-approach-to-line-of-fire-risk-detection-advances-oilfield-safety)
- Abstrak industri (MEOS GEO 2023): sistem AI mendeteksi peralatan rig floor dan gerakannya untuk mengurangi risiko di sekitar rotary table, yang diklasifikasikan sebagai "red zone" [S] — [Search and Discovery abstract](https://www.searchanddiscovery.com/abstracts/pdf/2023/91204meosgeo/abstracts/ndx_javay.pdf)
- Artikel JPT menggambarkan deteksi objek real-time keluarga YOLO per camera feed sebagai baseline industri, dan berargumen nilai muncul ketika hasilnya masuk ke proses HSE, bukan berjalan terpisah [S] — [JPT: AI Eyes on the Rig](https://jpt.spe.org/ai-eyes-on-the-rig-computer-vision-boosts-oilfield-safety)
- Sistem red zone komersial memakai computer vision dengan GPU dan jaringan kamera [S][V] — [NVIDIA blog](https://blogs.nvidia.com/blog/rolloos-red-zone-system-ai/); dual-activity vessel dapat membutuhkan hingga sepuluh kamera untuk cakupan rig floor [S] — [AOGR](https://www.aogr.com/magazine/markets-analytics/ai-driven-cameras-help-drilling-rig-crews-maximize-safety-and-efficiency)
- Clip2Safety (arXiv Agustus 2024): framework VLM empat modul (scene recognition, visual prompt generation, safety items detection, fine-grained attribute verification); diuji pada enam skenario; abstrak mengklaim akurasi di atas VLM question-answering dan inferensi "two hundred times faster"; tidak ada angka numerik maupun perbandingan kuantitatif dengan YOLO di abstrak [T] — [arXiv:2408.07146](https://arxiv.org/abs/2408.07146)

**NLP pada laporan insiden**
- Supervised ML + keyword analysis pada 15,000 laporan insiden (process dan occupational) dari tiga perusahaan oil sands Alberta, diklasifikasi menurut tipe insiden dan konsekuensi [S] — [University of Alberta thesis](https://era.library.ualberta.ca/items/2440a064-b3f2-46b9-85e2-a4f8a768e52a)
- Klasifikasi teks laporan kecelakaan migas dan aviasi untuk mengidentifikasi human error dan influencing factors (Safety Science, 2021) [S] — [Strathprints](https://strathprints.strath.ac.uk/78745/1/Morais_etal_SS_2021_Identification_of_human_errors_and_influencing_factors_a_machine_learning_approach.pdf)
- NLP pada preliminary hazard analysis report kilang untuk mengenali ciri rare risk events (ESREL 2022) [S] — [Politecnico di Milano repository](https://re.public.polimi.it/bitstream/11311/1260225/1/S29-02-199.pdf)
- Encoding record insiden heterogen ke vektor lalu XGBoost untuk menandai potensi serious injury and fatality (Scientific Reports, 2024, DOI 10.1038/s41598-024-58824-y); metrik tidak terambil [S] — [Springer](https://link.springer.com/10.1038/s41598-024-58824-y)
- SVM, Random Forest, FastText, BERT dilatih pada data publik MSHA lalu diuji pada laporan internal mitra (termasuk migas) sebagai transfer learning untuk leading indicators (2023) [S] — [University of Arizona](https://miningsh.arizona.edu/sites/default/files/documents/Brown-2023-MultiClass-Classifiers-Leading-Indicators.pdf)
- Dataset insiden high-pressure gas dengan anotasi pakar (arXiv 2023) [S] — [arXiv:2310.12074](https://arxiv.org/abs/2310.12074)

### Inferences
- Rantai argumen yang bisa dipakai abstrak: lagging indicators (FAR, TRIR, Tier 1/2 PSE) terlambat; pelanggaran LSR hadir di 75-93% insiden fatal; maka deteksi otomatis pelanggaran LSR (line of fire, working at height, PPE) adalah leading indicator yang terukur. Semua angka pendukungnya dari IOGP [T].
- PPE detection saja tergolong komoditas; diferensiasi ada pada logika zona dinamis (red zone aktif hanya saat peralatan bergerak) dan integrasi ke proses HSE, sesuai argumen JPT.
- NLP atas laporan insiden layak dikerjakan jika data teks publik tersedia (laporan fatal incident IOGP gratis di bookstore; narasi PHMSA); ini jalur dengan kebutuhan komputasi rendah.

### Gaps
- Angka mAP PPE detection pada benchmark publik: tidak diperoleh (pencarian gagal karena anggaran habis).
- Privasi dan deployment (anonimisasi wajah, edge inference, persetujuan pekerja, regulasi data pribadi Indonesia): tidak ada sumber. [BELUM TERVERIFIKASI] UU PDP Indonesia relevan tetapi tidak dicari.
- Klaim "near-miss turun 30-60%" dari otomasi red-zone/PPE di [Rigzone](https://www.rigzone.com/insights/emerging-trends-and-technology-6/what-are-the-latest-trends-in-hse-technology-for-oil-rigs-840) diberi label estimasi tanpa sumber terlacak; jangan dikutip.
- Dropped objects (statistik DROPS), fatigue detection, behavior-based safety observation card dengan BERT: tidak ada temuan.
- Halaman JPT SPE 221066 kosong saat dibuka; metrik dan detail deployment tidak terkonfirmasi.

---

## 6. Dampak terkuantifikasi dengan sumber primer

### Takeaway
Angka yang cukup kokoh untuk abstrak: korosi global US$2.5 trillion (3.4% GDP) dengan potensi penghematan 15-35% (NACE IMPACT 2016); 52 fatality dan 85% terkait pelanggaran Life-Saving Rules (IOGP 2025); sekitar 800 unplanned shutdown hulu migas Indonesia pada 2023. Angka downtime offshore populer "$49 million" punya versi lain "$38 million" dari studi yang sama, jadi harus dikutip hati-hati.

### Cited Findings
- Unplanned downtime offshore: rata-rata US$38 million per tahun per operator, kasus terburuk di atas US$88 million (paper Oktober 2016 berbasis studi Kimberlite, 50 operator); versi dokumen GE menyebut US$49 million per tahun. Kedua angka merujuk studi Kimberlite 2016 yang sama; KONFLIK belum terselesaikan [S] — [paper 2016 (hosting Nisus)](https://nisusacorp.com/sites/default/files/2017-12/impact-of-digital-on-unplanned-downtime-study.pdf); bertentangan dengan [dokumen GE (SlideShare)](https://www.slideshare.net/slideshow/gea32876-offshorestudypaperr11/70030843)
- Pendekatan prediktif vs reaktif: 36% lebih sedikit unplanned downtime, setara rata-rata US$34 million per tahun menurut paper 2016; versi GE menyebut US$17 million [S] — [paper 2016](https://nisusacorp.com/sites/default/files/2017-12/impact-of-digital-on-unplanned-downtime-study.pdf)
- Siemens True Cost of Downtime 2024: unplanned downtime merugikan 500 perusahaan terbesar dunia sekitar US$1.4 trillion per tahun, 11% dari revenue (naik dari 8% pada 2019); biaya per jam sektor oil and gas turun tajam pada 2023 seiring harga minyak [S] — [Siemens TCOD 2024](https://assets.new.siemens.com/siemens/assets/api/uuid:1b43afb5-2d07-47f7-9eb7-893fe7d0bc59/TCOD-2024_original.pdf)
- Siemens edisi 2022: biaya per jam downtime oil and gas "more than doubled in just two years, to almost $500,000" [S] — [Siemens TCOD 2022](https://assets.new.siemens.com/siemens/assets/api/uuid:3d606495-dbe0-43e4-80b1-d04e27ada920/dics-b10153-00-7600truecostofdowntime2022-144.pdf)
- Angka sekunder US$220,000 per jam untuk oil and gas (2024) dan 32 jam unplanned downtime per bulan: BELUM dikonfirmasi ke PDF Siemens [S] — [ReliaMag summary](https://reliamag.com/topics/guides/industrial-downtime-cost-benchmarks)
- McKinsey: studi kasus offshore oil and gas dengan rata-rata pengurangan downtime 20% lintas fleet; predictive maintenance dapat mengurangi production losses lebih dari 20% dan maintenance cost lebih dari 10%; potensi digital reliability menaikkan asset availability 5-15% dan menurunkan maintenance cost 18-25% [S][?] — [McKinsey: Digitally enabled reliability](https://www.mckinsey.com/capabilities/operations/our-insights/digitally-enabled-reliability-beyond-predictive-maintenance); [McKinsey: The case for doubling down on refinery reliability now](https://www.mckinsey.com/industries/oil-and-gas/our-insights/the-case-for-doubling-down-on-refinery-reliability-now)
- NACE IMPACT (dirilis di CORROSION 2016): biaya korosi global US$2.5 trillion, sekitar 3.4% GDP global; penerapan best practice pencegahan korosi dapat menghemat 15-35% dari biaya kerusakan, yaitu US$375-875 billion; studi mencakup oil and gas dan pipeline [S] — [Inspectioneering](https://inspectioneering.com/news/2016-03-08/5202/nace-study-estimates-global-cost-of-corrosion-at-25-trillion-ann); [Hart Energy](https://www.hartenergy.com/exclusives/study-measures-corrosions-cost-28470)
- IOGP 2024 dan 2025: lihat bagian 5 (32 fatality / FAR 0.77 pada 2024; 52 fatality, FAR +75% pada 2025).
- IOGP 2025: jumlah Tier 1 Process Safety Events sama dengan 2024; process safety fatalities lebih rendah dari 2024 (angka absolut tidak diberikan) [T] — [IOGP, Juni 2026](https://www.iogp.org/blog/oil-and-gas-safety/safety-directorate-reflections/monthly-reflections-june-2026/)
- API RP 754 public reporting: Tier 1 PSE rate 2024 untuk U.S. refining 0.0654 (satuan belum dikonfirmasi) [S] — [API RP 754 PSE Public Reporting 2020-2024](https://www.api.org/-/media/Files/Oil-and-Natural-Gas/Refining/Process%20Safety/RP-754-PSE-Public-Reporting-2020-2024-Data.pdf)
- Contoh tingkat perusahaan: 27 PSE pada 2025 (5 tier 1, 22 tier 2) dibanding 38 pada 2024 (3 tier 1, 35 tier 2) [S] — [bp safety performance](https://www.bp.com/en-TT/about-us/sustainability/safety-performance)
- ESP: workover USD 2 million (North Sea), run life mean 27 bulan (rentang 10-66): lihat bagian 1.
- Estimasi industri: failure ESP di lapangan ultra-deepwater dapat berarti US$200 million revenue loss dan US$20 million biaya penggantian; studi GE: lost production hingga US$3 million dan intervensi hingga US$1 million per sumur per tahun [S][?] — [Hart Energy](https://www.hartenergy.com/exclusives/pump-volume-18311)
- Statistik pipa PHMSA, EGIG: lihat bagian 2 (hanya angka lama yang terambil).
- Biaya insiden besar Indonesia: lihat bagian 9 (YYA-1: kompensasi Rp18.54 billion; biaya total tidak diungkap).

### Inferences
- Untuk abstrak, urutan angka paling aman: NACE IMPACT (korosi), IOGP 2025 (keselamatan, sumber primer dibaca langsung), ~800 unplanned shutdown Indonesia 2023 (relevansi lokal), lalu rentang McKinsey untuk manfaat yang diharapkan. Hindari "$49 million" tanpa catatan.
- Angka manfaat predictive maintenance bervariasi lebar (downtime −20% sampai −45% tergantung sumber); menulis rentang konservatif (misalnya "20% downtime reduction reported in an offshore case") lebih kredibel di depan juri SLB.

### Gaps
- Klaim populer "predictive maintenance mengurangi downtime 30-50% dan menaikkan umur mesin 20-40%" yang diatribusikan ke McKinsey hanya ditemukan di sumber sekunder ([AT&T Business](https://www.business.att.com/learn/tech-advice/why-predictive-maintenance-is-key-in-manufacturing.html)); TIDAK terverifikasi di publikasi McKinsey. Klaim DOE (maintenance cost −30%, downtime −45%, breakdown −75%) juga hanya via sumber sekunder ([O'Reilly](https://oreilly.com/ideas/predictive-maintenance)).
- Tidak diperoleh: share downtime yang dapat dicegah, share maintenance terhadap opex, jumlah Tier 1/Tier 2 PSE IOGP 2024 (laporan 2024p di balik formulir unduh), statistik CONCAWE, angka EGIG terkini, biaya kasus insiden besar global (Macondo, Piper Alpha, Texas City).
- Pemetaan angka McKinsey ke URL spesifik belum pasti.

---

## 7. Isu lintas-bidang (imbalance, label, false alarm, explainability, hybrid, drift, human-in-the-loop)

### Takeaway
Bukti terkumpul menunjuk tiga kegagalan berulang: evaluasi yang bocor antar-kondisi (akurasi 93.3% menjadi 59.1%), kelas langka dengan recall rendah, dan false alarm sebagai biaya dominan. Mitigasi yang didukung literatur adalah evaluasi berbasis kelompok, augmentasi dengan data simulasi/hand-drawn seperti di 3W, hybrid physics + ML, dan review manusia atas alert.

### Cited Findings
- Kebocoran evaluasi: akurasi within-condition 93.3% turun ke 59.1% pada condition-blocked; penyebab utama adalah protokol data splitting, bukan arsitektur model; rekomendasi: evaluasi condition-blocked dan pelaporan eksplisit operational error rates (November 2026) [T] — [arXiv:2611.19965](https://arxiv.org/abs/2611.19965)
- Kelangkaan event: 3W menambahkan instance simulasi (1,089) dan hand-drawn (20) karena beberapa undesirable event jarang terjadi di operasi nyata; data simulasi tanpa noise dan "perfectly periodic" [T] — [arXiv:2507.01048](https://arxiv.org/html/2507.01048v1)
- Kualitas data nyata: 65.90% nilai variabel hilang dan 9.77% frozen di 3W; 5.26% observasi tanpa label [T] — [arXiv:2507.01048](https://arxiv.org/html/2507.01048v1)
- Kelas langka: plunger stuck 56 sampel dan pumping while flowing 81 sampel dari 19,510; recall terendah pada kondisi majemuk [T] — [Frontiers 2022](https://www.frontiersin.org/articles/10.3389/feart.2022.852633/full)
- Biaya false alarm: >1,000 alert per unit kompresor per bulan pada sistem rules-based [S][V] — [Baker Hughes / C3 AI](https://dam.bakerhughes.com/m/193a08720430d965/original/BHC3-Case-Study-AI-for-Reliability-033123.pdf); GBDT kick detection dengan 53% false alarm rata-rata [S] — [MDPI Processes 2025](https://www.mdpi.com/2227-9717/13/7/2162)
- Human-in-the-loop: alert predictive maintenance offshore memerlukan review untuk klasifikasi true/false positive [S] — [JPT](https://jpt.spe.org/framework-for-ai-and-ml-based-predictive-maintenance-for-offshore-rotating-equipment)
- Hybrid physics + ML: SPE 229219 menggabungkan physics-based expert rules dengan ML untuk ESP [S] — [JPT](https://jpt.spe.org/machine-learning-provides-reliable-esp-condition-monitoring-restricted); review kick detection menyebut "hybrid physics-informed methods" menurunkan false positive [S] — [MDPI Processes 2025](https://www.mdpi.com/2227-9717/13/7/2162)
- Explainability: paper ESP dengan explainable AI melaporkan deteksi kondisi failure "several days prior to shutdown events" [S] — [Journal (University of Tehran) article 107377](https://journal.ut.ac.ir/article_107377_e821cca7d43c9a68cf818f35e02797a3.pdf)
- Kebutuhan data: model ML burst pressure memerlukan training set besar yang sulit diperoleh [S] — [Springer 2025](https://link.springer.com/10.1007/s42452-025-07391-6)
- Integrasi regulasi: Permen ESDM 32/2021 memuat residual life assessment dan risk analysis sebagai penelaahan engineering, sehingga keluaran model perlu masuk ke alur tersebut [S] — [BPK: Permen ESDM 32/2021](https://peraturan.bpk.go.id/Details/215446/permen-esdm-no-32-tahun-2021)

### Inferences
- Rekomendasi desain untuk abstrak: nyatakan eksplisit (1) split per sumur / per aset, (2) metrik operasional (false alarm per hari, missed detection, lead time), (3) lapisan physics-based sebagai sanity check, (4) alur human-in-the-loop dengan feedback label. Ini langsung menjawab kelemahan yang terdokumentasi dan membedakan tim dari proposal "akurasi 99%".
- Data simulasi 3W yang "perfectly periodic" berisiko membuat model belajar artefak; laporkan performa pada real instances secara terpisah.

### Gaps
- Tidak ada sumber untuk: concept drift pada sensor migas, edge deployment (latensi, hardware di lokasi terpencil), integrasi CMMS (SAP PM, Maximo), cost-sensitive learning dengan matriks biaya nyata, conformal prediction / uncertainty untuk keputusan integrity.
- Explainability: hanya satu sumber, belum dibaca penuh.

---

## 8. Emerging 2024-2026 (time-series foundation model, VLM, LLM agent, digital twin, robotik)

### Takeaway
Time-series foundation model untuk anomaly detection menjanjikan tetapi belum konsisten mengungguli detektor khusus menurut beberapa benchmark 2024-2026; VLM inspeksi dan LLM agent untuk work order sudah muncul di paper dan produk, sebagian besar masih preprint atau dokumentasi vendor.

### Cited Findings
- Studi 2024: manfaat fine-tuning TSFM untuk anomaly detection dan prediction terbatas; hanya sebagian TSFM menunjukkan kapabilitas anomaly detection [S] — [arXiv:2412.19286](https://arxiv.org/abs/2412.19286)
- TimeSeriesBench (2024, benchmark industrial-grade): general time series models "struggle to outperform methods specifically designed for anomaly detection tasks" [S] — [arXiv:2402.10802](https://arxiv.org/abs/2402.10802)
- TimeRCD (2025): model khusus zero-shot TSAD, peringkat pertama pada 38 dan kedua pada 14 dari 64 kasus evaluasi zero-shot [S] — [arXiv:2509.21190](https://arxiv.org/abs/2509.21190)
- Perbandingan zero-shot vs full fine-tuning vs parameter-efficient fine-tuning TSFM untuk anomaly detection (Januari 2026) [S] — [arXiv:2601.00446](https://arxiv.org/abs/2601.00446)
- TAB (2025): benchmark terpadu 44 pendekatan anomaly detection; mencatat evaluasi sistematis foundation methods untuk TSAD masih jarang [S] — [arXiv:2506.18046](https://arxiv.org/html/2506.18046v2)
- TSB-AD univariate: 23 dataset, 870 time series, dibagi Eval dan Tuning set [S][?] — [arXiv:2509.18751](https://arxiv.org/abs/2509.18751)
- VLM inspeksi: lihat bagian 3 (TGAD, VMAD, GenAU, ZSG-IAD, InspectorGPT) dan bagian 5 (Clip2Safety).
- LLM agent maintenance: pipeline di mana work order dan failure knowledge distrukturkan menjadi evidence lalu LLM agent bernalar di atasnya sebagai "governed decision-support layer" (arXiv 2026) [S] — [arXiv:2603.08171](https://arxiv.org/abs/2603.08171)
- Agen ter-deploy untuk industrial asset management: event analysis + work order automation (CodeReAct, AAAI) [S] — [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/41453)
- LLM untuk asset integrity dan process safety management migas: bisa memahami terminologi setelah fine-tuning, tetapi predictive insight butuh tooling risk-assessment tambahan (preprint Maret 2025, belum peer-review) [S] — [Preprints.org 202503.1172](https://www.preprints.org/manuscript/202503.1172)
- Studi kasus AI untuk efisiensi maintenance aset energi (maintAI) [S] — [CSIRO Publishing, APPEA Journal EP23277](https://publish.csiro.au/ep/ep23277)
- Produk vendor: agen pembuat dan perekam work order di suite maintenance (rilis 25D, 2025) [S][V] — [Oracle docs](https://docs.oracle.com/en/cloud/saas/readiness/scm/25d/maint25d/25D-maintenance-wn-f40777.htm)

### Inferences
- Untuk tim: TSFM zero-shot layak dipakai sebagai baseline pembanding tambahan pada 3W (murah, tanpa training), bukan sebagai inti solusi; hasil negatif pun bernilai sebagai temuan.
- Kombinasi yang realistis untuk demo final: detektor khusus (keputusan) + LLM sebagai lapisan penjelasan dan draf work order dengan evidence terstruktur, sejalan dengan arah "governed" di arXiv 2603.08171.

### Gaps
- Digital twin untuk asset integrity dan robotik inspeksi (quadruped, crawler, drone otonom) 2024-2026: tidak ada temuan.
- Tidak ditemukan paper SPE 2025-2026 tentang LLM agent untuk maintenance planning migas.
- Tidak ada evaluasi TSFM pada data migas (misalnya pada 3W).

---

## 9. Relevansi Indonesia

### Takeaway
Fasilitas tua adalah masalah yang diakui regulator: lebih dari 60% fasilitas migas berusia di atas 20 tahun, pipa berumur 30-40 tahun di OSES dan ONWJ, dan sekitar 800 unplanned shutdown hulu pada 2023. Tiga insiden besar (Balikpapan 2018, YYA-1 2019, Balongan 2021) masing-masing memetakan ke sub-area chamber: third-party interference pada pipa, well kick, dan kebocoran tangki dengan peringatan dini yang terabaikan.

### Cited Findings

**Fasilitas menua dan gangguan operasi**
- Sekitar 800 kejadian unplanned shutdown hulu migas hingga 12 Desember 2023, turun dari sekitar 900 pada 2022; proyeksi sekitar 700 untuk tahun berikutnya (pernyataan pejabat SKK Migas). Pipa produksi berumur 30-40 tahun di wilayah PHE OSES dan PHE ONWJ dinyatakan harus diganti (pernyataan Dirjen Migas). Target lifting minyak 2023 sebesar 660 ribu barel per hari diperkirakan tidak tercapai, dengan gangguan operasional sebagai salah satu penyebab [T] — [CNBC Indonesia, 12 Desember 2023](https://www.cnbcindonesia.com/news/20231212175950-4-496584/waduh-ada-800x-gangguan-operasi-migas-di-2023)
- "lebih dari 60% fasilitas Indonesia berusia lebih dari 20 tahun" (Ditjen Migas) [S] — [Ditjen Migas](https://www.migas.esdm.go.id/post/pemerintah-dorong-kkks-investasi-fasilitas-migas)
- Data lama era BPMIGAS: sekitar 70% peralatan migas berusia 25-30 tahun [S] — [Ditjen Migas](https://migas.esdm.go.id/post/Ingin-Peroleh-Gambaran-Kondisi-Fasilitas-Produksi,-BPMIGAS-Asesmen-KKKS)
- SKK Migas: untuk lapangan dengan fasilitas tua, fokusnya menjaga agar tidak terjadi unplanned shutdown [S] — [Katadata](https://katadata.co.id/amp/berita/energi/6628cea75ec18/skk-migas-akui-kinerja-sektor-migas-belum-optimal-ini-penyebabnya)

**Insiden**
- Balikpapan, 2018: pipa bawah laut berumur 20 tahun dari Terminal Lawe-lawe ke kilang Balikpapan pecah; pipa bergeser sekitar 120 meter dari posisi awal; Pertamina menyatakan jangkar kapal menyeret dan memutus pipa; lima korban jiwa; volume tumpahan resmi tidak ditemukan [S] — [The Jakarta Post](https://www.thejakartapost.com/news/2018/04/04/burst-undersea-pipeline-caused-oil-spill-says-pertamina.html); [Mongabay](https://news.mongabay.com/2018/04/deadly-oil-spill-in-eastern-borneo-spreads-to-the-open-sea)
- YYA-1, ONWJ, 2019: well kick mulai 12 Juli 2019 dan memburuk dua hari kemudian; operator PHE; estimasi output sumur sekitar 3,000 barel minyak per hari; tim investigasi Kementerian ESDM mengaitkan kejadian dengan "misfired explosion" saat pengeboran, rig miring 13 derajat [S] — [The Jakarta Post, 14 Januari 2020](https://www.thejakartapost.com/news/2020/01/14/misfired-explosion-behind-pertamina-oil-spill-in-west-java-says-investigation-team); [The Jakarta Post, 18 Juli 2019](https://www.thejakartapost.com/news/2019/07/18/pertamina-evacuates-offshore-gas-platform-after-well-kick.html)
- YYA-1: biaya total penanganan tidak diungkap Pertamina; kompensasi yang tercatat Rp18.54 billion untuk 10,271 warga terverifikasi di 12 desa [S][?] — [The Jakarta Post, 27 Agustus 2019](https://www.thejakartapost.com/news/2019/08/27/phe-cites-technical-delays-in-sealing-well-disbursing-compensation)
- Kilang Balongan, 29 Maret 2021: Pertamina menyimpulkan dinding Tangki G bocor; investigasi berbeda memberi pemicu berbeda (sambaran petir/induksi menurut satu lembaga; segitiga api dengan sumber panas diduga dari trafo menurut Ditjen Migas) [S] — [CNBC Indonesia, 29 September 2021](https://www.cnbcindonesia.com/news/20210929111923-4-280024/pertamina-ungkap-hasil-investigasi-kebakaran-kilang-balongan); [Bisnis.com](https://ekonomi.bisnis.com/read/20210929/44/1448279/terungkap-kilang-balongan-pertamina-bocor-sebelum-terbakar)
- Balongan: Ombudsman mencatat warga sudah mengeluhkan bau menyengat sebelum ledakan dan keluhan itu tidak ditanggapi [S] — [Ombudsman RI](https://ombudsman.go.id/news/download/ada-dugaan-tindak-pidana-kasus-kebakaran-kilang-minyak-balongan-naik-ke-penyidikan-)

**Regulasi**
- Permen ESDM No. 32 Tahun 2021 tentang Inspeksi Teknis dan Pemeriksaan Keselamatan Instalasi dan Peralatan pada Kegiatan Usaha Minyak dan Gas Bumi (ditetapkan 12 November 2021); mencakup residual life assessment, design review, reverse engineering, dan risk analysis; RLA wajib untuk peralatan yang melewati umur layan dan minimal memuat review dokumen teknis serta penentuan damage mechanism [S] — [BPK](https://peraturan.bpk.go.id/Details/215446/permen-esdm-no-32-tahun-2021); [Ditjen Migas: sosialisasi](https://migas.esdm.go.id/post/sosialisasi-permen-esdm-32-tahun-2021-simplifikasi-regulasi-inspeksi-teknis-dan-pemeriksaan-keselamatan-instalasi-migas)
- Ditjen Migas menekankan kepatuhan Permen ESDM 32/2021 dalam monitoring program inspeksi dan pemeriksaan keselamatan 2026 [S] — [Ditjen Migas](https://migas.esdm.go.id/post/Monitor-Program-Inspeksi-dan-Pemeriksaan-Keselamatan-2026-Dirtekling-Migas-Tekankan-Kepatuhan-Permen-ESDM-32-2021)
- Ditjen Migas menerbitkan 9 Pedoman Keselamatan Migas [S] — [Ditjen Migas](https://migas.esdm.go.id/post/Upaya-Jamin-Keselamatan-Migas-Ditjen-Migas-Terbitkan-9-Pedoman-Keselamatan-Migas)

**Riset lokal**
- Paper 3W dari universitas Indonesia di jurnal LEMIGAS (November 2025): LSTM, F1 92% [T] — [SCOG 48(4)](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/view/1819)

### Inferences
- Narasi lokal yang kuat untuk bagian "problem": regulator sendiri mengaitkan fasilitas tua dengan unplanned shutdown dan lifting yang meleset; Permen ESDM 32/2021 mewajibkan RLA dan analisis risiko, sehingga alat ML yang memprioritaskan inspeksi punya "pintu masuk" regulasi yang jelas.
- Balongan relevan untuk argumen early warning: ada sinyal awal (bau, kebocoran dinding tangki) sebelum eskalasi. YYA-1 relevan untuk "well kicks". Balikpapan relevan untuk third-party interference. Gunakan sebagai motivasi, bukan klaim bahwa ML pasti mencegahnya.
- Keberadaan paper LEMIGAS 2025 berarti 3W bukan lagi ide baru di Indonesia; tim perlu diferensiasi (leave-one-well-out, early warning, penanganan missing data, explainability, produk end-to-end).

### Gaps
- Tidak ditemukan statistik resmi kecelakaan migas tahunan dari Ditjen Migas atau SKK Migas, maupun persentase nasional fasilitas berumur di atas 30 tahun.
- Program asset integrity Pertamina dan studi kasus IPA/IATMI tentang predictive maintenance atau ML integrity: pencarian tidak terlaksana (anggaran habis).
- Angka kehilangan produksi (boepd) akibat unplanned shutdown: tidak ada di sumber.
- Perkiraan biaya YYA-1 dari sumber anonim saling bertentangan (rupiah vs dolar); tidak dapat dipakai.
- Petunjuk yang belum ditindaklanjuti: [ITB digilib 73322](https://digilib.itb.ac.id/gdl/view/73322) (muncul pada pencarian prediksi korosi; isi belum dibaca) dan [S&P Global tentang target produksi 2026](https://www.spglobal.com/energy/en/news-research/latest-news/crude-oil/082726-indonesias-2026-oil-output-target-at-risk-as-key-fields-struggle) (hanya judul).
- Insiden Plumpang 2023, Cilacap, Dumai: tidak dicari.

---

## 10. Kandidat problem framing (12 kandidat, diurutkan dari paling layak untuk mahasiswa S1, sekitar enam minggu, data publik)

### Takeaway
Tiga kandidat teratas adalah early warning undesirable event sumur dengan 3W, deteksi pelanggaran PPE / red zone berbasis computer vision, dan deteksi serta severity grading korosi yang dipetakan ke prioritas inspeksi; ketiganya punya data publik, baseline konvensional yang jelas, dan angka dampak bersumber. Kandidat ESP, kick, dan leak detection menarik secara cerita tetapi berisiko tinggi karena data publik berlabel tidak teridentifikasi.

### Cited Findings

Urutan kelayakan adalah penilaian peneliti (lihat Inferences); fakta pendukung tiap kandidat diberi sumber. Ketersediaan dataset selain 3W harus dikonfirmasi oleh peneliti dataset.

**1. Early warning undesirable event di sumur produksi (3W)**
- Problem statement: mendeteksi dan mengklasifikasi kejadian seperti hydrate, spurious closure of DHSV, flow instability, dan scaling beberapa menit sampai jam sebelum fase fault mapan, dengan false alarm rendah pada sumur yang belum pernah dilihat.
- Conventional baseline: batas alarm tetap per tag dan pengamatan operator; alarm flood didefinisikan ISA-18.2 sebagai 10 atau lebih alarm per 10 menit per operator — [Emerson](https://d1-live.emerson.com/documents/automation/article-alarm-management-by-numbers-deltav-en-38292.pdf)
- ML approach: fitur jendela geser + gradient boosting / random forest sebagai baseline kuat; LSTM atau TCN sebagai pembanding; fitur physics-informed (delta tekanan choke, tren temperatur); TSFM zero-shot sebagai baseline tambahan; evaluasi leave-one-well-out.
- Data: 3W Dataset 2.0.0, 2,228 instance, 42 sumur nyata, CC BY 4.0 — [arXiv:2507.01048](https://arxiv.org/html/2507.01048v1); [GitHub](https://www.github.com/petrobras/3W)
- Evaluation metric: F1 per kelas pada real instances, false alarm per sumur per hari, detection lead time. Pembanding terpublikasi: F1 92% (LSTM, 2025) — [SCOG](https://journal.lemigas.esdm.go.id/index.php/SCOG/article/view/1819); akurasi 94% (random forest, 2021) [S] — [UFRJ](https://www.smt.ufrj.br/~sergioln/papers/IJ36.pdf)
- Expected impact number: sekitar 800 unplanned shutdown hulu migas Indonesia pada 2023 — [CNBC Indonesia](https://www.cnbcindonesia.com/news/20231212175950-4-496584/waduh-ada-800x-gangguan-operasi-migas-di-2023); offshore case McKinsey: downtime rata-rata turun 20% [S] — [McKinsey](https://www.mckinsey.com/capabilities/operations/our-insights/digitally-enabled-reliability-beyond-predictive-maintenance)
- Main risk: 65.90% nilai variabel hilang dan data simulasi tanpa noise; topik sudah dikerjakan (termasuk di Indonesia) sehingga novelty harus datang dari protokol evaluasi dan produk.

**2. Deteksi pelanggaran PPE dan red-zone / line-of-fire dengan computer vision**
- Problem statement: mendeteksi pekerja tanpa PPE dan pekerja yang memasuki zona bahaya dinamis dari CCTV secara real-time sebagai leading indicator.
- Conventional baseline: pengawasan manual, kartu observasi, dan indikator lagging (FAR, TRIR) — [IOGP](https://www.iogp.org/bookstore/product/iogp-safety-performance-indicators-process-safety-events-2024-data/)
- ML approach: YOLO untuk orang + PPE, tracking, logika poligon zona yang aktif saat peralatan bergerak; opsional VLM untuk verifikasi atribut halus seperti Clip2Safety — [arXiv:2408.07146](https://arxiv.org/abs/2408.07146)
- Data: dataset PPE publik (dikonfirmasi peneliti dataset); rekaman rig floor publik terbatas.
- Evaluation metric: mAP@50 per kelas, recall pelanggaran, false alert per jam, FPS di perangkat edge.
- Expected impact number: 85% insiden fatal 2025 melibatkan pelanggaran Life-Saving Rules; line of fire penyebab utama; 52 fatality pada 2025 [T] — [IOGP](https://www.iogp.org/blog/oil-and-gas-safety/safety-directorate-reflections/monthly-reflections-june-2026/)
- Main risk: domain gap antara dataset konstruksi dan lingkungan migas — [RFA-YOLO](https://doaj.org/article/7cf1f91c287248f58e8d2d6c4e888b7d); isu privasi; diferensiasi rendah jika hanya PPE.

**3. Deteksi korosi dan severity grading dari citra, dipetakan ke prioritas inspeksi**
- Problem statement: mengotomasi temuan korosi dari foto drone/handheld dan memberi grade severity yang mengarahkan urutan inspeksi dan perbaikan.
- Conventional baseline: inspeksi visual manual dan RLA / analisis risiko sesuai Permen ESDM 32/2021 — [BPK](https://peraturan.bpk.go.id/Details/215446/permen-esdm-no-32-tahun-2021)
- ML approach: YOLOv8-seg untuk segmentasi + classifier severity; luas area terkorosi sebagai fitur risk ranking; opsional VLM untuk draf laporan.
- Data: dataset korosi publik (dikonfirmasi peneliti dataset).
- Evaluation metric: mask mAP@50, mIoU, F1 severity per grade, uji lintas-dataset. Pembanding: mAP 96.3% / F1 93.6% (2025) [S] — [PMC12030924](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12030924/)
- Expected impact number: biaya korosi global US$2.5 trillion; best practice menghemat 15-35% [S] — [Inspectioneering / NACE IMPACT](https://inspectioneering.com/news/2016-03-08/5202/nace-study-estimates-global-cost-of-corrosion-at-25-trillion-ann)
- Main risk: label severity subjektif dan tidak setara antar-dataset; angka paper tidak dapat dibandingkan.

**4. Model risiko insiden pipa dari data tabular regulator (penyebab dan konsekuensi)**
- Problem statement: memprediksi penyebab dominan dan tingkat konsekuensi insiden pipa dari atribut pipa (umur, material, diameter, lokasi) untuk memprioritaskan segmen.
- Conventional baseline: skor risiko berbasis aturan / indeks dan statistik frekuensi historis per penyebab — [PHMSA 20 Year Trends](https://www.phmsa.dot.gov/data-and-statistics/pipeline/pipeline-incident-20-year-trends)
- ML approach: gradient boosting + SHAP; survival analysis terhadap umur pipa; kalibrasi probabilitas.
- Data: PHMSA flagged incident files (publik) — [PHMSA](https://www.phmsa.dot.gov/data-and-statistics/pipeline/pipeline-incident-20-year-trends)
- Evaluation metric: macro-F1 penyebab, AUROC konsekuensi tinggi, Brier score.
- Expected impact number: korosi 24% dari significant onshore hazardous liquid incidents (data 2011, lama) [S] — [PHMSA](https://www.phmsa.dot.gov/sites/phmsa.dot.gov/files/docs/Secretarys%20Infrastructure%20Report_Revised%20per%20PHC_103111.pdf); pipa Indonesia berumur 30-40 tahun [T] — [CNBC Indonesia](https://www.cnbcindonesia.com/news/20231212175950-4-496584/waduh-ada-800x-gangguan-operasi-migas-di-2023)
- Main risk: data hanya berisi pipa yang gagal (tanpa populasi pembanding), perubahan kriteria pelaporan (50 barrels ke 5 gallons), dan data AS belum tentu mewakili Indonesia.

**5. Prediksi burst pressure pipa terkorosi: hybrid physics + ML dengan ketidakpastian**
- Problem statement: memperkirakan failure pressure pipa terkorosi lebih akurat dari kode konservatif, dengan interval ketidakpastian untuk keputusan repair.
- Conventional baseline: ASME B31G dan DNV-RP-F101, terdokumentasi konservatif [S] — [Springer 2025](https://link.springer.com/10.1007/s42452-025-07391-6)
- ML approach: model residual (ML memprediksi koreksi atas hasil B31G/DNV) + conformal prediction.
- Data: tabel burst test dari literatur — [TU Delft, Cai et al. 2022](https://repository.tudelft.nl/record/uuid:f20e0931-1a72-4ead-8f19-298ef157822f)
- Evaluation metric: MAPE, R2, cakupan interval, proporsi prediksi non-konservatif. Pembanding: R2 0.9921 dengan error −9.39% sampai 4.63% (2021) [S] — [JMSE](https://mdpi.com/2077-1312/9/3/281)
- Expected impact number: penghematan 15-35% biaya korosi dengan best practice [S] — [NACE IMPACT via Inspectioneering](https://inspectioneering.com/news/2016-03-08/5202/nace-study-estimates-global-cost-of-corrosion-at-25-trillion-ann)
- Main risk: data kecil dan heterogen; prediksi non-konservatif adalah risiko keselamatan; demo kurang visual.

**6. NLP laporan insiden: klasifikasi pelanggaran Life-Saving Rules dan potensi SIF**
- Problem statement: mengklasifikasi narasi insiden / near-miss ke kategori penyebab dan menandai potensi serious injury and fatality agar tindak lanjut diprioritaskan.
- Conventional baseline: pengodean manual oleh staf HSE dan statistik lagging tahunan.
- ML approach: embedding + XGBoost seperti Scientific Reports 2024 [S] — [Springer](https://link.springer.com/10.1038/s41598-024-58824-y); fine-tuning model BERT-class; LLM untuk ekstraksi terstruktur.
- Data: laporan fatal incident IOGP — [IOGP bookstore](https://www.iogp.org/bookstore/product/safety-performance-indicators-2024-data-fatal-incident-reports/); dataset insiden high-pressure gas — [arXiv:2310.12074](https://arxiv.org/abs/2310.12074)
- Evaluation metric: macro-F1, recall kelas SIF.
- Expected impact number: pelanggaran LSR hadir di 75-93% insiden fatal sejak 2018 [T] — [IOGP](https://www.iogp.org/blog/oil-and-gas-safety/safety-directorate-reflections/monthly-reflections-june-2026/)
- Main risk: jumlah dan format teks publik belum dikonfirmasi; data berbahasa Inggris, bukan laporan lapangan Indonesia.

**7. Klasifikasi dynamometer card rod pump**
- Problem statement: diagnosis otomatis kondisi kerja sucker-rod pump dari dynamometer card untuk mengurangi beban analisis manual.
- Conventional baseline: interpretasi visual oleh engineer; fitur manual + SVM dengan akurasi 75.4-78.3% [T] — [Frontiers 2022](https://www.frontiersin.org/articles/10.3389/feart.2022.852633/full)
- ML approach: CNN / ResNet pada citra kartu, penanganan long-tail, augmentasi sintetis dari model fisika pompa.
- Data: ketersediaan publik belum terkonfirmasi (paper acuan memakai data lapangan privat).
- Evaluation metric: macro-F1 dan recall kelas langka. Pembanding: 95.8% akurasi (24 kelas) [T] — [Frontiers 2022](https://www.frontiersin.org/articles/10.3389/feart.2022.852633/full)
- Expected impact number: tidak ditemukan angka biaya bersumber khusus rod pump (gap).
- Main risk: tidak ada dataset publik besar; kondisi majemuk sulit — [MDPI Mathematics 2023](https://www.mdpi.com/2227-7390/11/23/4782)

**8. Leak detection pipa dengan evaluasi condition-blocked**
- Problem statement: mendeteksi kebocoran dari sinyal tekanan / akustik yang tetap andal pada kondisi aliran yang belum pernah dilihat.
- Conventional baseline: negative pressure wave, yang punya response time panjang dan false alarm tinggi [S] — [PMC12030892](https://pmc.ncbi.nlm.nih.gov/articles/PMC12030892/)
- ML approach: fitur invarian terhadap kondisi operasi, domain generalization, pelaporan false-alarm dan missed-detection rate.
- Data: dataset leak akustik / tekanan publik (dikonfirmasi peneliti dataset).
- Evaluation metric: akurasi leave-one-condition-out, false-alarm rate, missed-detection rate. Pembanding: 59.1% akurasi, 34.1% false alarm, 10.2% missed pada condition-blocked [T] — [arXiv:2611.19965](https://arxiv.org/abs/2611.19965)
- Expected impact number: Balikpapan 2018, lima korban jiwa dari pipa pecah [S] — [The Jakarta Post](https://www.thejakartapost.com/news/2018/04/04/burst-undersea-pipeline-caused-oil-spill-says-pertamina.html)
- Main risk: data lab tidak mewakili pipa lapangan; hasil jujur bisa terlihat "buruk" dibanding klaim 98-99%.

**9. Anomaly detection rotating equipment (kompresor / pompa) dengan pengurangan false alarm**
- Problem statement: menggantikan alarm ambang tetap dengan anomaly detection multivariat yang memangkas nuisance alert.
- Conventional baseline: rules-based alert, lebih dari 1,000 alert per unit per bulan [S][V] — [Baker Hughes / C3 AI](https://dam.bakerhughes.com/m/193a08720430d965/original/BHC3-Case-Study-AI-for-Reliability-033123.pdf)
- ML approach: autoencoder / isolation forest, residual terhadap model performa (compressor map) sebagai fitur fisika.
- Data: dataset proxy publik non-migas (dikonfirmasi peneliti dataset).
- Evaluation metric: precision/recall event, alert per unit per bulan, lead time.
- Expected impact number: 36% lebih sedikit unplanned downtime dengan pendekatan prediktif (2016) [S] — [paper Kimberlite](https://nisusacorp.com/sites/default/files/2017-12/impact-of-digital-on-unplanned-downtime-study.pdf)
- Main risk: domain gap data proxy; tidak ada label failure aset migas.

**10. Prediksi failure ESP**
- Problem statement: memprediksi failure ESP beberapa hari sebelumnya untuk menjadwalkan workover dan mengurangi deferred production.
- Conventional baseline: trip / alarm ambang arus dan tekanan, analisis ammeter chart, DIFA pasca-failure [S][?] — [dokumen Al-Sadah 2014](https://www.scribd.com/document/366511557/alsadah2014)
- ML approach: fitur tren sensor downhole + gradient boosting; survival analysis run life; aturan fisika + ML seperti SPE 229219.
- Data: tidak teridentifikasi dataset publik.
- Evaluation metric: precision/recall pada horizon 3 dan 7 hari. Pembanding: precision 90% / accuracy 76% tingkat sumur (2019) [S] — [Weatherford](https://www.weatherford.com/documents/papers/2019/esp-well-and-component-failure-prediction-in-advance-using-engineered-analytics-a-breakthrough-in/)
- Expected impact number: USD 2 million per workover North Sea [S][V] — [SLB](https://www.slb.com/resource-library/case-study-with-navigation/al/lift-iq-north-sea-scale-squeeze-cs)
- Main risk: tanpa data publik, tim hanya bisa memakai data sintetis; prediksi di atas 3 hari sulit — [ShareOK thesis](https://shareok.org/handle/11244/336890)

**11. Early kick detection**
- Problem statement: mendeteksi kick lebih awal dari indikator permukaan dengan false alarm lebih rendah.
- Conventional baseline: pit gain dan delta flow, yang terbatas oleh delay transmisi dan false alarm [S] — [MDPI Processes 2025](https://www.mdpi.com/2227-9717/13/7/2162)
- ML approach: autoencoder 1D CNN pada data drilling real-time; fitur d-exponent.
- Data: tidak teridentifikasi dataset publik berlabel kick.
- Evaluation metric: recall, false kick rate, lead time. Pembanding: recall 100% dan FKR turun 31% [S] — [JPT](https://jpt.spe.org/autoencoders-for-early-kick-detection-improving-safety-in-offshore-oilwell-drilling)
- Expected impact number: YYA-1 2019, well kick berujung tumpahan minyak dan kompensasi Rp18.54 billion [S] — [The Jakarta Post](https://www.thejakartapost.com/news/2019/08/27/phe-cites-technical-delays-in-sealing-well-disbursing-compensation)
- Main risk: kick sangat langka; data publik tidak ada; bukti lapangan literatur tipis.

**12. Deteksi gas release dari video optical gas imaging**
- Problem statement: mendeteksi plume gas otomatis dari video infrared untuk peringatan dini gas release.
- Conventional baseline: survei OGI manual oleh operator kamera.
- ML approach: CNN / video model; deteksi biner lalu estimasi kelas ukuran.
- Data: dataset video OGI publik (dikonfirmasi peneliti dataset) — [arXiv:1904.08500](https://arxiv.org/abs/1904.08500)
- Evaluation metric: akurasi biner per jarak dan leak rate; akurasi kelas ukuran. Pembanding: >95% biner; 39.1% untuk delapan kelas [S] — [Stanford EAO](https://eao.stanford.edu/publications/journal-articles/videogasnet-deep-learning-natural-gas-methane-leak-classification)
- Expected impact number: "Explosion, fire or burns" penyebab utama fatality 2024 [S] — [JPT / IOGP](https://jpt.spe.org/report-presents-complex-safety-picture-as-fatalities-rise-but-fatality-rate-dips)
- Main risk: tumpang-tindih dengan Chamber 3 (methane emissions); background sederhana di dataset — [Frontiers in Physics 2025](https://www.frontiersin.org/journals/physics/articles/10.3389/fphy.2025.1603047/epub)

### Inferences
- Dasar peringkat: (a) data publik terkonfirmasi dan berlisensi jelas, (b) baseline konvensional eksplisit, (c) angka dampak bersumber, (d) dapat didemokan secara live, (e) kesesuaian dengan frasa booklet. Kandidat 1 unggul di kelima kriteria; kandidat 10-11 gagal di (a).
- Kandidat 1 dan 2 dapat digabung menjadi satu produk "early warning" (abnormal conditions + unsafe acts), yang persis mengikuti kalimat booklet; tetapi untuk abstrak, satu masalah yang tajam lebih aman daripada platform luas.
- Kandidat 3 + lapisan pelaporan VLM/LLM adalah opsi paling "terlihat" untuk demo final, dan selaras dengan Permen ESDM 32/2021 (RLA, analisis risiko).
- Kandidat 4 dan 5 membutuhkan komputasi paling ringan dan cocok bila tim kuat di statistik / mekanika, tetapi kurang menonjol secara visual.
- Diferensiasi lintas-kandidat yang didukung bukti: evaluasi berbasis kelompok (leave-one-well-out / condition-blocked) dan pelaporan false alarm, karena audit November 2026 menunjukkan klaim akurasi tinggi runtuh tanpa itu.

### Gaps
- Ketersediaan, ukuran, dan lisensi dataset untuk kandidat 2, 3, 6, 7, 8, 9, 12 belum diverifikasi di sini (tugas peneliti dataset).
- Tidak ada angka dampak bersumber khusus untuk rod pump (kandidat 7) dan untuk biaya inspeksi manual (kandidat 3).
- Kesesuaian tiap kandidat dengan portofolio produk SLB tidak dinilai (tugas peneliti produk SLB).
- Estimasi beban kerja enam minggu adalah penilaian kualitatif peneliti, tidak didukung sumber.
