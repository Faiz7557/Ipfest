# Riwayat IPFEST Hackathon dan Benchmark Kompetisi Data-Science Migas

Catatan riset, disusun 2026-12-06. Bahasa: Indonesia; judul, istilah teknis, dan kutipan langsung dibiarkan dalam bahasa aslinya.

Konvensi tingkat verifikasi yang dipakai di seluruh catatan:

- **[V]** = halaman sumber berhasil dibuka dan isinya dibaca langsung.
- **[S]** = hanya dari cuplikan/ringkasan hasil mesin pencari; halaman aslinya gagal dibuka (403/404/999/kosong) atau berupa PDF yang sengaja tidak diunduh. Perlakukan sebagai petunjuk, bukan fakta final.
- **[L]** = dari berkas lokal panitia (booklet / invitation letter IPFEST 2027) yang ada di folder `sumber_asli`.

Keterbatasan penting: kuota pencarian web sesi ini habis di tengah riset (batas bersama antar-agen). Akibatnya beberapa kompetisi pembanding (SPE GCS ML Challenge, Xeek/ThinkOnward, EAGE, Aramco, PETRONAS, Petrobras) dan pencarian Instagram/LinkedIn/GitHub/YouTube untuk finalis IPFEST 2026 **belum sempat ditelusuri**. Semua itu dicatat di bagian Gaps, tidak ditebak.

---

## 1. Riwayat IPFEST Hackathon (2021–2026): tema, partner, case, dataset, format, finalis, pemenang, juri

### Takeaway
Asumsi "riwayat 2021–2026" ternyata keliru: sumber SPE menyatakan Hackathon baru diperkenalkan **pertama kali di IPFEST 2026**, berkolaborasi dengan **SLB, SKK Migas, dan PHE OSES**; jadi IPFEST 2027 adalah edisi kedua dan hanya ada satu tahun preseden. Juara 2026 adalah tim ITB "Hengker Berkelas" (2 Teknik Perminyakan + 1 Sistem dan Teknologi Informasi) dengan sistem screening berbasis machine learning untuk pemilihan kandidat well intervention, dilengkapi evaluasi ekonomi stokastik.

### Cited Findings

