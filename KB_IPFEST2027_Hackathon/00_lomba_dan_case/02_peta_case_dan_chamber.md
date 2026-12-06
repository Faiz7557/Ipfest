# Peta Case: Preliminary Case Hackathon IPFEST 2027

Sumber: `Hackathon Competition Preliminary Booklet IPFEST 2027.pdf` hal. 3–9. Teks asli ada di [sumber_asli/booklet_preliminary_case.txt](sumber_asli/booklet_preliminary_case.txt). Kutipan berbahasa Inggris di bawah diambil langsung dari booklet. Bagian yang diberi label "Tafsir" adalah pembacaan penyusun dokumen ini, bukan isi booklet.

## 1. Rantai logika case

1. **General theme.** Sektor energi berubah: permintaan naik, operasi makin rumit, tekanan menurunkan emisi makin besar. Indonesia memikul dua tanggung jawab sekaligus, yaitu menjamin pasokan energi dan mencapai net-zero 2060. Jawabannya adalah inovasi yang menggabungkan "engineering expertise, digital technology, and sustainable practices".
2. **Subtema Hackathon.** Setiap tahap operasi migas menghasilkan data yang menyimpan jawaban atas tiga pertanyaan: "how to produce more efficiently, operate more safely, and leave a smaller carbon footprint". Tiga pertanyaan ini dipetakan satu per satu ke tiga chamber.
3. **Mitra.** SLB, dengan slogan "more energy, but less carbon". Peserta bekerja dengan "real-world problem statements inspired by SLB's digital solutions, operational challenges, and technological innovations".
4. **Problem statement.** Operator Indonesia harus menjaga produksi dan keandalan operasi sambil menghadapi "rising costs, aging assets, and operational risks", semuanya dalam perjalanan menuju NZE 2060.
5. **Tugas.** Pilih satu chamber, lalu tulis abstrak solusi machine learning.

## 2. Pendekatan yang diminta: open innovation

Booklet tidak memberi soal tertutup. Tim diminta menentukan sendiri empat hal:

- "identify a relevant problem within the oil and gas industry"
- "define a clear objective"
- "determine the most suitable approach"
- "and supporting data to solve it"

Kalimat kunci tentang cara menilai mutu solusi:

> "Rather than pursuing model complexity for its own sake, participants are expected to integrate engineering understanding with AI-powered approaches to develop solutions that are problem-oriented, technically sound, and applicable to real-world operations"

Dari kalimat itu ada tiga uji yang bisa dipakai untuk setiap ide:

| Uji | Pertanyaan pemeriksa |
|---|---|
| Problem-oriented | Apakah masalahnya nyata, spesifik, dan punya angka kerugian? |
| Technically sound | Apakah datanya ada, validasinya benar, dan fisikanya masuk akal? |
| Applicable to real-world operations | Siapa yang memakai keluarannya, kapan, dan keputusan apa yang berubah? |

## 3. Tiga chamber

### Chamber 1: Digitalized Upstream Optimization & Integrated Smart Field Management

| Unsur | Isi booklet |
|---|---|
| Pertanyaan subtema | Produce more efficiently |
| Lingkup | Rantai nilai hulu: "subsurface characterization and drilling operations to production management" |
| Masalah yang disebut | "high costs, technical uncertainty, and complex interdependencies between reservoir, well, and surface systems" |
| Kebutuhan | "intelligent tools that support faster and more accurate decisions" |
| Contoh solusi | (a) model ML untuk well log interpretation dan reservoir characterization; (b) AI-powered drilling optimizer yang menaikkan ROP dan menurunkan NPT; (c) production forecasting dan optimization |
| Tujuan | Mengubah workflow hulu tradisional menjadi sistem yang "intelligent, integrated, and data-driven" untuk "maximize field output, reduce operational uncertainty" serta operasi yang lebih aman dan efisien |
| Kata kunci | integrated, smart field, reservoir–well–surface, ROP, NPT, forecasting |

Tafsir: kata "Integrated" muncul di judul dan di tujuan. Solusi yang menghubungkan lebih dari satu disiplin (misalnya subsurface dengan produksi) lebih sejalan dengan judul chamber daripada model satu tugas yang berdiri sendiri.

### Chamber 2: Predictive Asset Integrity, Automated Inspection & Safety Management

| Unsur | Isi booklet |
|---|---|
| Pertanyaan subtema | Operate more safely |
| Lingkup | Menjaga aset tetap "safe, reliable, and productive throughout their life cycle" |
| Aset yang disebut | "pumps, compressors, pipelines, and processing facilities" |
| Masalah yang disebut | Kegagalan tak terduga yang berujung "costly downtime, safety incidents, and environmental risks" |
| Contoh solusi | (a) predictive maintenance dari data sensor dan data maintenance; (b) inspeksi otomatis dengan computer vision untuk "corrosion, cracks, or leaks"; (c) early warning untuk "abnormal operating conditions and unsafe acts" sebelum menjadi "gas releases, fires, or well kicks" |
| Tujuan | Bergeser "from reactive repair to proactive, data-driven decision-making" yang menaikkan equipment availability, memperkuat safety performance, menurunkan biaya maintenance, dan memperpanjang nilai aset |
| Kata kunci | predictive, sensor + maintenance data, computer vision, early warning, unsafe acts, well kicks |