**Tahun 2021–2025**
- [V] Artikel SPE *The Way Ahead* (terbit 24 April 2026) menyebut IPFEST 2026 "introduced the Hackathon Competition for the first time", "in collaboration with SLB, SKK Migas, and PHE OSES". Artinya tidak ada Hackathon IPFEST pada 2021–2025. — [JPT/TWA: SPE Bandung Institute of Technology Student Chapter's Year of Milestones](https://jpt.spe.org/twa/spe-bandung-institute-of-technology-student-chapters-year-of-milestones)
- [S] Berita ITB tentang IPFEST 2025 hanya memuat cabang lain (Well Design, Business Case, Geothermal Development Plan); tidak ada berita Hackathon IPFEST 2025. Final IPFEST 2025 berlangsung sekitar 22 Februari 2025 dan Business Case 2025 memiliki sepuluh finalis. — [ITB: Kings of PATRA, Well Design IPFEST 2025](https://itb.ac.id/news/from-inexperience-to-victory-the-story-of-the-kings-of-patra-team-in-the-well-design-competition-at-ipfest-2025/62241); [ITB: Si Bolang, Business Case IPFEST 2025](https://itb.ac.id/news/si-bolang-team-wins-2nd-runner-up-at-ipfest-2025-business-case-competition/62422)

**Tahun 2026 (edisi pertama Hackathon)**
- [V] Grand theme IPFEST 2026: "Embracing Growth in Sustainability to Address Energy Security", tagar #TransformtoTranscend; sembilan kompetisi termasuk Hackathon, yang dideskripsikan sebagai "wadah penciptaan solusi digital inovatif untuk efisiensi dan keberlanjutan sektor energi". Pendaftaran dibuka sampai 12 Desember 2025. — [Dunia Energi, 9 Desember 2025](https://www.dunia-energi.com/?p=78034)
- [V] Tema Hackathon 2026: "Optimizing the Full Potential of the Oil and Gas Industry: Integrating Digital Transformation to Enhance Sustainable Energy". Domain yang disebut: Reservoir & Production Optimization, Subsurface Resource Exploration, Asset Performance Analytics, Drilling & Geomechanics; menekankan "practical and scalable digitalized analytical solutions". — [Situs IPFEST 2026, halaman Hackathon](https://ipfest-2026.web.app/competitions/hackathon-competition.html)
- [V] Tanggal kunci 2026: case penyisihan rilis 30 November 2025; batas submission penyisihan 21 Desember 2025; pengumuman finalis 3 Januari 2026; rilis case final sekitar 4 Januari 2026; technical meeting 13 Februari 2026; final 14 Februari 2026. Halaman itu tidak konsisten soal batas submission final (terbaca 5 Februari atau 12 Februari 2026). — [Situs IPFEST 2026, halaman Hackathon](https://ipfest-2026.web.app/competitions/hackathon-competition.html)
- [V] Manager Hackathon 2026 yang tercantum di situs publik: Audrey Hillary Tamba. Guidebook 2026 ada di folder Google Drive yang ditautkan dari halaman itu (tidak dibuka; lihat Gaps). — [Situs IPFEST 2026, halaman Hackathon](https://ipfest-2026.web.app/competitions/hackathon-competition.html)
- [V] Situs IPFEST 2026 mencantumkan penyelenggara SPE ITB, PATRA ITB, IATMI ITB; pendukung SKK Migas, KESDM, IPA, SPE Java, IATMI. Nama SLB dan PHE OSES tidak muncul sebagai teks di beranda (logo sponsor hanya berupa gambar). — [Situs IPFEST 2026, beranda](https://ipfest-2026.web.app/)
- [V] Skala IPFEST 2026: "more than 1,200 registered participants", dengan tim dari Malaysia, Aljazair, dan Filipina. — [JPT/TWA](https://jpt.spe.org/twa/spe-bandung-institute-of-technology-student-chapters-year-of-milestones); invitation letter 2027 menulis lebih konservatif: "1000+ Participants ... From 20+ Universities" [L] (`sumber_asli/invitation_letter_umum_dan_hackathon.txt`, hlm. 12)
- [V] **Juara 2026**: tim "Hengker Berkelas" dari ITB meraih gelar Champion. Anggota: Afdinal Ghibran Batubara dan Rivo Parhorasan Manalu (Teknik Perminyakan, angkatan 2022), Ghazy Achmed Movlech Urbayani (Sistem dan Teknologi Informasi, angkatan 2023). Artikel terbit 17 Maret 2026. — [ITB News](https://itb.ac.id/news/itb-students-develop-ai-to-help-the-oil-and-gas-industry-save-millions-of-dollars-and-make-faster-decisions/63353)
- [V] Solusi juara 2026: "machine learning-based screening system for well intervention candidate selection"; dampak ekonominya dinilai dengan "stochastic approach to assess the system's impact on project economic value"; diproyeksikan menghemat "millions of dollars" (tanpa angka spesifik); statusnya "still at the simulation stage". — [ITB News](https://itb.ac.id/news/itb-students-develop-ai-to-help-the-oil-and-gas-industry-save-millions-of-dollars-and-make-faster-decisions/63353)
- [V] Cara kerja tim juara 2026: mengkaji jurnal dan referensi industri lebih dulu lalu memetakan faktor penyebab; kolaborasi lintas disiplin (perminyakan untuk isu sumur/produksi, TI untuk algoritma/otomasi); "adopted a modular workflow" dengan tugas paralel; pelajaran utama adalah pentingnya komunikasi. Rencana lanjut: menambah ragam data, integrasi data lapangan aktual, kalibrasi per lapangan. — [ITB News](https://itb.ac.id/news/itb-students-develop-ai-to-help-the-oil-and-gas-industry-save-millions-of-dollars-and-make-faster-decisions/63353)
- [V] Petunjuk terkait (hubungannya dengan case IPFEST **tidak terverifikasi**): tugas akhir Teknik Perminyakan ITB tahun 2026 oleh Arief Ramadhan berjudul "Screening Sumur Mati Lepas Pantai untuk Menentukan Kelayakan Intervensi Menggunakan Pendekatan Pembelajaran Mesin dan Rekayasa Teknik di Lapangan-X". Isinya: sekitar 300 kasus intervensi tervalidasi (2019–2025); definisi sukses = kenaikan produksi minyak minimal 5%; tujuh classifier (Random Forest, XGBoost, Gradient Boosting, Extra Trees, Logistic Regression, LightGBM, CatBoost) dengan K-Fold CV, tuning, optimasi threshold, dan majority-voting GO/NO-GO; F1 dan ROC AUC di atas 0,85; blind test pada sepuluh sumur yang belum pernah dilihat; SHAP menunjukkan Oil rate, Pump Efficiency, Pump Intake Pressure, ESP Current, GOR sebagai parameter dominan; dilengkapi GUI. Tidak menyebut IPFEST, SLB, atau PHE OSES. — [Digilib ITB](https://digilib.itb.ac.id/gdl/view_data/screening-sumur-mati-lepas-pantai-untuk-menentukan-kelayakan-intervensi-menggunakan-pendekatan-pembelajaran-mesin-dan-rekayasa-teknik-di-lapangan-x-12222122)

### Inferences
- Karena aturan final mewajibkan solusi "address the given case" memakai "provided dataset", topik juara 2026 (screening kandidat well intervention) kemungkinan besar adalah case final 2026 itu sendiri, bukan topik pilihan bebas. Ini inferensi; artikel ITB tidak menyatakannya eksplisit.
- PHE OSES adalah operator lapangan lepas pantai mature; kemunculan tugas akhir ITB 2026 dengan topik persis sama (sumur mati lepas pantai, ESP, "Lapangan-X") memberi dugaan lemah bahwa dataset final 2026 berasal dari atau terinspirasi data operator semacam itu. Belum terverifikasi.
- Pola 2026: jeda rilis case final ke submission sekitar 4–5 minggu. Pola 2027 mirip (lihat bagian 2), jadi final adalah proyek sebulan, bukan hackathon 24 jam.
- Dengan hanya satu edisi sebelumnya, "selera juri" IPFEST Hackathon belum mapan; bukti terbaik adalah ciri juara 2026: masalah keputusan operasional nyata, tim lintas disiplin, dan penerjemahan hasil model ke nilai ekonomi dengan ketidakpastian.

### Gaps
- Format penyisihan 2026 (abstrak atau proposal), isi case penyisihan dan case final 2026, dataset final 2026, jumlah finalis 2026, juara 2 dan 3 beserta universitasnya, serta nama dan afiliasi juri 2026: **tidak ditemukan**. Guidebook 2026 ada di Google Drive (tertaut dari situs 2026) tetapi tidak dibuka.
- Instagram (@ipfest2026, @ipfest27), TikTok, LinkedIn "Integrated Petroleum Festival", unggahan LinkedIn finalis, repositori GitHub, tulisan Medium, dan rekaman YouTube: belum ditelusuri karena kuota pencarian habis dan LinkedIn menolak akses otomatis (HTTP 999).
- Peran persis SLB, SKK Migas, dan PHE OSES pada 2026 (siapa penyedia case, siapa penyedia data, siapa juri) tidak dirinci di sumber mana pun yang terbaca.

---

## 2. IPFEST 2027: informasi publik tentang Hackathon, SLB, pre-event, FAQ, juri

### Takeaway
Informasi publik IPFEST 2027 konsisten dengan booklet, tetapi situs resmi belum menyebut SLB, juri, atau FAQ; SLB sebagai case partner hanya dinyatakan di booklet. Ada dua hal yang perlu dicek ke panitia: **Online Preliminary Technical Meeting 11 Desember 2026**, dan ketidakcocokan tanggal rilis case final antar-halaman.

### Cited Findings
- [V] Halaman Hackathon IPFEST 2027: early bird 5–11 November 2026; regular 12 November–4 Desember 2026; late bird 5–11 Desember 2026; rilis case penyisihan 5 Desember 2026; batas submission 5 Januari 2027; pengumuman finalis 20 Januari 2027; rilis case final 20–27 Januari 2027; batas submission final 27 Februari 2027; technical meeting 18 Maret 2027; final 19 Maret 2027; gala dinner dan awarding 20 Maret 2027. — [ipfest2027.com, halaman Hackathon](https://ipfest2027.com/competitions/hackathon-competition.html)
- [V] Beranda ipfest2027.com memuat linimasa umum yang menambah satu agenda: "December 11, 2026: Online Preliminary Technical Meeting". Linimasa umum yang sama menulis rilis case final "February 20–26, 2027", bertentangan dengan halaman Hackathon (20–27 Januari 2027) dan invitation letter (20–26 Januari 2027). — [ipfest2027.com](https://ipfest2027.com); [L] `sumber_asli/invitation_letter_umum_dan_hackathon.txt`, hlm. 117
- [V] Sponsor yang tertulis di situs 2027: PHR, wondr by BNI, BNI; pendukung: KESDM, SPE Java, IATMI, IPA. SLB, juri, dan FAQ tidak ada di situs. Akun resmi: Instagram dan TikTok @ipfest27, LinkedIn "Integrated Petroleum Festival". — [ipfest2027.com](https://ipfest2027.com)
- [L] SLB dinyatakan sebagai "official case collaboration partner"; peserta akan mengerjakan "real-world problem statements inspired by SLB's digital solutions, operational challenges, and technological innovations". — `sumber_asli/booklet_preliminary_case.txt`, hlm. 5
- [L] Booklet menekankan: "Rather than pursuing model complexity for its own sake, participants are expected to integrate engineering understanding with AI-powered approaches to develop solutions that are problem-oriented, technically sound, and applicable to real-world operations". — `sumber_asli/booklet_preliminary_case.txt`, hlm. 6
- [L] Penilaian penyisihan: Delivery 20%, Content 80% ("conciseness, relevance, comprehensiveness, and innovation"). Penilaian final: Content 40%, Presentation & Live Demonstration 25%, Q&A 35%. Tiga juri. Maksimal dua tim per universitas di final; tujuh finalis. — `sumber_asli/invitation_letter_umum_dan_hackathon.txt`, hlm. 111–115
- [L] Pre-event relevan: PetroInsight adalah "sharing sessions and mentoring activities led by previous IPFEST champions and experienced competitors"; PetroTech adalah software training; IPGL adalah kuliah tamu. Urutan tanggal di linimasa (pemasangan berdasarkan urutan teks, jadi perlu dicek): IPGL 2 dan 24 Oktober 2026; PetroTech 9–10 Oktober 2026; PetroInsight November–Desember 2026. — `sumber_asli/invitation_letter_umum_dan_hackathon.txt`, hlm. 16–17, 28
- [V] Domain Hackathon 2027 di invitation letter (Reservoir & Production Optimization, Subsurface Resource Exploration, Asset Performance Analytics, Drilling & Geomechanics) identik dengan daftar domain 2026. — [Situs IPFEST 2026](https://ipfest-2026.web.app/competitions/hackathon-competition.html); [L] invitation letter hlm. 110

### Inferences
- PetroInsight (November–Desember 2026) dipandu juara IPFEST sebelumnya; sangat mungkin ada sesi khusus Hackathon dengan tim juara 2026. Ini sumber paling langsung tentang ekspektasi juri, layak dikejar lewat @ipfest27.
- Technical meeting daring 11 Desember 2026 adalah kesempatan resmi untuk menanyakan template abstrak, batas kata, boleh tidaknya gambar/tabel/hasil awal, serta peran SLB dalam penjurian.
- Chamber 3 (emisi) adalah tambahan baru terhadap empat domain 2026 dan selaras dengan slogan SLB di booklet ("more energy, but less carbon"); chamber ini kemungkinan lebih sepi peminat dibanding chamber 1, tetapi juga lebih sulit datanya.

### Gaps
- Nama juri 2027, FAQ, webinar khusus Hackathon, dan topik PetroInsight/IPGL 2027: tidak ditemukan di situs; Instagram tidak bisa ditelusuri.
- Template abstrak (batas kata/halaman, struktur wajib) tidak ada di berkas teks yang dibaca; harus dilihat dari template asli panitia.
- Tanggal rilis case final (Januari atau Februari 2027) perlu konfirmasi panitia.

---

## 3. Keterlibatan SLB dalam kompetisi data/AI mahasiswa (dunia dan Indonesia)

### Takeaway
SLB biasanya hadir sebagai sponsor teknologi dan penyedia platform (Delfi, Dataiku) sekaligus juri, bukan sekadar pemberi nama. Pernyataan resmi SLB menonjolkan rekomendasi yang bisa dipertahankan dengan bukti, penilaian ketidakpastian, dan kaitan analisis dengan keputusan bisnis.

### Cited Findings
- [V] AAPG Imperial Barrel Award 2026: SLB menjadi technology sponsor, memberi tim akses ke platform digital Delfi beserta pelatihan untuk menganalisis data seismik, sumur, dan geokimia nyata. Tim dari 82 universitas; 10 minggu; juri menilai analisis teknis plus teamwork, kreativitas, inovasi, dan komunikasi. Juara global (Houston, 17 Agustus 2026): Institut Teknologi Bandung. — [SLB Newsroom, 20 Agustus 2026](https://www.slb.com/newsroom/features/2026/2026-0820-aapg-winners)
- [V] Yang ditonjolkan SLB dalam artikel itu: mahasiswa dapat menilai ketidakpastian, menimbang interpretasi yang bersaing, menghubungkan analisis dengan keputusan bisnis dan operasional, dan memberi rekomendasi yang bisa dipertahankan dengan bukti. Kutipan VP Digital SLB: "Digital fluency is becoming fundamental to how geoscientists interpret data and make decisions." — [SLB Newsroom](https://www.slb.com/newsroom/features/2026/2026-0820-aapg-winners)
- [V] IPFEST 2026 (Indonesia): Hackathon pertama diselenggarakan "in collaboration with SLB, SKK Migas, and PHE OSES". — [JPT/TWA](https://jpt.spe.org/twa/spe-bandung-institute-of-technology-student-chapters-year-of-milestones)
- [S] Hackathon Petroaim 1.0 (Indonesia; tahun tidak terbaca): penutup rangkaian yang diadakan Teknik Perminyakan Universitas Pertamina, IATMI, dan IATMI SM Universitas Pertamina dengan SLB sebagai main technology sponsor; sepuluh pertemuan mencakup dasar AI, platform Dataiku, Python, dan prototyping ML; sepuluh tim (30 mahasiswa) memakai dua dataset bersama; perwakilan SLB Indonesia menjadi salah satu juri. — [LinkedIn, profil juri SLB](https://id.linkedin.com/in/chrsmrsh)
- [S] SPG–SLB Hackathon 2025 (India): Phase 1 menyaring tim; Phase 2 berupa "Collaborative Finals (8 Hours)" tatap muka di Jaipur pada 25 Oktober 2025, tim diacak ulang, problem statement dan dataset baru dibuka pada hari itu, kriteria penilaian baru dibagikan saat sesi pembukaan. — [SPG India: Hackathon 2025](https://spgindia.org/spg2025/hackathon-2025); [Guidelines Phase 2](https://spgindia.org/spg2025/document/guidelines-for-phase2.pdf)
- [S] Ada AI Hackathon yang diselenggarakan SPE International bersama SLB (detail tidak terbaca). — [LinkedIn, peserta](https://no.linkedin.com/in/jackson-thomas-93bba851)
- [S] SLB Academia Innovation Program (webinar 2026) memberi mahasiswa, peneliti, dan lulusan baru kesempatan menampilkan karya di SLB Digital Forum 2027, 14–17 Juni 2027, Kopenhagen. — [SLB webinar](https://www.slb.com/resource-library/webinar/di/2026/turn-your-research-into-industry-impact-with-the-academia-innovation-program)

### Inferences
- Juri dari SLB cenderung menghargai solusi yang terbaca seperti alur kerja digital siap pakai (data masuk, model, keputusan, dampak), bukan notebook model saja; ini cocok dengan rumusan booklet "delivering digital at scale".
- Menyelaraskan istilah dan arsitektur solusi dengan cara SLB membingkai produk digitalnya (platform data, alur kerja terintegrasi, keputusan operasional, dekarbonisasi) kemungkinan menambah nilai "relevance". Hindari nada promosi produk; cukup tunjukkan solusi bisa hidup di ekosistem semacam itu.
- Karena SLB memakai Dataiku dan Delfi di kegiatan kampus, dataset final 2027 bisa saja disertai akses platform; tim sebaiknya siap bekerja di Python murni maupun di platform low-code.

### Gaps
- Problem statement dan dataset spesifik yang dipakai SLB di Petroaim, SPG–SLB, dan SPE–SLB AI Hackathon: tidak terbaca.
- Kriteria penilaian tertulis dari hackathon SLB mana pun: tidak ditemukan.
- Kemitraan SLB–Dataiku dan nama produk digital SLB terkini (misalnya Lumi, Delfi, OptiSite, solusi metana) tidak diverifikasi di sesi ini; perlu riset terpisah sebelum disebut di abstrak.

---

## 4. Kompetisi pembanding dan apa yang menang

### Takeaway
Di kompetisi leaderboard internasional (FORCE 2020, SPWLA PDDA 2020), pemenang ditentukan oleh generalisasi ke sumur buta, bukan skor publik; di kompetisi Indonesia berbasis juri (SKK Migas 2025–2026, ReEnergize 2025), pemenang selalu membawa angka dampak bisnis dan masalah keputusan operasional yang spesifik.

### Cited Findings

**FORCE 2020 Machine Learning Competition (Norwegia, 2020) — klasifikasi litologi dari well log**
- [V] 329 tim mendaftar, 148 submit ke leaderboard terbuka; 30 teratas diundang menyerahkan model untuk hidden test set, hanya 13 yang kodenya mudah dijalankan panitia. Skor memakai penalty matrix (salah label tertentu lebih mahal). — [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- [V] Hasil akhir: 1) Olawale Ibrahim (peringkat 24 di leaderboard terbuka), 2) GIR Team (peringkat 11), 3) Lab.ICA-Team (peringkat 6). Pemimpin leaderboard terbuka turun ke peringkat 11 di tes akhir. — [GitHub FORCE 2020](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- [V] Pemenang adalah mahasiswa geofisika terapan Federal University of Technology Akure, Nigeria; 2.200 solusi dinilai terhadap sepuluh sumur buta; kecocokan mesin dengan interpretasi manusia sekitar 80–95%; pada satu interval, label "ground truth" ternyata salah. Kutipan panitia: "Real ground truth data is hard to come by." — [GeoExPro, 19 November 2020](https://geoexpro.com/and-the-winner-is-the-human-with-the-machine/)
- [S] Retrospektif panitia: skor turun di data buta karena overfitting dan distribusi litologi yang berbeda; tujuh tim teratas praktis seri. — [Sodir/FORCE: hasil kompetisi](https://sodir.no/en/force/Previous-events/2020/results-of-the-FORCE-2020-lithology-competition)

**SPWLA PDDA Machine Learning Contest**
- [V] 2020: prediksi log sonik DTC dan DTS dari tujuh log konvensional; data dari dataset VOLVE (Equinor); metrik RMSE pada hidden dataset; kode wajib notebook yang dapat direproduksi dengan seed. Lima teratas: UTFE (neural network, RMSE 12,36), iwave (LSTM, 12,55), RockAbusers (random forest, 13,21), StuckAtHome (tree ensemble, 13,43), SedStrat (ensemble, 13,85). — [GitHub PDDA SIG 2020](https://github.com/pddasig/Machine-Learning-Competition-2020)
- [S] Lima model teratas 2020 mengalahkan benchmark rata-rata 27% dalam RMSE. — [JPT/TWA: Generating Shear Sonic Logs by Machine Learning](https://jpt.spe.org/twa/generating-shear-sonic-logs-by-machine-learning-lessons-learned-from-a-competition)
- [S] Edisi berikutnya: estimasi shale volume, porositas, dan saturasi fluida dari log (delapan sumur satu lapangan); 2023: automatic well-log depth shift. — [GitHub peserta](https://www.github.com/Iron486/SPWLA_PDDA_SIG_machine_learning_competition); [Agenda SPWLA ML 2023](https://www.spwla.org/documents/Events/2023%20SPWLA%20ML%20Topical%20Conference%20Final%20Agenda.pdf)

**SPE Europe Energy GeoHackathon**
- [V] 2021: daring, 11 Oktober–18 Desember 2021; final memakai dataset lapangan geotermal Belanda; tugas menyusun rencana pengembangan untuk "satisfy 180 MW demand over 20 years with the lowest Levelized Cost of Heat". Juara 1 tim Stanford: metode data-driven untuk memprediksi output energi, memodelkan keekonomian, dan mengoptimalkan penempatan sumur. — [Stanford Geothermal](https://geothermal.stanford.edu/news/geothermal-team-won-1st-place-energy-hackathon)
- [S] 2024: data Kroasia; prediksi properti reservoir untuk dua sumur baru dari data sumur dan seismik enam sumur lain. 2025: agentic AI workflow untuk merangkum well report, mengambil parameter kapasitas produksi sumur, dan menjalankan nodal analysis dengan data sumur terbuka Belanda. — [JPT: Energy GeoHackathon](https://jpt.spe.org/energy-geohackathon-tackles-the-energy-transition); [TWA: pendaftaran GeoHackathon 2025](https://jpt.spe.org/twa/registration-opens-for-2025-spe-europe-energy-geohackathon)

**SKK Migas IOC Digital Hackathon AI/ML Hulu Migas (Indonesia)**
- [V] 2026 (tahun keempat): sekitar 700 peserta dari KKKS dan universitas (naik dari sekitar 200 pada 2023–2025); kategori Surface dan Subsurface (PoC dan Implementasi) plus kategori universitas. Kategori universitas: juara 1 tim Jago, Universitas Gadjah Mada, dengan "GUARD: Generative and Understanding for Anomaly Response and Detection"; juara 2 tim HASTA, ITS; juara 3 tim Besok Lulus, Universitas Indonesia. Panitia mengklaim potensi nilai sekitar Rp 4,67 triliun dari seluruh solusi. — [Investortrust, 7 Juli 2026](https://investortrust.id/business/108746/hackathon-ai-hulu-migas-2026-hasilkan-potensi-nilai-ekonomi-rp-4-67-triliun)
- [V] Juara KKKS 2026: LandGuard (PHR; early-warning AI perlindungan aset lahan), C.O.R (PHR; efisiensi perencanaan pengeboran dan pengurangan waktu tidak produktif), SONAR (PHE OSES; sistem hibrida AI/ML pengelolaan data subsurface), Al-Chemist 2.0 (PHR; ML untuk keberhasilan stimulasi kimia di Duri). — [Investortrust](https://investortrust.id/business/108746/hackathon-ai-hulu-migas-2026-hasilkan-potensi-nilai-ekonomi-rp-4-67-triliun)
- [V] Juara 2 universitas 2026, tim Hasta ITS: "TAROS (Turnaround AI Reinforcement Optimization Scheduler)" memakai Deep Reinforcement Learning, Graph Neural Network, dan Serial Schedule Generation Scheme pada data maintenance nyata (5.000 task, 39 jenis resource); waktu penjadwalan turun dari 40–80 jam menjadi sekitar 5 jam; simulasi pencegahan kehilangan produksi hingga Rp 3,2 miliar per siklus. Kutipan: "Angka tersebut murni simulasi dan belum diuji langsung di lapangan PHR." — [ITS News, 21 Juli 2026](https://www.its.ac.id/news/gagas-inovasi-berbasis-ai-tim-its-raih-juara-hackathon-skk-migas/)
- [V] 2025: tim THATPOOL (PHE OSES) juara 2 kategori Implementasi dengan prediksi saturasi minyak sisa berbasis ML di reservoir karbonat; hasil lapangan: tambahan 542 BOPD dan penghematan Rp 7,18 miliar. — [Republika, 8 Juli 2025](https://ekonomi.republika.co.id/berita/sz34c5423/akselerasi-digital-phe-oses-tambah-produksi-542-bopd)
- [S] 2023: PGN Saka juara 1 hackathon di IOC Forum SKK Migas. — [Bisnis.com, 27 November 2023](https://market.bisnis.com/read/20231127/192/1718367/pgn-saka-raih-juara-1-lomba-hackaton-di-ioc-forum-skk-migas)

**Kompetisi mahasiswa Indonesia lain**
- [V] ReEnergize Summit 2025 (SRE UI): juara 1 tim ITB dengan "EGSmart 1.0: Enhanced Geothermal System (EGS) Drilling Optimization Based on Multi-Model Machine Learning with 30 Driving Factors" (prediksi ROP, data sumur pilot Utah FORGE 16B(78)-32). Artikel tidak memuat angka akurasi; kemenangan dikaitkan dengan fokus dan kepercayaan diri saat presentasi dan Q&A. — [ITB News, 23 Juli 2025](https://itb.ac.id/news/itb-student-team-wins-national-competition-with-innovation-to-improve-geothermal-drilling-efficiency-using-machine-learning/62661)
- [S] UT Austin PGE Energy AI Hackathon (AS) berjalan tahunan; juara 1 edisi 2022 bernama HackBros. — [UT PGE](https://pge.utexas.edu/?p=3973)

### Inferences
- Dua "liga" berbeda: (a) leaderboard, yang menang adalah validasi anti-overfitting; (b) penjurian proposal/demo, yang menang adalah masalah bisnis yang tajam plus angka dampak. Penyisihan IPFEST 2027 murni liga (b); finalnya gabungan (model performance masuk Content 40%, tetapi Q&A 35%).
- Di Indonesia, juri industri (SKK Migas, KKKS) konsisten menilai lewat "value creation" dalam rupiah, barel, atau jam kerja; abstrak tanpa angka dampak akan terlihat lemah dibanding norma ini.
- Topik pemenang 2026 di Indonesia bergeser dari prediksi properti ke otomasi keputusan dan GenAI (penjadwalan turnaround, anomaly response generatif, pengelolaan data subsurface hibrida).

### Gaps
- SPE Gulf Coast Section ML Challenge, Xeek/ThinkOnward (Equinor/Shell), EAGE hackathon, Aramco upstream hackathon, datathon PETRONAS dan Petrobras, SPE Africa Region Datathon 2025, serta lomba data-science di UPN, Trisakti, UI, UGM, Universitas Pertamina, IATMI, SPE Java: belum ditelusuri (kuota pencarian habis) atau halamannya gagal dibuka.
- Rincian metode juara 1 universitas SKK Migas 2026 (GUARD, UGM) dan format final SKK Migas (pitching/demo): tidak ditemukan.
- Detail teknis solusi pemenang FORCE 2020 dan ringkasan resmi SPWLA ada di PDF yang tidak diunduh.

---

## 5. Pola: tipe masalah yang berulang, yang terlalu sering dipakai, dan ciri pemenang

### Takeaway
Tipe masalah yang paling sering muncul (klasifikasi litologi/facies, sintesis log, prediksi properti reservoir dari log, prediksi ROP, forecasting produksi) justru persis contoh yang ditulis booklet untuk Chamber 1, sehingga paling rawan terasa generik. Pemenang menonjol karena membingkai ML sebagai alat keputusan dengan angka dampak, validasi jujur pada data yang belum dilihat, dan keterusterangan tentang batasan.

### Cited Findings
- [V] Masalah berulang di kompetisi publik: litologi dari well log (FORCE 2020, 329 tim) — [GitHub FORCE](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition); log sonik sintetis dari data Volve (SPWLA 2020) — [GitHub PDDA](https://github.com/pddasig/Machine-Learning-Competition-2020); prediksi ROP (ReEnergize 2025) — [ITB News](https://itb.ac.id/news/itb-student-team-wins-national-competition-with-innovation-to-improve-geothermal-drilling-efficiency-using-machine-learning/62661)
- [L] Booklet sendiri menyebut contoh Chamber 1: "well log interpretation and reservoir characterization", "drilling optimizers that improve rate of penetration (ROP) and reduce non productive time (NPT)", "production forecasting and optimization tools". — `sumber_asli/booklet_preliminary_case.txt`, hlm. 7
- [V] Ciri pemenang: angka dampak bisnis. TAROS: 40–80 jam menjadi sekitar 5 jam dan Rp 3,2 miliar per siklus — [ITS News](https://www.its.ac.id/news/gagas-inovasi-berbasis-ai-tim-its-raih-juara-hackathon-skk-migas/); THATPOOL: 542 BOPD dan Rp 7,18 miliar — [Republika](https://ekonomi.republika.co.id/berita/sz34c5423/akselerasi-digital-phe-oses-tambah-produksi-542-bopd); juara IPFEST 2026: proyeksi "millions of dollars" dengan evaluasi ekonomi stokastik — [ITB News](https://itb.ac.id/news/itb-students-develop-ai-to-help-the-oil-and-gas-industry-save-millions-of-dollars-and-make-faster-decisions/63353)
- [V] Ciri pemenang: ML sebagai pendukung keputusan operasional (screening kandidat intervensi, penjadwalan turnaround, early warning), bukan prediksi demi prediksi. — [ITB News](https://itb.ac.id/news/itb-students-develop-ai-to-help-the-oil-and-gas-industry-save-millions-of-dollars-and-make-faster-decisions/63353); [Investortrust](https://investortrust.id/business/108746/hackathon-ai-hulu-migas-2026-hasilkan-potensi-nilai-ekonomi-rp-4-67-triliun)
- [V] Ciri pemenang: validasi pada data yang belum dilihat. FORCE 2020: pemenang akhir berasal dari peringkat 24 leaderboard, pemimpin leaderboard jatuh ke peringkat 11 — [GitHub FORCE](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition); tugas akhir ITB 2026 bertopik sama dengan juara IPFEST 2026 memakai blind test sepuluh sumur, SHAP, dan GUI — [Digilib ITB](https://digilib.itb.ac.id/gdl/view_data/screening-sumur-mati-lepas-pantai-untuk-menentukan-kelayakan-intervensi-menggunakan-pendekatan-pembelajaran-mesin-dan-rekayasa-teknik-di-lapangan-x-12222122)
- [V] Ciri pemenang: tim lintas disiplin dengan pembagian kerja modular (perminyakan + TI). — [ITB News](https://itb.ac.id/news/itb-students-develop-ai-to-help-the-oil-and-gas-industry-save-millions-of-dollars-and-make-faster-decisions/63353)
- [V] Ciri pemenang: jujur soal status dan batasan ("murni simulasi", "still at the simulation stage"). — [ITS News](https://www.its.ac.id/news/gagas-inovasi-berbasis-ai-tim-its-raih-juara-hackathon-skk-migas/); [ITB News](https://itb.ac.id/news/itb-students-develop-ai-to-help-the-oil-and-gas-industry-save-millions-of-dollars-and-make-faster-decisions/63353)
- [V] Label dan ground truth sering tidak sempurna; mengakui ketidakpastian data adalah bagian dari kematangan teknis. — [GeoExPro](https://geoexpro.com/and-the-winner-is-the-human-with-the-machine/)
- [V] SLB menonjolkan penilaian ketidakpastian dan rekomendasi yang bisa dipertahankan dengan bukti. — [SLB Newsroom](https://www.slb.com/newsroom/features/2026/2026-0820-aapg-winners)

### Inferences
- **Lemah untuk novelty** (banyak pesaing akan memilihnya karena ada di booklet dan datanya mudah): klasifikasi litologi/facies FORCE 2020, sintesis log sonik Volve, prediksi ROP generik, forecasting produksi Volve dengan LSTM, predictive maintenance ESP/pompa generik, deteksi korosi dengan CNN generik. Topik ini masih bisa menang hanya jika dibungkus menjadi keputusan operasional spesifik dengan angka dampak.
- **Topik well intervention candidate screening sudah menjadi juara 2026**; mengulanginya tanpa pembeda jelas berisiko dianggap tiruan.
- **Lebih segar** berdasarkan arah pemenang 2025–2026: optimasi keputusan (penjadwalan, prioritisasi, alokasi), kombinasi fisika + ML, GenAI/agentic untuk dokumen dan respons anomali, serta Chamber 3 (flaring, metana, carbon intensity per barrel) yang belum punya juara preseden di IPFEST.
- Enam pembeda yang layak ada di abstrak: (1) satu angka dampak bisnis dengan asumsi yang disebut; (2) unsur physics-informed atau batasan rekayasa yang membuat model masuk akal; (3) skema validasi blind well/blind field atau time-split; (4) keluaran yang bisa dipakai (dashboard, rekomendasi GO/NO-GO, peringkat prioritas); (5) estimasi ketidakpastian; (6) keselarasan dengan alur kerja digital partner tanpa nada promosi.

### Gaps
- Tidak ada rubrik juri IPFEST 2026 atau komentar juri yang terbaca, sehingga bobot relatif antar-ciri di atas adalah inferensi dari artikel pemenang, bukan pernyataan juri.
- Tidak ada data tentang topik yang dipilih seluruh peserta penyisihan 2026, sehingga klaim "over-used" bersandar pada kompetisi publik dan contoh di booklet.

---

## 6. Menulis abstrak: panduan SPE, alasan ditolak, dan menampilkan hasil awal di ruang sempit

### Takeaway
Struktur empat bagian SPE (Objectives/Scope; Methods, Procedures, Process; Results, Observations, Conclusions; Novel/Additive Information) dalam 225–450 kata memetakan hampir satu-satu ke kriteria Content IPFEST (relevance, comprehensiveness, conciseness, innovation). Penolakan paling umum di SPE: tidak ada kebaruan, nada komersial, dan tulisan yang tidak jelas.

### Cited Findings
- [V] SPE: proposal makalah dapat dibatasi pada empat "factual highlights": "Objectives/Scope", "Methods, Procedures, Process", "Results, Observations, Conclusions", "Novel/Additive Information". — [SPE: Authoring Conference Papers](https://www.spe.org/authors/papers/)
- [V] SPE: "The suggested limit of 225-450 words" bersifat pedoman. — [SPE: Authoring Conference Papers](https://www.spe.org/authors/papers/)
- [V] SPE: proposal harus "Contribute technically sound knowledge in a particular area of petroleum technology", memuat pengetahuan yang belum dipublikasikan, dan "Not be commercial in nature and will not promote specific companies, products or services". Penerimaan bergantung pada "program size, topics covered, and quality of paper proposals". — [SPE: Authoring Conference Papers](https://www.spe.org/authors/papers/)
- [S] Kiat dari materi SPE lain: hindari kata "new" dan "improved" di judul; jangan memasukkan tinjauan pustaka ke bagian objective; jelaskan apa dan bagaimana metodenya serta mengapa temuannya penting; kalimat sederhana dan langsung. — [SPE webinar Terry Palisch: How to Write an Abstract and Get it Accepted (PDF, tidak diunduh)](https://file.streaming.spe.org/wp-content/uploads/2024/02/22130532/How-to-Write-an-Abstract-and-get-it-Accepted-.pdf); [SPE: Writing a Proposal](https://spe.org/authors/resources/write-abstract.php)
- [S] Instruksi reviewer SPE: makalah yang mempromosikan produk/perusahaan dipenalti; nilai turun bila ada masalah bahasa yang signifikan atau isi teknis tidak jelas. — [SPE Reviewer Instructions (PDF, tidak diunduh)](https://www.spe.org/media/filer_public/fd/65/fd65df46-af2c-4a10-b71d-bd69eaa79a16/reviewerinstructions_final.pdf)
- [L] Kriteria IPFEST 2027: Delivery 20% ("effectiveness of conveying ideas and solutions within the abstract, and adherence to the abstract's structure"); Content 80% ("conciseness, relevance, comprehensiveness, and innovation"). Pelanggaran format (tanpa template, identitas universitas, nama file salah, terlambat) dapat dipotong hingga 10%, ditolak, atau didiskualifikasi. — `sumber_asli/invitation_letter_umum_dan_hackathon.txt`, hlm. 113; `sumber_asli/booklet_preliminary_case.txt`, hlm. 9
- [V] Contoh abstrak teknis padat yang lengkap dalam satu paragraf (masalah, data, definisi sukses terukur, tujuh model, skema validasi, metrik, blind test, parameter kunci, deliverable): abstrak tugas akhir ITB 2026 tentang screening intervensi sumur. — [Digilib ITB](https://digilib.itb.ac.id/gdl/view_data/screening-sumur-mati-lepas-pantai-untuk-menentukan-kelayakan-intervensi-menggunakan-pendekatan-pembelajaran-mesin-dan-rekayasa-teknik-di-lapangan-x-12222122)

### Inferences
- Pemetaan yang disarankan: Objectives/Scope menjawab **relevance** (masalah operasional, siapa penggunanya, berapa kerugiannya); Methods menjawab **comprehensiveness** (data, fitur berbasis fisika, model, validasi, alur end-to-end sampai produk); Results menjawab **conciseness** dan kredibilitas (dua atau tiga angka saja); Novel/Additive menjawab **innovation** (satu kalimat tegas: apa yang belum dilakukan orang lain).
- Menampilkan hasil awal di ruang sempit: satu kalimat berisi dataset publik + skema validasi + satu metrik + pembanding baseline (pola "X% lebih baik dari baseline pada N sumur buta"), lalu satu kalimat dampak bisnis dengan asumsi eksplisit. Pola 27% lebih baik dari benchmark di SPWLA 2020 adalah contoh format klaim yang mudah dicerna.
- Definisikan target secara terukur (contoh di tugas akhir ITB: sukses = kenaikan minyak minimal 5%); definisi semacam ini membuat abstrak terlihat "technically sound".
- Aturan anti-komersial SPE berlaku sebagai etiket: sebut keselarasan dengan alur kerja digital industri, jangan menulis seperti brosur SLB.
- Penyebab kalah yang paling mungkin di penyisihan: masalah terlalu umum, daftar algoritma tanpa alasan pemilihan, tanpa angka, tanpa rencana data, klaim kebaruan tanpa pembanding, dan pelanggaran template/anonimitas (risiko potongan 10%).

### Gaps
- Halaman SPE "Writing a Proposal" menolak akses (403) dan dua PDF SPE tidak diunduh; butir bertanda [S] perlu dicek ulang sebelum dikutip.
- Template abstrak IPFEST 2027 (batas kata, boleh tidaknya gambar/tabel, bagian wajib) belum terbaca; ini menentukan seberapa banyak hasil awal bisa ditampilkan.
- Tidak ditemukan contoh abstrak peserta IPFEST 2026 yang lolos.

---

## 7. Pelajaran praktis untuk babak final: dataset, tooling, demo, pertanyaan juri

### Takeaway
Final IPFEST adalah proyek sekitar lima minggu (rilis case 20–26 Januari, submission 27 Februari, tampil 19 Maret 2027) dengan Q&A berbobot 35%, lebih besar daripada presentasi dan demo (25%); pemahaman mendalam dan kemampuan mempertahankan pilihan lebih menentukan daripada tampilan. Dataset final 2027 belum diketahui; preseden 2026 mengarah ke data sumur/produksi operator untuk masalah keputusan operasional.

### Cited Findings
- [L] Final: produk ML harus "demonstrate an end-to-end workflow and provide meaningful insights, predictions, recommendations, or decision support"; dataset disediakan dan boleh ditambah data eksternal; bebas platform/bahasa/framework; submission berupa source code (.zip/.rar) dan .pptx tanpa identitas universitas. — `sumber_asli/invitation_letter_umum_dan_hackathon.txt`, hlm. 112–113
- [L] Bobot final: Content 40% (identifikasi masalah, pemrosesan data, kesesuaian metodologi dan model, performa model, inovasi, dampak); Presentation & Live Demonstration 25% (termasuk "data workflow, machine learning model, predictions, and dashboard or visualization"); Q&A 35% ("comprehension of the case"). Tiga juri; presentasi yang melebihi durasi dihentikan. — `sumber_asli/invitation_letter_umum_dan_hackathon.txt`, hlm. 114–115
- [V] Linimasa final 2027: rilis case 20–27 Januari, submission 27 Februari, technical meeting 18 Maret, final 19 Maret. — [ipfest2027.com, halaman Hackathon](https://ipfest2027.com/competitions/hackathon-competition.html)
- [V] Preseden 2026: jeda rilis case final (sekitar 4 Januari 2026) ke hari final (14 Februari 2026) sekitar enam minggu; juara membangun sistem screening kandidat well intervention dengan evaluasi ekonomi stokastik dan alur kerja modular. — [Situs IPFEST 2026](https://ipfest-2026.web.app/competitions/hackathon-competition.html); [ITB News](https://itb.ac.id/news/itb-students-develop-ai-to-help-the-oil-and-gas-industry-save-millions-of-dollars-and-make-faster-decisions/63353)
- [V] Dataset publik yang lazim dipakai kompetisi sejenis: VOLVE (Equinor) untuk log sumur; data sumur FORCE 2020 di GitHub. — [GitHub PDDA](https://github.com/pddasig/Machine-Learning-Competition-2020); [GitHub FORCE](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- [V] Reproduksibilitas adalah syarat keras di kompetisi sejenis: di FORCE 2020 hanya 13 dari 30 tim teratas yang kodenya mudah dijalankan panitia; SPWLA mewajibkan seed dan notebook yang bisa dijalankan. — [GitHub FORCE](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition); [GitHub PDDA](https://github.com/pddasig/Machine-Learning-Competition-2020)
- [V] Generalisasi adalah titik lemah yang sering terbuka: peringkat berubah drastis antara leaderboard terbuka dan data tersembunyi. — [GitHub FORCE](https://github.com/bolgebrygg/Force-2020-Machine-Learning-competition)
- [S] Platform yang dipakai SLB di kegiatan kampus: Dataiku (Petroaim 1.0) dan Delfi (AAPG IBA 2026 [V]). — [LinkedIn juri SLB](https://id.linkedin.com/in/chrsmrsh); [SLB Newsroom](https://www.slb.com/newsroom/features/2026/2026-0820-aapg-winners)
- [V] Di lomba ML energi lain, juara mengaitkan kemenangan dengan fokus dan kepercayaan diri saat presentasi dan Q&A. — [ITB News, ReEnergize 2025](https://itb.ac.id/news/itb-student-team-wins-national-competition-with-innovation-to-improve-geothermal-drilling-efficiency-using-machine-learning/62661)

### Inferences
- **Tooling** (rekomendasi, tidak bersumber dari panitia): pipeline Python yang bisa dijalankan ulang dengan satu perintah dan seed tetap, plus dashboard ringan (misalnya Streamlit) yang menampilkan data masuk, prediksi, penjelasan (SHAP), ketidakpastian, dan rekomendasi keputusan. Rubrik menyebut "dashboard or visualization" secara eksplisit, jadi dashboard praktis wajib.
- **Demo**: siapkan cadangan luring (rekaman layar dan dataset lokal) karena demo dilakukan langsung di kampus ITB dan waktu dipotong keras.
- **Urutan kerja yang meniru juara 2026**: studi literatur dan pemetaan faktor dulu, lalu modul paralel (data/feature, model, ekonomi, dashboard), dengan satu orang domain perminyakan memegang "kebenaran rekayasa".
- **Tambahkan lapisan ekonomi dengan ketidakpastian** (misalnya Monte Carlo atas harga minyak, tingkat keberhasilan, biaya), karena itulah pembeda eksplisit juara 2026.
- **Pertanyaan juri yang mungkin** (diturunkan dari rubrik, pernyataan SLB, dan pelajaran FORCE; bukan dari daftar resmi): Mengapa model ini dan bukan yang lebih sederhana? Bagaimana mencegah data leakage dan bagaimana skema split-nya (per sumur atau per waktu)? Bagaimana performa pada sumur/lapangan yang belum dilihat? Seberapa andal labelnya? Fitur mana yang paling berpengaruh dan apakah masuk akal secara fisika? Seberapa yakin modelnya (interval ketidakpastian)? Dari mana angka dampak ekonomi dan apa asumsinya? Apa yang terjadi bila sensor hilang atau data kotor? Bagaimana di-deploy dan dipelihara di operasi nyata, dan siapa penggunanya? Apa batasan dan langkah berikutnya?
- Karena Q&A 35%, setiap anggota harus bisa menjawab di luar modulnya; latihan tanya-jawab silang lebih bernilai daripada memoles slide.

### Gaps
- Dataset dan case final 2027: belum dirilis (jadwal 20–26 Januari 2027).
- Durasi presentasi dan demo, ketersediaan internet di ruang final, serta apakah juri menjalankan kode peserta: tidak tercantum di berkas yang dibaca.
- Tidak ditemukan catatan publik tentang pertanyaan juri pada final 2026, maupun tooling yang dipakai finalis 2026 (Streamlit atau lainnya).
- Belum ada bukti apakah SLB akan menyediakan akses platform (Delfi/Dataiku) untuk finalis 2027.