Tafsir: chamber ini memuat tiga jenis data yang sangat berbeda (time series sensor, citra, dan catatan teks atau video perilaku). "Well kicks" disebut di sini, sehingga deteksi kick saat pengeboran bisa masuk Chamber 2 walaupun pengeboran juga ada di Chamber 1.

### Chamber 3: Low-Carbon Petroleum Operations & Intelligent Emissions Management

| Unsur | Isi booklet |
|---|---|
| Pertanyaan subtema | Leave a smaller carbon footprint |
| Lingkup | Mengurangi jejak lingkungan kegiatan migas dengan data dan AI |
| Masalah yang disebut | Tekanan menurunkan emisi GRK sambil tetap memenuhi permintaan energi; operator butuh cara andal untuk "monitor, predict, and minimize emissions without compromising production" |
| Contoh solusi | (a) deteksi dan kuantifikasi methane leaks dari data sensor atau citra; (b) prediksi flaring dan venting events dari parameter operasi; (c) monitoring dan forecasting carbon intensity per barrel |
| Tujuan | Inovasi yang "significantly cut emissions while maintaining operational performance", mendukung NZE Indonesia |
| Kata kunci | methane, flaring, venting, carbon intensity per barrel, tanpa mengorbankan produksi |

Tafsir: syarat "without compromising production" berarti solusi emisi harus menunjukkan hubungan dengan kinerja produksi, bukan hanya pelaporan emisi.

## 4. Perbandingan cepat antar chamber

| Aspek | Chamber 1 | Chamber 2 | Chamber 3 |
|---|---|---|---|
| Nilai yang dijanjikan | Produksi dan efisiensi | Keandalan dan keselamatan | Emisi lebih rendah |
| Jenis data dominan | Well log, data real-time drilling, data produksi | Sensor time series, citra, catatan maintenance | Citra satelit atau udara, sensor, parameter operasi |
| Kedekatan dengan kurikulum teknik perminyakan | Paling dekat | Sedang | Paling jauh |
| Kedekatan dengan domain invitation letter | Reservoir & Production, Subsurface, Drilling & Geomechanics | Asset Performance Analytics | Tidak disebut langsung |

Baris terakhir penting untuk membaca arah case final. Empat domain di invitation letter (hal. 110) hampir semuanya jatuh ke Chamber 1 dan Chamber 2.

## 5. Hubungan bagian abstrak dengan penilaian

| Bagian template | Batas kata | Yang diminta | Kriteria yang disentuh |
|---|---|---|---|
| Problem Identification, Objectives, and Scope | 50–100 | Masalah spesifik, tujuan solusi ML, lingkup perbaikan | Relevance |
| Current Workflow & Proposed ML Approach | 100–200 | Workflow konvensional petroleum engineering atau geoscience dan batasannya; solusi usulan, data dan sumbernya, langkah pemrosesan, metode ML | Comprehensiveness |
| Expected Results and Preliminary Findings | 75–200 | Keluaran (prediksi, insight, rekomendasi), perbaikan kinerja, cara penerapan di lapangan, temuan awal bila ada | Relevance, comprehensiveness |
| Innovation and Impact | 50–100 | Kebaruan dan dampak pada efisiensi, keselamatan, biaya, atau emisi | Innovation |
| Appendix (opsional) | tidak dibatasi | Diagram workflow, deskripsi data, ilustrasi metode, hasil awal, perhitungan | Mendukung semua |
| References | tidak dibatasi | APA, dengan tautan atau DOI terutama untuk dataset | Delivery |

Total teks utama hanya 275 sampai 600 kata. Conciseness adalah salah satu unsur Content (80%), jadi setiap kalimat harus membawa informasi.

## 6. Yang tersirat dari case

Semua butir di bawah adalah tafsir penyusun.

1. **Template memaksa perbandingan dengan metode konvensional.** Bagian kedua meminta workflow konvensional beserta batasannya sebelum solusi ML. Tim harus menguasai metode klasik di masalah yang dipilih, misalnya Archie dan crossplot untuk petrofisika, Arps untuk decline, atau LDAR untuk metana.
2. **Sumber data harus nyata dan bisa dikutip.** Template meminta "the data to be used and its sources" dan daftar pustaka meminta tautan atau DOI untuk dataset. Ide tanpa data publik yang jelas akan lemah.
3. **Temuan awal menjadi pembeda.** Template menulis "If available, include any preliminary findings or model results". Tim yang sudah menjalankan model dasar pada data publik akan terlihat lebih siap.
4. **Penerapan di lapangan diminta secara eksplisit.** Bagian ketiga meminta "how the solution can be applied in oilfield operations". Perlu ada gambaran pengguna, waktu pakai, dan keputusan yang didukung.
5. **Mitra case adalah perusahaan jasa dan teknologi.** Solusi yang bisa dibayangkan sebagai layanan atau modul dalam ekosistem digital SLB lebih mudah dinilai relevan. Rincian ada di folder [01_mitra_SLB](../01_mitra_SLB/).
6. **Abstrak adalah proposal, final adalah produk.** Ide abstrak sebaiknya bisa didemokan sebagai alur end-to-end dengan dashboard, karena itu bentuk yang dinilai di final.
