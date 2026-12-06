# Evaluasi 132 kombinasi Chamber 2 dan Chamber 3 IPFEST 2027

**Rekomendasi penyisihan: C2-12 × C3-08, yaitu mendeteksi indikasi pelepasan metana dari video kamera inframerah dan memprioritaskan temuan untuk verifikasi LDAR berdasarkan estimasi kelas laju.** Daftarkan di **Chamber 3**. Bagian Chamber 2 membantu menandai kejadian yang perlu perhatian, sementara tujuan utamanya memilih temuan emisi yang harus diverifikasi dengan waktu review terbatas. Skornya **83,75/100** dan berada di peringkat pertama pada **4 dari 5 skenario bobot**.

**Jika ada akses data operator, dua alternatif pantas dibandingkan lagi.** C2-12 × C3-05 lebih menarik bila tersedia jejak alert satelit sampai hasil survei. C2-09 × C3-03 memiliki hubungan proses yang kuat bila tersedia histori sensor kompresor, waktu trip, dan aliran flare yang serempak.

## Cakupan dan apa yang diuji

Semua **12 × 11 = 132 pasangan unik** dari dua file lanskap mendapat satu rancangan gabungan, satu kelebihan, satu kondisi pembatas, dan skor lima kriteria. Saya menghitung ulang seluruh ranking pada lima skenario bobot. Setiap pasangan diperlakukan sebagai percobaan kelayakan konsep. **Tidak ada model yang dilatih, evaluasi prototipe pada arsip video, atau validasi lapangan dalam studi ini.** Dokumen dan repositori primer diperiksa untuk menilai klaim teknis kandidat teratas. Arsip data mentah belum diaudit. Folder proyek tidak memuat data tabular atau video yang dapat dipakai menjalankan seluruh eksperimen, dan percobaan akses berkas mentah GitHub dari shell gagal pada resolusi nama.

Booklet mewajibkan tim **memilih satu chamber** untuk abstrak. Komponen dari chamber lain bisa memperkuat alur kerja. Fokus chamber ditentukan oleh keputusan dan hasil yang diuji. Penggabungan yang tinggal mengulang dua nama untuk satu model diberi penalti pada pembeda. Penggabungan yang memerlukan dua data tanpa padanan aset dan waktu diberi penalti pada kesiapan data.

Sumber dasar: [Peta case dan rujukan booklet penyisihan](../KB_IPFEST2027_Hackathon/00_lomba_dan_case/02_peta_case_dan_chamber.md), [12 kandidat Chamber 2](../KB_IPFEST2027_Hackathon/03_chamber2_asset_integrity/01_lanskap_teknis_dan_kandidat_masalah.md#10-kandidat-problem-framing-12-kandidat-diurutkan-dari-paling-layak-untuk-mahasiswa-s1-sekitar-enam-minggu-data-publik), [11 kandidat Chamber 3](../KB_IPFEST2027_Hackathon/04_chamber3_low_carbon/01_lanskap_teknis_dan_kandidat_masalah.md), [katalog data Chamber 2](../KB_IPFEST2027_Hackathon/03_chamber2_asset_integrity/02_katalog_dataset.md), dan [katalog data Chamber 3](../KB_IPFEST2027_Hackathon/04_chamber3_low_carbon/02_katalog_dataset.md).

## Rubrik dan cara membaca skor

| Kriteria | Bobot | Apa yang dinilai |
|---|---:|---|
| **I · Integrasi** | 25% | Apakah kedua ide punya hubungan mekanistik atau alur kerja yang mengarah ke satu keputusan? |
| **D · Data** | 25% | Apakah data observasi, label, unit, dan pasangan aset/waktu yang diperlukan dapat diperoleh? |
| **V · Validasi** | 25% | Apakah ada baseline, acuan hasil, metrik, dan pemisahan uji yang bisa menjawab klaim utama? |
| **B · Pembeda** | 15% | Apakah gabungan memberi kontribusi yang dapat diuji terhadap praktik atau proyek terdekat? |
| **M · Manfaat** | 10% | Apakah keluaran mengubah tindakan operasional, keselamatan, atau prioritas penanganan emisi? |

Skala tiap kriteria **0–4**. **0** berarti dasar penilaian tidak ditemukan, **1** berarti hubungan lemah, **2** berarti hanya sebagian didukung atau memerlukan prasyarat besar, **3** berarti cukup kuat untuk lingkup terbatas, dan **4** berarti kuat serta tersedia cara untuk mengujinya dalam lingkup yang diusulkan. Untuk **D**, skor 2 lazim pada sumber terpisah tanpa padanan yang dibutuhkan. Skor 3 berarti ada jalur masuk akal ke satu dataset atau satu kanal uji, dengan audit berkas atau label masih diperlukan.

**Skor = Σ (nilai kriteria ÷ 4 × bobot).** Seri dipecahkan dengan D, lalu V, lalu I, lalu urutan ID. Pasangan dengan nilai sama dan profil sama tetap setara secara substantif. Desimal berasal dari aritmetika bobot. Bobot, penilaian ordinal, dan batas lingkup adalah pilihan analisis, sedangkan ranking bukan rubrik resmi panitia.

## Kandidat teratas

| Peringkat | Pasangan | Skor | Percobaan yang diusulkan | Batas paling penting |
|---|---|---:|---|---|
| 1 | C2-12 × C3-08 | 83,75 | Deteksi pelepasan dari video OGI lalu urutkan temuan berdasarkan kelas laju. | Model video sudah ada, label ukuran harus diaudit, kelas laju bukan emisi terhindar. |
| 2 | C2-12 × C3-05 | 77,5 | Gunakan histori plume untuk prioritas survei, lalu OGI untuk pemeriksaan lokal. | Perlu pasangan alert–kunjungan, observasi negatif, dan hasil konfirmasi. |
| 3 | C2-12 × C3-09 | 77,5 | Gabungkan bukti visual OGI dengan sensor tetap untuk konfirmasi dan estimasi. | Fusi memerlukan pengamatan serempak, sumber publik terpisah tidak cukup. |
| 4 | C2-09 × C3-03 | 73,75 | Satukan prediksi trip kompresor dan penilaian risiko flaring nonrutin. | Belum ada data sensor, waktu trip, dan aliran flare berpasangan. |
| 5 | C2-08 × C3-09 | 71,25 | Deteksi anomali pipa lalu konfirmasi dan taksir laju dari sensor metana. | Data tekanan dan metana yang sinkron belum ditemukan untuk pipa sasaran. |
| 6 | C2-03 × C3-08 | 68,75 | Gabungkan foto RGB korosi dan OGI di komponen yang sama. | Butuh pasangan RGB–OGI dan ID komponen serta label independen. |
| 7 | C2-08 × C3-05 | 68,75 | Gunakan alarm tekanan atau akustik untuk memprioritaskan survei metana. | Butuh data sinyal, posisi pipa, konfirmasi LDAR, dan cakupan kunjungan. |
| 8 | C2-08 × C3-08 | 68,75 | Gunakan alarm tekanan atau akustik untuk memicu konfirmasi OGI. | Kedua sensor harus merekam kejadian sama, sensitivitas OGI dipengaruhi kondisi. |

### 1. C2-12 × C3-08 — Deteksi video OGI dan prioritas verifikasi kebocoran

**Rancangan.** Kamera *optical gas imaging* (OGI) merekam beberapa klip. Satu model menghasilkan probabilitas indikasi kebocoran per klip dan kelas laju pelepasan untuk klip yang layak dinilai. Sistem mengurutkan klip untuk pemeriksaan manusia dengan kuota tetap. Klip berkeyakinan rendah atau kondisi visual buruk masuk review manual. Ini integrasi dalam satu modalitas. C2-12 menyumbang langkah deteksi, C3-08 menyumbang klasifikasi ukuran sebagai masukan keputusan. Tidak perlu dua model terpisah.

**Bukti.** GasVid merekam pelepasan terkontrol dengan laju referensi. VideoGasNet sudah mengerjakan deteksi dan klasifikasi ukuran dari data tersebut. Karena itu, kontribusi yang masuk akal untuk lomba adalah **menguji urutan review ketika waktu operator terbatas**, termasuk biaya alarm palsu dan efek perubahan jarak atau kondisi pengambilan, bukan mengklaim deteksi atau klasifikasi sebagai penemuan baru. Akses video GasVid dan ketentuan pakainya belum ditutup. Katalog EPA yang diperiksa memberi hasil uji operator dalam XLSX. Itu dapat memberi konteks pembanding manusia, tetapi halaman tersebut tidak menunjukkan arsip video berlabel yang bisa langsung digunakan untuk melatih model. [Paper GasVid](https://ngi.stanford.edu/sites/ngi/files/media/file/1-s2.0-s030626191931685x-main.pdf#page=3) · [VideoGasNet](https://eao.stanford.edu/publications/journal-articles/videogasnet-deep-learning-natural-gas-methane-leak-classification) · [Katalog EPA OGI](https://catalog.data.gov/dataset/ogi-perfromance-study-dataset)

**Uji penentu.** Kelompokkan klip menurut rekaman atau kejadian pelepasan dan tahan kelompok lengkap untuk uji. Bandingkan tiga kebijakan pada kuota review sama, yaitu urutan acak, urutan probabilitas kebocoran, dan urutan skor gabungan probabilitas dan kelas laju. Laporkan recall kejadian laju tinggi pada top-k, proporsi review yang sia-sia, dan hasil menurut kondisi pencitraan jika metadatanya ada. Gunakan laju meter sebagai ground truth kelas. Laju pelepasan dan durasi adalah besaran yang berbeda. Ranking yang menang belum membuktikan penurunan emisi atau keberhasilan perbaikan.

**Keputusan lanjut.** Pastikan akses video, izin pakai, laju referensi, dan jumlah kejadian independen per kelas sebelum mengunci judul. Jika hanya tersedia label ada/tidak ada kebocoran, klaim harus dipersempit menjadi prioritas konfirmasi indikasi. Jangan menjadikan sinyal prototipe ini satu-satunya input alarm keselamatan atau mengesampingkan temuan yang wajib ditindaklanjuti.

**Cadangan untuk prototipe terbatas.** Dataset eksperimen *controlled methane release* Gasformer memiliki video OGI dan kelas laju terkontrol. Sumber ini berbeda dari GasVid dan konteks risetnya berbeda dari fasilitas migas. Ia bisa dipakai untuk menguji alur klasifikasi dan ranking pada kondisi terkontrol setelah audit izin serta kelompok rekaman, lalu kebutuhan validasi migas tetap dinilai tersendiri. [Paper Gasformer dan distribusi kelas](https://openaccess.thecvf.com/content/CVPR2024W/Vision4Ag/papers/Sarker_Gasformer_A_Transformer-based_Architecture_for_Segmenting_Methane_Emissions_from_Livestock_in_Optical_Gas_Imaging_CVPRW_2024_paper.pdf#page=4) · [Repositori penulis](https://github.com/toqitahamid/Gasformer)

### Uji logika ranking pada contoh sintetis

Saya menjalankan simulasi aritmetika kecil untuk memeriksa apakah aturan ranking dan metrik kuota merespons perubahan kelas secara masuk akal. Delapan klip A–H diberi probabilitas dan kelas sintetis. Laju referensi sintetisnya masing-masing 3, 18, 31, 28, 0, 24, 13, 0 satuan per jam. Definisi laju tinggi untuk ilustrasi ini adalah ≥20. Skor gabungan menggunakan bobot kelas rendah/sedang/tinggi sebesar 1/2/3. Skenario kelas terbalik menggunakan 3/2/1 untuk memperlihatkan dampak kesalahan pemetaan kelas.

| Kebijakan | Kuota | Klip dipilih | Kasus laju tinggi tercakup | Review tanpa pelepasan |
|---|---:|---|---:|---:|
| Probabilitas saja | 2 | A, B | 0/3 | 0 |
| Probabilitas saja | 3 | A, B, C | 1/3 | 0 |
| Probabilitas × kelas | 2 | C, D | 2/3 | 0 |
| Probabilitas × kelas | 3 | C, D, B | 2/3 | 0 |
| Probabilitas × kelas terbalik | 2 | A, E | 0/3 | 1 |
| Probabilitas × kelas terbalik | 3 | A, E, B | 0/3 | 1 |

Skor gabungan memperbaiki cakupan dalam contoh yang disusun ini. Saat urutan kelas terbalik, performa turun dan review tanpa pelepasan masuk daftar. Bahkan pada pemetaan kelas yang benar, klip F luput karena model contoh memberi kelas rendah pada laju referensi yang tinggi. Simulasi ini memeriksa logika dan menunjukkan mode gagal. Hasilnya tidak mengukur kinerja model atau menunjukkan peluang berhasil di lapangan.

### 2. C2-12 × C3-05 — Prioritas satelit dan konfirmasi lapangan OGI

**Rancangan.** Prioritaskan fasilitas dengan histori pengamatan plume, lalu gunakan OGI untuk memeriksa komponen di lokasi terpilih. Baseline berupa jadwal inspeksi biasa atau ranking berdasarkan pengamatan terbaru. Pada jumlah kunjungan yang sama, ukur proporsi kunjungan yang menghasilkan sumber terkonfirmasi. Jadikan laju yang dikonfirmasi atau estimasi massa sebagai metrik tambahan hanya jika tersedia pengukuran dan durasi yang relevan.

**Kelebihan dan batas.** Setiap modalitas punya peran. Satelit menentukan lokasi calon kunjungan, OGI membantu menemukan komponen. MARS sudah mengirim pemberitahuan lokasi dan mengelola umpan balik. Nilai tambah proposal harus datang dari evaluasi penjadwalan kunjungan dan hasil konfirmasi, bukan dari peta alert. Data plume publik dan studi Badak LNG mendukung konteks, tetapi belum membentuk dataset pasangan alert–kunjungan–hasil. Lokasi yang jarang teramati dan lokasi yang disurvei dengan hasil negatif harus dibedakan. Ini menjadi pilihan pertama saat bobot pembeda dan manfaat dinaikkan, namun kesiapan data lapangannya tetap bersyarat. [UNEP MARS](https://methanedata.unep.org/methane-alert-response-system) · [Kamus data plume MARS](https://methanedata.unep.org/dict-mars-plumes) · [Studi lapangan Badak LNG](https://www.worldbank.org/en/news/feature/2026/06/02/where-the-gas-went-fixing-leaks-to-boost-savings-and-energy-security-in-indonesia)

### 3. C2-12 × C3-09 — Verifikasi dengan video dan sensor metana tetap

**Rancangan.** Gunakan sensor tetap untuk memberi indikasi kejadian dan estimasi durasi. Gunakan video OGI untuk membantu pemeriksaan lokasi dugaan sumber. Uji tiga konfigurasi, sensor saja, OGI saja, dan gabungan, pada pelepasan dengan referensi meter. Bandingkan ketepatan deteksi, kesalahan durasi atau laju sesuai model, dan tingkat kasus yang gagal dicocokkan.

**Kelebihan dan batas.** Dua modalitas saling melengkapi secara fisik. Repositori riset *continuous monitoring* menyediakan jalur ke analisis pelepasan terkontrol, termasuk rekaman sensor dan referensi laju/durasi. Studi OGI tersedia secara terpisah. Kesamaan lokasi riset tidak membuktikan kesamaan kampanye atau waktu. Saya belum menemukan paket serempak yang cukup untuk uji fusi ini. [Dataset METEC](https://metec.colostate.edu/curated-dataset/) · [Repositori CMS-durations](https://github.com/wsdaniels/CMS-durations) · [Studi QOGI terkontrol](https://www.mdpi.com/1424-8220/24/13/4044)

### 4. C2-09 × C3-03 — Prediksi trip kompresor dan penilaian risiko flaring

**Rancangan.** Gunakan histori sensor kompresor untuk memperkirakan risiko trip. Hubungkan prediksi dengan pembacaan meter flare dan konfigurasi fasilitas. Bandingkan terhadap alarm konvensional pada periode uji yang ditahan. Laporkan sensitivitas pada tingkat alarm palsu tertentu, waktu peringatan, dan galat prediksi volume flare. Pengaruh tindakan operator pada emisi membutuhkan data intervensi atau evaluasi skenario yang asumsi-asumsinya disebut eksplisit.

**Kelebihan dan batas.** Jalurnya kuat secara operasional, tetapi prediksi kejadian yang dapat memicu flaring sudah dikerjakan, termasuk dalam studi yang diringkas SPE dan solusi prakiraan SLB. Margin pembeda ada pada kalibrasi risiko, keterbatasan respons operator, dan pengukuran flare yang sesuai. Bila hanya ada label trip, yang teruji baru peringatan trip. Contoh kompresor kereta atau data 3W tidak menyediakan bukti pengurangan flaring di fasilitas migas. [SPE/JPT](https://jpt.spe.org/integrated-machine-learning-and-big-data-analytics-helps-prevent-events-that-could-lead-to-flaring) · [Studi kasus SLB](https://www.slb.com/resource-library/case-study-with-navigation/di/wells-optimized-gas-flaring-minimize-all-in-just-six-seconds)

## Uji sensitivitas ranking

| Skenario | Bobot I/D/V/B/M | Pemenang | Peringkat C2-12 × C3-08 |
|---|---|---|---:|
| Utama | 25 / 25 / 25 / 15 / 10 | C2-12 × C3-08 (83,75) | 1 |
| Data lebih berat | 20 / 40 / 20 / 10 / 10 | C2-12 × C3-08 (82,5) | 1 |
| Integrasi dan dampak lebih berat | 35 / 15 / 20 / 10 / 20 | C2-12 × C3-08 (86,25) | 1 |
| Pembeda dan dampak lebih berat | 20 / 15 / 15 / 30 / 20 | C2-12 × C3-05 (81,25) | 3 |
| Validasi lebih berat | 20 / 20 / 40 / 10 / 10 | C2-12 × C3-08 (87,5) | 1 |

**Interpretasi.** Kandidat OGI satu modalitas bertahan saat data, integrasi, atau validasi diberi bobot lebih besar. Ketika bobot kebaruan dan dampak dinaikkan, kombinasi satelit → survei OGI menang. Empat dari lima adalah hasil skenario yang dipilih, bukan peluang menang lomba. Variasi bobot menguji sensitivitas terhadap preferensi penilaian, sementara skor kriteria tetap merupakan pertimbangan analitis.

**Implikasi untuk ide yang sudah kita bahas.** Korosi visual paling masuk akal digabungkan dengan OGI pada komponen yang sama (**C2-03 × C3-08**), tetapi perlu dataset RGB–OGI berpasangan untuk menguji manfaat gabungannya. Estimasi flare tahunan Indonesia tetap layak sebagai ide tunggal. Memasukkan histori gangguan menit/jam dari Chamber 2 ke volume tahunan tanpa padanan aset dan periode justru melemahkan klaim gabungan. [Data VIIRS tahunan per lokasi](https://zenodo.org/records/23091822)

## Daftar ID

| ID Chamber 2 | Masalah | ID Chamber 3 | Masalah |
|---|---|---|---|
| C2-01 | Alarm dini gangguan sumur (3W) | C3-01 | Prioritas flare tahunan Indonesia |
| C2-02 | APD dan zona bahaya | C3-02 | Intensitas karbon dan OPGEE |
| C2-03 | Korosi visual dan prioritas inspeksi | C3-03 | Trip kompresor menuju flaring |
| C2-04 | Risiko insiden pipa | C3-04 | Prakiraan flaring/venting bulanan |
| C2-05 | Tekanan pecah pipa terkorosi | C3-05 | Prioritas survei pemancar metana besar |
| C2-06 | NLP laporan insiden HSE | C3-06 | Deteksi plume Sentinel-2 |
| C2-07 | Diagnosis rod pump | C3-07 | Segmentasi plume hiperspektral |
| C2-08 | Deteksi kebocoran pipa (tekanan/akustik) | C3-08 | Klasifikasi ukuran kebocoran dengan video OGI |
| C2-09 | Anomali kompresor/pompa | C3-09 | Sensor metana tetap: lokasi/laju |
| C2-10 | Kegagalan ESP | C3-10 | Rekonsiliasi laporan dan observasi (MRV) |
| C2-11 | Deteksi dini well kick | C3-11 | Klasifikasi status flare dari video |
| C2-12 | Deteksi pelepasan gas dengan OGI | — | — |

## Matriks percobaan konseptual lengkap

Setiap tabel menyapu **11 opsi Chamber 3** untuk satu ide Chamber 2. `I/D/V/B/M` adalah nilai masing-masing kriteria pada skala 0–4. Kolom peringkat berlaku lintas keseluruhan 132 pasangan.

### C2-01 · Alarm dini gangguan sumur (3W)

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 103 / 31,25 | 1/1/2/1/1 | Kaitkan alarm sumur dengan histori flare tahunan. | Membantu memilih lokasi studi awal. | Identitas sumur dan flare serta skala waktu tidak cocok. |
| 02 | 57 / 50 | 2/2/2/2/2 | Masukkan kehilangan produksi saat gangguan ke skenario intensitas karbon. | Mengukur efek penurunan denominator produksi. | 3W tidak memberi emisi dan produksi yang lengkap untuk OPGEE. |
| 03 | 56 / 53,75 | 2/1/3/3/2 | Uji urutan gangguan sumur lalu gangguan fasilitas dan flaring. | Memberi waktu respons bila rantai kejadian terbukti. | 3W tidak memuat trip kompresor dan aliran flare pasangannya. |
| 04 | 58 / 50 | 2/2/2/2/2 | Agregasikan jumlah gangguan sumur untuk prediksi flaring bulanan. | Membedakan bulan operasi stabil dan terganggu. | Butuh label gangguan serta volume bulanan pada aset yang sama. |
| 05 | 59 / 50 | 2/2/2/2/2 | Gunakan riwayat gangguan untuk menjadwalkan survei metana sumur. | Menghubungkan gejala operasi dan alokasi inspeksi. | Anomali sumur belum menjadi label kebocoran. |
| 06 | 104 / 31,25 | 1/1/2/1/1 | Pakai alarm sumur untuk menyaring kandidat plume Sentinel-2. | Memberi konteks waktu dan lokasi. | Waktu lintasan satelit jarang berimpit dengan alarm. |
| 07 | 105 / 31,25 | 1/1/2/1/1 | Cocokkan gangguan sumur dengan plume hiperspektral. | Bisa menambah bukti independen bila observasi berimpit. | Butuh kejadian sinkron dan atribusi sumber. |
| 08 | 45 / 56,25 | 2/2/3/2/2 | Arahkan operator membawa kamera gas setelah alarm sumur. | Menguji apakah alarm berguna sebagai pemicu survei. | Gangguan sumur bisa terjadi tanpa pelepasan metana. |
| 09 | 14 / 66,25 | 3/2/3/3/2 | Cocokkan alarm sumur dengan sensor metana di wellpad. | Membedakan gangguan proses dan indikasi emisi. | Dataset 3W dan sensor metana perlu aset serta jam yang sama. |
| 10 | 102 / 35 | 1/1/2/2/1 | Tinjau selisih inventori saat periode gangguan sumur. | Memberi konteks untuk audit. | Laporan emisi dan riwayat gangguan tidak bisa dipasangkan. |
| 11 | 106 / 31,25 | 1/1/2/1/1 | Periksa apakah flare padam saat sumur mengalami gangguan. | Memunculkan hipotesis bagi operator. | Status flare berlabel dan kaitan sumur–flare belum tersedia. |

### C2-02 · APD dan zona bahaya

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 125 / 18,75 | 1/0/1/1/1 | Gabungkan inspeksi APD dengan peta flare. | Memberi tampilan HSE dan lingkungan. | Dua produk berdampingan tanpa keputusan atau model bersama. |
| 02 | 126 / 18,75 | 1/0/1/1/1 | Tambahkan indikator APD pada skenario intensitas karbon. | Menggabungkan pelaporan ESG. | Indikator APD tidak menjelaskan intensitas per barel. |
| 03 | 77 / 43,75 | 2/1/2/2/2 | Gunakan status zona dan APD saat tim merespons risiko trip. | Membantu mengatur respons petugas. | Kamera manusia tidak memberi bukti trip atau flaring. |
| 04 | 127 / 18,75 | 1/0/1/1/1 | Bandingkan pelanggaran APD dengan flare bulanan. | Bisa memicu audit jika log kerja tersedia. | Korelasi rentan perancu dan unit observasi berbeda. |
| 05 | 78 / 43,75 | 2/1/2/2/2 | Masukkan batas akses zona ke jadwal survei metana. | Jadwal mempertimbangkan petugas dan akses. | Butuh peta zona dan kondisi inspeksi per fasilitas. |
| 06 | 128 / 18,75 | 1/0/1/1/1 | Gabungkan CCTV APD dan Sentinel-2 untuk pemantauan umum. | Memperluas cakupan visual. | Objek, pengguna, dan resolusi tidak menyatu. |
| 07 | 129 / 18,75 | 1/0/1/1/1 | Pasangkan APD dengan segmentasi plume hiperspektral. | Keduanya bisa divisualisasikan. | Tidak ada mekanisme atau keputusan terintegrasi yang jelas. |
| 08 | 15 / 66,25 | 3/2/3/3/2 | Tampilkan temuan OGI beserta konteks zona kerja dari kamera. | Membantu verifikasi dari area yang sesuai prosedur. | Dua kamera harus terkalibrasi dan sinkron. |
| 09 | 46 / 56,25 | 2/2/3/2/2 | Gabungkan alarm metana tetap dengan pemantauan okupansi zona. | Mendukung eskalasi ketika area sedang ditempati. | Butuh peta sensor, okupansi, dan prosedur yang cocok. |
| 10 | 130 / 18,75 | 1/0/1/1/1 | Cocokkan data APD dengan inventori emisi. | Memberi konteks HSE di laporan gabungan. | Kehadiran pekerja tidak menjelaskan selisih emisi. |
| 11 | 79 / 43,75 | 2/1/2/2/2 | Tampilkan zona akses ketika kamera mengindikasikan status flare abnormal. | Memperjelas batas kerja dalam respons. | Perlu dua feed yang sinkron dan label status flare. |

### C2-03 · Korosi visual dan prioritas inspeksi

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 80 / 43,75 | 2/1/2/2/2 | Gunakan histori flare sebagai konteks penjadwalan foto korosi. | Menyatukan kunjungan inspeksi tingkat fasilitas. | Volume flare tidak mengukur laju korosi atau lokasi cacat. |
| 02 | 81 / 43,75 | 2/1/2/2/2 | Masukkan temuan kondisi aset ke skenario pemeliharaan dan intensitas karbon. | Membantu menguji skenario perbaikan. | Emisi akibat tindakan pemeliharaan perlu data terpisah. |
| 03 | 82 / 43,75 | 2/1/2/2/2 | Kaitkan kondisi visual kompresor dengan risiko trip dan flaring. | Mendorong pemeriksaan aset lebih awal. | Korosi luar tidak menunjukkan jenis kegagalan penyebab trip. |
| 04 | 107 / 31,25 | 1/1/2/1/1 | Agregasikan hasil foto korosi dan histori flaring bulanan. | Memungkinkan kajian hubungan tingkat fasilitas. | Mekanisme dan pasangan lintas fasilitas belum tersedia. |
| 05 | 16 / 66,25 | 3/2/3/3/2 | Gunakan indikasi visual korosi untuk memprioritaskan konfirmasi metana. | Memberi satu antrean inspeksi lintas tim. | Perlu foto dan hasil LDAR per komponen serta kontrol bias. |
| 06 | 83 / 43,75 | 2/1/2/2/2 | Gunakan peta plume Sentinel-2 untuk mengarahkan inspeksi foto. | Mengkonsentrasikan kunjungan ke area berindikasi emisi. | Satelit tingkat lokasi tidak mengidentifikasi komponen terkorosi. |
| 07 | 84 / 43,75 | 2/1/2/2/2 | Arahkan survei foto dari plume hiperspektral. | Bisa menghemat kunjungan yang tidak terarah. | Butuh pencocokan lokasi dan verifikasi penyebab. |
| 08 | 6 / 68,75 | 3/2/3/3/3 | Gabungkan foto RGB korosi dan OGI di komponen yang sama. | Membedakan indikasi permukaan dan indikasi gas dalam satu kunjungan. | Butuh pasangan RGB–OGI dan ID komponen serta label independen. |
| 09 | 17 / 66,25 | 3/2/3/3/2 | Gunakan foto korosi untuk menilai kandidat sumber dari sensor metana. | Membantu mempersempit pemeriksaan di sekitar sensor. | Lokasi sumber dari sensor dan label komponen harus cocok. |
| 10 | 85 / 43,75 | 2/1/2/2/2 | Sertakan temuan korosi saat mengaudit selisih emisi. | Menambahkan jejak inspeksi fisik. | Korosi visual tidak menjelaskan selisih inventori tanpa pengukuran gas. |
| 11 | 60 / 50 | 2/2/2/2/2 | Inspeksi kondisi fisik flare dan bandingkan dengan status video. | Mendukung rencana pemeriksaan flare stack. | Butuh riwayat citra flare dan inspeksi aset yang sesuai. |

### C2-04 · Risiko insiden pipa

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 86 / 43,75 | 2/1/2/2/2 | Gabungkan statistik insiden pipa dan peringkat lokasi flare. | Menunjukkan area untuk kajian lintas aset. | Pipa insiden dan flare umumnya bukan unit yang sama. |
| 02 | 47 / 56,25 | 2/2/3/2/2 | Simulasikan emisi dan intensitas produksi akibat skenario insiden pipa. | Mendukung perbandingan konsekuensi. | File insiden saja tidak mendukung peluang kejadian atau input produksi. |
| 03 | 87 / 43,75 | 2/1/2/2/2 | Gunakan laporan insiden sebagai konteks gangguan pasokan ke kompresor. | Menambah konteks penyebab eksternal. | Butuh catatan jaringan gas dan hubungan kejadian berwaktu. |
| 04 | 61 / 50 | 2/2/2/2/2 | Uji pola flaring bulanan setelah insiden jaringan. | Menjelaskan perubahan pasokan yang tercatat. | Atribusi memerlukan pemetaan jaringan dan data fasilitas. |
| 05 | 18 / 66,25 | 3/2/3/3/2 | Prioritaskan LDAR segmen pipa dengan riwayat insiden dan bukti plume. | Menggabungkan konsekuensi aset dan potensi emisi. | Butuh populasi segmen dan cakupan survei untuk menilai risiko. |
| 06 | 48 / 56,25 | 2/2/3/2/2 | Gunakan histori insiden untuk menyaring plume satelit dekat pipa. | Mempersempit kandidat atribusi. | Kedekatan geografis bukan bukti asal plume. |
| 07 | 49 / 56,25 | 2/2/3/2/2 | Gabungkan insiden pipa dengan plume hiperspektral. | Memberi konteks saat atribusi sumber. | Aset, waktu, dan resolusi harus selaras. |
| 08 | 19 / 66,25 | 3/2/3/3/2 | Urutkan segmen untuk OGI berdasarkan insiden dan konsekuensi. | Membantu alokasi survei lapangan. | Perlu segmen pembanding serta hasil OGI positif dan negatif. |
| 09 | 20 / 66,25 | 3/2/3/3/2 | Tempatkan sensor tetap di segmen menurut risiko, lalu kuantifikasi pelepasan. | Membuat penempatan sensor bisa dievaluasi. | Katalog insiden tidak cukup untuk risiko absolut. |
| 10 | 38 / 62,5 | 3/2/3/2/2 | Cocokkan pelepasan yang dilaporkan pada insiden dengan observasi. | Bisa menguji kelengkapan pelaporan per kejadian. | Waktu, polutan, unit, dan cakupan deteksi perlu sama. |
| 11 | 108 / 31,25 | 1/1/2/1/1 | Gunakan insiden pipa untuk memberi konteks status flare. | Membantu investigasi bila ada koneksi pasokan. | Video tidak memuat peta jaringan maupun penyebab insiden. |

### C2-05 · Tekanan pecah pipa terkorosi

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 109 / 31,25 | 1/1/2/1/1 | Sandingkan tekanan pecah pipa dan histori lokasi flare. | Merangkum dua kebutuhan review. | Tidak ada jalur data langsung dari kekuatan pipa ke volume flare tahunan. |
| 02 | 44 / 60 | 3/1/3/3/2 | Masukkan skenario pelepasan setelah kegagalan pipa ke model intensitas karbon. | Menjelaskan konsekuensi struktural dan emisi. | Tekanan pecah tidak menentukan ukuran bukaan atau durasi pelepasan. |
| 03 | 88 / 43,75 | 2/1/2/2/2 | Kaitkan risiko pipa suplai dengan skenario trip kompresor dan flare. | Berguna untuk analisis kontinuitas suplai. | Perlu peta koneksi pipa–kompresor dan model respons fasilitas. |
| 04 | 110 / 31,25 | 1/1/2/1/1 | Gabungkan tekanan pecah dengan flaring bulanan fasilitas. | Memberi konteks pemeliharaan. | Sinyal struktural dan volume flare tidak dapat diatribusikan langsung. |
| 05 | 21 / 66,25 | 3/2/3/3/2 | Prioritaskan inspeksi pipa memakai margin integritas dan potensi metana. | Menjaga dua dimensi risiko pada satu daftar. | Tekanan pecah tidak membuktikan kebocoran. Perlu ID segmen dan hasil survei. |
| 06 | 89 / 43,75 | 2/1/2/2/2 | Gunakan margin integritas saat memeriksa plume Sentinel-2 dekat pipa. | Bisa memandu verifikasi segmen. | Resolusi plume dan sumber pipa tidak selalu sebanding. |
| 07 | 90 / 43,75 | 2/1/2/2/2 | Gabungkan margin integritas dengan plume hiperspektral. | Menguatkan prioritas investigasi saat lokasi cocok. | Butuh atribusi dan data integritas aset yang cocok. |
| 08 | 22 / 66,25 | 3/2/3/3/2 | Gunakan OGI untuk konfirmasi emisi pada pipa berindikasi kerusakan. | Memisahkan inspeksi struktural dan jejak gas. | OGI tidak mengukur ketebalan, dan uji pecah berbeda dari label kebocoran. |
| 09 | 23 / 66,25 | 3/2/3/3/2 | Gabungkan margin struktural dan estimasi laju metana dari sensor. | Mendukung perbandingan urgensi inspeksi. | Perlu pemetaan sensor–segmen dan data risiko yang sepadan. |
| 10 | 62 / 50 | 2/2/2/2/2 | Audit volume pelepasan pada skenario kegagalan pipa. | Mengoreksi inventori bila kejadian terukur. | Model tekanan pecah belum memberi volume pelepasan aktual. |
| 11 | 131 / 18,75 | 1/0/1/1/1 | Gabungkan perkiraan tekanan pecah dengan klasifikasi video flare. | Tampilan inspeksi lintas aset. | Tidak ada masukan atau keputusan bersama yang jelas. |

### C2-06 · NLP laporan insiden HSE

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 50 / 56,25 | 2/2/3/2/2 | Kelompokkan catatan kejadian terkait flare lalu tinjau tren lokasi. | Membantu engineer mencari alasan untuk tren. | Narasi perlu tanggal dan ID aset, estimasi tahunan tidak menyelesaikan atribusi. |
| 02 | 91 / 43,75 | 2/1/2/2/2 | Ekstrak perubahan operasi dari laporan untuk skenario intensitas karbon. | Mengurangi kerja ekstraksi manual. | Narasi biasanya tidak memuat semua parameter OPGEE. |
| 03 | 24 / 66,25 | 3/2/3/3/2 | Ekstrak urutan trip dan flaring dari catatan insiden. | Mempercepat kurasi label kejadian. | Narasi publik jarang punya aliran flare dan waktu yang cukup presisi. |
| 04 | 51 / 56,25 | 2/2/3/2/2 | Gunakan kejadian terkode sebagai fitur prakiraan flare bulanan. | Memberi konteks bulan pemeliharaan dan gangguan. | Butuh laporan dan data bulanan operator yang dapat dipasangkan. |
| 05 | 25 / 66,25 | 3/2/3/3/2 | Prioritaskan inspeksi metana dengan riwayat narasi kebocoran. | Menambah bukti historis yang bisa ditinjau. | Bias pelaporan dan lokasi narasi tidak lengkap. |
| 06 | 52 / 56,25 | 2/2/3/2/2 | Gunakan narasi insiden untuk memverifikasi alert Sentinel-2. | Membantu investigasi setelah deteksi. | Laporan mungkin terlambat dan tidak membuktikan pasangan plume. |
| 07 | 53 / 56,25 | 2/2/3/2/2 | Cocokkan deskripsi kejadian dengan plume hiperspektral. | Memudahkan rekonstruksi insiden. | Butuh cakupan waktu dan koordinat yang kompatibel. |
| 08 | 26 / 66,25 | 3/2/3/3/2 | Gabungkan log temuan OGI dan NLP untuk menyusun tiket LDAR. | Merapikan tindak lanjut inspeksi. | Perlu padanan video–laporan dan label ahli untuk mengevaluasi ekstraksi. |
| 09 | 27 / 66,25 | 3/2/3/3/2 | Buat ringkasan alarm sensor, lalu ekstrak tindakan dari laporan teknisi. | Mengaitkan bukti kuantitatif dengan tindak lanjut. | Butuh rekaman sensor dan log teknisi yang sama. |
| 10 | 28 / 66,25 | 3/2/3/3/2 | Ekstrak laporan emisi lalu cocokkan dengan observasi independen. | Mengurangi kerja audit dokumen. | Kesalahan satuan, identitas aset, dan interval harus diperiksa. |
| 11 | 63 / 50 | 2/2/2/2/2 | Gunakan narasi untuk memberi label insiden pada video flare. | Bisa menghemat anotasi awal. | Narasi jarang menandai detik kejadian dan video berlabel terbatas. |

### C2-07 · Diagnosis rod pump

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 111 / 31,25 | 1/1/2/1/1 | Sandingkan diagnosis rod pump dengan histori flare lokasi. | Memberi konteks pada review aset. | Dynamometer card dan flare tahunan berbeda unit dan waktu. |
| 02 | 64 / 50 | 2/2/2/2/2 | Simulasikan dampak diagnosis pompa ke energi dan intensitas per barel. | Membandingkan kondisi operasi dan skenario pemeliharaan. | Perlu pengukuran daya, produksi, dan data kartu terbuka. |
| 03 | 112 / 31,25 | 1/1/2/1/1 | Gunakan indikasi rod pump sebelum analisis trip kompresor. | Membantu rekonstruksi gangguan jaringan bila relevan. | Rantai mekanisme dari pompa ke flare belum jelas. |
| 04 | 65 / 50 | 2/2/2/2/2 | Masukkan periode rod pump abnormal ke prakiraan flare bulanan. | Mengaitkan availability dengan histori produksi. | Butuh histori bulanan dan label kartu pada sumur yang sama. |
| 05 | 92 / 43,75 | 2/1/2/2/2 | Jadwalkan survei metana saat kunjungan diagnosis rod pump. | Berbagi kunjungan lapangan. | Abnormalitas pompa bukan indikator emisi dan data kartu terbatas. |
| 06 | 113 / 31,25 | 1/1/2/1/1 | Gunakan plume Sentinel-2 untuk mengarahkan kunjungan rod pump. | Memungkinkan inspeksi gabungan pada lokasi tertentu. | Plume tidak menjelaskan kondisi pompa. |
| 07 | 114 / 31,25 | 1/1/2/1/1 | Padukan plume hiperspektral dengan diagnosis rod pump. | Bisa memberi konteks lapangan. | Sumber dan status pompa tidak memiliki padanan data publik. |
| 08 | 66 / 50 | 2/2/2/2/2 | Rekam OGI ketika kru memeriksa rod pump. | Efisiensi kunjungan untuk kebutuhan berbeda. | Perlu label kartu dan video pada aset sama untuk menilai manfaat. |
| 09 | 67 / 50 | 2/2/2/2/2 | Kaitkan kondisi rod pump dengan rekaman metana wellpad. | Menguji apakah kondisi abnormal mendahului pelepasan. | Penyebab emisi dan data pasangan belum ada. |
| 10 | 115 / 31,25 | 1/1/2/1/1 | Gunakan catatan diagnosis pompa sebagai lampiran audit emisi. | Menambah konteks perawatan. | Kartu tidak memberi volume emisi. |
| 11 | 132 / 18,75 | 1/0/1/1/1 | Gabungkan diagnosis kartu dan status flare di dashboard. | Dua tampilan yang mudah dibayangkan. | Tidak ada hubungan teknis yang bisa diuji dari data kandidat. |

### C2-08 · Deteksi kebocoran pipa (tekanan/akustik)

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 93 / 43,75 | 2/1/2/2/2 | Cocokkan dugaan kebocoran pipa dengan histori flare sekitar. | Menambah konteks lokasi saat investigasi. | Flame di satelit tidak mengukur gas yang bocor. |
| 02 | 40 / 60 | 2/2/3/3/2 | Konversi kebocoran terkonfirmasi menjadi skenario intensitas emisi. | Menghubungkan keputusan perbaikan dengan emisi. | Sinyal deteksi belum memberi laju serta durasi aktual. |
| 03 | 68 / 50 | 2/2/2/2/2 | Gunakan anomali tekanan jalur gas sebagai indikator gangguan menuju flare. | Mendukung investigasi peristiwa jaringan. | Butuh aliran jaringan serta catatan flare yang sinkron. |
| 04 | 94 / 43,75 | 2/1/2/2/2 | Tambahkan hasil deteksi pipa ke model flare bulanan. | Menguji dampak gangguan pasokan terhadap agregat. | Kebocoran dan flaring bukan proses yang sama. |
| 05 | 7 / 68,75 | 3/2/3/3/3 | Gunakan alarm tekanan atau akustik untuk memprioritaskan survei metana. | Memakai sinyal cepat untuk membatasi area pencarian. | Butuh data sinyal, posisi pipa, konfirmasi LDAR, dan cakupan kunjungan. |
| 06 | 29 / 66,25 | 3/2/3/3/2 | Gabungkan alarm tekanan dengan plume Sentinel-2 saat ada lintasan. | Bukti dua sumber bisa membantu investigasi. | Satelit dapat lewat di luar periode kejadian dan kebocoran kecil bisa luput. |
| 07 | 30 / 66,25 | 3/2/3/3/2 | Gabungkan alarm tekanan dengan plume hiperspektral saat tersedia. | Memperkuat atribusi dibanding citra saja. | Kesesuaian peristiwa dan atribusi segmen belum tersedia. |
| 08 | 8 / 68,75 | 3/2/3/3/3 | Gunakan alarm tekanan atau akustik untuk memicu konfirmasi OGI. | Alur dari indikasi ke bukti kebocoran jelas. | Kedua sensor harus merekam kejadian sama, sensitivitas OGI dipengaruhi kondisi. |
| 09 | 5 / 71,25 | 3/2/3/3/4 | Deteksi anomali pipa lalu konfirmasi dan taksir laju dari sensor metana. | Membedakan alarm proses dari bukti emisi dan memberi dua metrik. | Data tekanan dan metana yang sinkron belum ditemukan untuk pipa sasaran. |
| 10 | 31 / 66,25 | 3/2/3/3/2 | Cocokkan log alarm pipa dan estimasi pelepasan yang dilaporkan. | Memberi jejak audit durasi kejadian. | Alarm perlu konfirmasi, log volume dan ketidakpastian dibutuhkan. |
| 11 | 95 / 43,75 | 2/1/2/2/2 | Pasangkan alarm pipa dengan video status flare setelah perubahan pasokan. | Membantu membedakan gejala fasilitas. | Butuh operasi jaringan dan status flare per kejadian. |

### C2-09 · Anomali kompresor/pompa

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 54 / 56,25 | 2/2/3/2/2 | Gunakan histori anomali kompresor untuk konteks review flare tahunan. | Memberi kandidat penyebab untuk investigasi. | Agregat tahunan tidak menguji hubungan trip dengan flare tertentu. |
| 02 | 32 / 66,25 | 3/2/3/3/2 | Simulasikan dampak efisiensi dan kegagalan kompresor ke intensitas karbon. | Membuat skenario energi dan emisi bisa dibandingkan. | Butuh konsumsi energi dan produksi per aset untuk uji lapangan. |
| 03 | 4 / 73,75 | 4/2/3/2/4 | Satukan prediksi trip kompresor dan penilaian risiko flaring nonrutin. | Satu rantai operasional, alarm dapat dikaitkan ke tindakan. | Belum ada data sensor, waktu trip, dan aliran flare berpasangan. |
| 04 | 33 / 66,25 | 3/2/3/3/2 | Gunakan jumlah anomali kompresor untuk prediksi volume flare bulanan. | Menjembatani sensor dengan perencanaan produksi bulanan. | Butuh log kompresor dan volume regulator dengan ID fasilitas sama. |
| 05 | 34 / 66,25 | 3/2/3/3/2 | Prioritaskan LDAR pada kompresor beranomali. | Membantu menyasar seal serta komponen yang relevan. | Anomali mesin tidak selalu emisi, butuh temuan LDAR per aset. |
| 06 | 69 / 50 | 2/2/2/2/2 | Kaitkan alarm kompresor dengan plume Sentinel-2 yang kebetulan teramati. | Menambah verifikasi eksternal saat emisi besar. | Interval satelit dan alarm tidak sinkron secara konsisten. |
| 07 | 70 / 50 | 2/2/2/2/2 | Gunakan plume hiperspektral guna meninjau alarm fasilitas kompresi. | Memperjelas kejadian yang teramati. | Perlu atribusi sumber dan survei yang cukup sering. |
| 08 | 9 / 68,75 | 3/2/3/3/3 | Picu inspeksi OGI setelah alarm kompresor. | Tindak lanjut lapangan jelas dan dapat dilacak. | Dataset alarm dan video di kompresor yang sama belum terverifikasi. |
| 09 | 10 / 68,75 | 3/2/3/3/3 | Gabungkan alarm kompresor dengan sensor metana di sekitar seal. | Uji kebocoran terkonfirmasi serta waktu respon. | Perlu data sinkron untuk membedakan emisi proses dan kebocoran seal. |
| 10 | 35 / 66,25 | 3/2/3/3/2 | Cocokkan event kompresor, laporan, dan pengukuran metana. | Membantu menelusuri selisih emisi saat anomali. | Log kejadian dan inventori perlu penanda aset serta waktu. |
| 11 | 36 / 66,25 | 3/2/3/3/2 | Validasi efek gangguan kompresor melalui video flare. | Menyediakan sinyal tentang status pembakaran. | Video status tidak memberi laju gas atau kausalitas tanpa log. |

### C2-10 · Kegagalan ESP

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 116 / 31,25 | 1/1/2/1/1 | Gabungkan histori ESP dan flare tahunan. | Mengarahkan review sumur yang sering trip. | Resolusi tahunan dan cakupan ESP tidak cocok. |
| 02 | 41 / 60 | 2/2/3/3/2 | Estimasi perubahan intensitas per barel dari kegagalan dan energi ESP. | Kinerja produksi dan energi dapat dibahas bersama. | Perlu histori daya, produksi, dan emisi pada sumur sama. |
| 03 | 96 / 43,75 | 2/1/2/2/2 | Uji apakah trip ESP ikut memengaruhi kompresi dan flare. | Memeriksa satu skenario integrasi fasilitas. | Pengaruh ke flare bergantung pada jaringan dan sering tidak langsung. |
| 04 | 71 / 50 | 2/2/2/2/2 | Agregasikan downtime ESP sebagai prediktor flare bulanan. | Menyediakan konteks jadwal produksi. | Tidak ada padanan terbuka ESP dan flare bulanan yang diverifikasi. |
| 05 | 97 / 43,75 | 2/1/2/2/2 | Gabungkan rencana kunjungan ESP dan LDAR wellpad. | Menghemat mobilisasi jika kesamaan lokasi terbukti. | Kegagalan ESP tidak memberi label kebocoran metana. |
| 06 | 117 / 31,25 | 1/1/2/1/1 | Gunakan deteksi satelit untuk menjadwalkan kunjungan terkait ESP. | Memungkinkan satu kunjungan lapangan. | Plume tidak memberi informasi kondisi pompa bawah permukaan. |
| 07 | 118 / 31,25 | 1/1/2/1/1 | Pasangkan plume hiperspektral dan histori ESP. | Memberi konteks emisi sekitar wellpad. | Cakupan dan atribusi tidak mendukung diagnosis ESP. |
| 08 | 72 / 50 | 2/2/2/2/2 | Tambahkan konfirmasi OGI saat kru merespons trip ESP. | Berbagi kunjungan dan dapat memberi temuan tambahan. | Butuh alasan operasional dan catatan kejadian yang cocok. |
| 09 | 73 / 50 | 2/2/2/2/2 | Periksa sensor metana sekitar wellpad setelah alarm ESP. | Menguji kaitan kejadian pada permukaan. | Korelasi tidak membuktikan sumber, data sinkron belum ada. |
| 10 | 119 / 31,25 | 1/1/2/1/1 | Kaitkan raport workover ESP dengan selisih inventori emisi. | Memberi konteks perubahan operasi. | Tidak tersedia pasangan inventori dan histori workover. |
| 11 | 120 / 31,25 | 1/1/2/1/1 | Periksa status flare setelah trip ESP. | Memberi konteks jika terhubung ke fasilitas sama. | Video dan telemetri pasangan belum ditemukan. |

### C2-11 · Deteksi dini well kick

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 121 / 31,25 | 1/1/2/1/1 | Cocokkan insiden kick dan estimasi flare tahunan. | Menyorot lokasi untuk review. | Kejadian menit hingga jam tidak dapat diaudit lewat agregat tahunan. |
| 02 | 98 / 43,75 | 2/1/2/2/2 | Tambahkan skenario emisi kejadian kick ke kajian intensitas. | Menunjukkan konsekuensi skenario. | Butuh laju, komposisi, dan prosedur penanganan gas yang spesifik. |
| 03 | 42 / 60 | 2/2/3/3/2 | Analisis respons penanganan gas dan flare setelah kick. | Rantai proses bisa dikaji untuk skenario tertentu. | Kick bukan trip kompresor. Data berlabel nyata dan log flare belum ada. |
| 04 | 122 / 31,25 | 1/1/2/1/1 | Gunakan indikator kick sebagai fitur flaring bulanan. | Menguji pengaruh kejadian langka pada agregat. | Agregasi bulanan mudah menghilangkan sinyal, distribusi data berbeda. |
| 05 | 99 / 43,75 | 2/1/2/2/2 | Jadwalkan inspeksi metana setelah insiden pengeboran terkonfirmasi. | Mendukung tindak lanjut pascakejadian. | Butuh bukti sumber dan jejak kejadian lapangan. |
| 06 | 123 / 31,25 | 1/1/2/1/1 | Cari plume Sentinel-2 saat kejadian kick tercatat. | Memberi verifikasi eksternal bila teramati. | Peristiwa singkat dan cakupan satelit tidak kontinu. |
| 07 | 124 / 31,25 | 1/1/2/1/1 | Cari plume hiperspektral setelah indikasi kick. | Memberi bukti tambahan jika ada lintasan. | Kejadian langka serta kebutuhan atribusi rig. |
| 08 | 74 / 50 | 2/2/2/2/2 | Gunakan OGI untuk dokumentasi kebocoran pascakejadian. | Inspeksi susulan menghasilkan bukti visual. | Membutuhkan data peristiwa sinkron dan prosedur lapangan, OGI tidak mengonfirmasi kick. |
| 09 | 43 / 60 | 2/2/3/3/2 | Gabungkan log pengeboran dan sensor metana untuk kajian pelepasan. | Membedakan indikasi bawah permukaan dan bukti gas di permukaan. | Data nyata kick dan sensor berpasangan belum ada. |
| 10 | 75 / 50 | 2/2/2/2/2 | Cocokkan laporan kick dengan pengukuran untuk audit pelepasan. | Mendukung verifikasi kejadian yang terdokumentasi. | Catatan pelepasan dan data referensi belum terverifikasi. |
| 11 | 55 / 56,25 | 2/2/3/2/2 | Gunakan video flare untuk membaca fase penanganan gas setelah kejadian. | Memberi evidensi waktu visual. | Status video belum mengukur jumlah gas dan data berpasangan sulit. |

### C2-12 · Deteksi pelepasan gas dengan OGI

| C3 | Peringkat / skor | I/D/V/B/M | Rancangan percobaan konseptual | Kelebihan | Kelemahan atau kondisi gagal |
|---|---|---|---|---|---|
| 01 | 100 / 43,75 | 2/1/2/2/2 | Gunakan tren flare untuk merencanakan kunjungan OGI. | Menyatukan alokasi survei lokasi. | Lokasi flare besar belum tentu sumber kebocoran fugitive besar. |
| 02 | 37 / 66,25 | 3/2/3/3/2 | Masukkan taksiran kebocoran OGI ke skenario intensitas karbon. | Menunjukkan dampak emisi terhadap indikator produksi. | Kelas ukuran visual perlu dikalibrasi, produksi tetap dibutuhkan. |
| 03 | 76 / 50 | 2/2/2/2/2 | Pakai OGI untuk verifikasi pelepasan ketika kompresor bermasalah. | Memberi bukti pelepasan yang terlihat. | Pelepasan fugitive berbeda dari flaring. Butuh log trip dan flare sendiri. |
| 04 | 101 / 43,75 | 2/1/2/2/2 | Pakai temuan OGI untuk konteks prakiraan venting bulanan. | Menambah observasi lokal untuk investigasi. | OGI snapshot tidak mengukur volume venting bulanan secara langsung. |
| 05 | 2 / 77,5 | 4/2/3/3/4 | Gunakan histori plume untuk prioritas survei, lalu OGI untuk pemeriksaan lokal. | Menerjemahkan observasi satelit ke satu keputusan LDAR. | Perlu pasangan alert–kunjungan, observasi negatif, dan hasil konfirmasi. |
| 06 | 11 / 68,75 | 3/2/3/3/3 | Gunakan Sentinel-2 sebagai penyaring wilayah dan OGI sebagai verifikasi. | Memakai dua skala pengamatan yang saling melengkapi. | Plume bisa hilang sebelum survei dan cakupan berbeda. |
| 07 | 12 / 68,75 | 3/2/3/3/3 | Lokalisasi plume dengan hiperspektral lalu telusuri komponen memakai OGI. | Membantu atribusi bertahap dan tindak lanjut. | Butuh survei terkoordinasi serta hasil pasangan lintas skala. |
| 08 | 1 / 83,75 | 4/3/4/2/3 | Deteksi pelepasan dari video OGI lalu urutkan temuan berdasarkan kelas laju. | Satu modalitas dan satu keputusan, bisa diuji pada pelepasan terkontrol. | Model video sudah ada, label ukuran harus diaudit, kelas laju bukan emisi terhindar. |
| 09 | 3 / 77,5 | 4/2/3/3/4 | Gabungkan bukti visual OGI dengan sensor tetap untuk konfirmasi dan estimasi. | Video membantu lokalisasi, sensor membantu durasi atau laju jika terkalibrasi. | Fusi memerlukan pengamatan serempak, sumber publik terpisah tidak cukup. |
| 10 | 13 / 68,75 | 3/2/3/3/3 | Cocokkan bukti OGI dan laporan emisi untuk membuka kasus audit LDAR. | Memperkuat jejak verifikasi di tingkat lokasi. | Video kualitatif tidak cukup untuk rekonsiliasi volume periode panjang. |
| 11 | 39 / 62,5 | 3/2/3/2/2 | Gunakan inspeksi OGI dan video api untuk membedakan indikasi pelepasan dan status flare. | Menyatukan dua bukti visual untuk investigasi. | Kamera, label, dan kondisi pengambilan berbeda serta arsip flare belum jelas. |

## Ranking global lengkap

\* Urutan bobot alternatif di kolom terakhir adalah data, integrasi dan dampak, pembeda dan dampak, lalu validasi.

| Peringkat | Pasangan | Skor | Peringkat pada bobot alternatif* |
|---|---|---|---|
| 1 | C2-12 × C3-08 | 83,75 | 1 / 1 / 3 / 1 |
| 2 | C2-12 × C3-05 | 77,5 | 2 / 2 / 1 / 2 |
| 3 | C2-12 × C3-09 | 77,5 | 3 / 3 / 2 / 3 |
| 4 | C2-09 × C3-03 | 73,75 | 4 / 4 / 5 / 4 |
| 5 | C2-08 × C3-09 | 71,25 | 5 / 5 / 4 / 5 |
| 6 | C2-03 × C3-08 | 68,75 | 6 / 6 / 6 / 6 |
| 7 | C2-08 × C3-05 | 68,75 | 7 / 7 / 7 / 7 |
| 8 | C2-08 × C3-08 | 68,75 | 8 / 8 / 8 / 8 |
| 9 | C2-09 × C3-08 | 68,75 | 9 / 9 / 9 / 9 |
| 10 | C2-09 × C3-09 | 68,75 | 10 / 10 / 10 / 10 |
| 11 | C2-12 × C3-06 | 68,75 | 11 / 11 / 11 / 11 |
| 12 | C2-12 × C3-07 | 68,75 | 12 / 12 / 12 / 12 |
| 13 | C2-12 × C3-10 | 68,75 | 13 / 13 / 13 / 13 |
| 14 | C2-01 × C3-09 | 66,25 | 14 / 14 / 14 / 14 |
| 15 | C2-02 × C3-08 | 66,25 | 15 / 15 / 15 / 15 |
| 16 | C2-03 × C3-05 | 66,25 | 16 / 16 / 16 / 16 |
| 17 | C2-03 × C3-09 | 66,25 | 17 / 17 / 17 / 17 |
| 18 | C2-04 × C3-05 | 66,25 | 18 / 18 / 18 / 18 |
| 19 | C2-04 × C3-08 | 66,25 | 19 / 19 / 19 / 19 |
| 20 | C2-04 × C3-09 | 66,25 | 20 / 20 / 20 / 20 |
| 21 | C2-05 × C3-05 | 66,25 | 21 / 21 / 21 / 21 |
| 22 | C2-05 × C3-08 | 66,25 | 22 / 22 / 22 / 22 |
| 23 | C2-05 × C3-09 | 66,25 | 23 / 23 / 23 / 23 |
| 24 | C2-06 × C3-03 | 66,25 | 24 / 24 / 24 / 24 |
| 25 | C2-06 × C3-05 | 66,25 | 25 / 25 / 25 / 25 |
| 26 | C2-06 × C3-08 | 66,25 | 26 / 26 / 26 / 26 |
| 27 | C2-06 × C3-09 | 66,25 | 27 / 27 / 27 / 27 |
| 28 | C2-06 × C3-10 | 66,25 | 28 / 28 / 28 / 28 |
| 29 | C2-08 × C3-06 | 66,25 | 29 / 29 / 29 / 29 |
| 30 | C2-08 × C3-07 | 66,25 | 30 / 30 / 30 / 30 |
| 31 | C2-08 × C3-10 | 66,25 | 31 / 31 / 31 / 31 |
| 32 | C2-09 × C3-02 | 66,25 | 32 / 32 / 32 / 32 |
| 33 | C2-09 × C3-04 | 66,25 | 33 / 33 / 33 / 33 |
| 34 | C2-09 × C3-05 | 66,25 | 34 / 34 / 34 / 34 |
| 35 | C2-09 × C3-10 | 66,25 | 35 / 35 / 35 / 35 |
| 36 | C2-09 × C3-11 | 66,25 | 36 / 36 / 36 / 36 |
| 37 | C2-12 × C3-02 | 66,25 | 37 / 37 / 37 / 37 |
| 38 | C2-04 × C3-10 | 62,5 | 38 / 38 / 43 / 38 |
| 39 | C2-12 × C3-11 | 62,5 | 39 / 39 / 44 / 39 |
| 40 | C2-08 × C3-02 | 60 | 40 / 41 / 39 / 40 |
| 41 | C2-10 × C3-02 | 60 | 41 / 42 / 40 / 41 |
| 42 | C2-11 × C3-03 | 60 | 42 / 43 / 41 / 42 |
| 43 | C2-11 × C3-09 | 60 | 43 / 44 / 42 / 43 |
| 44 | C2-05 × C3-02 | 60 | 55 / 40 / 38 / 44 |
| 45 | C2-01 × C3-08 | 56,25 | 44 / 45 / 46 / 45 |
| 46 | C2-02 × C3-09 | 56,25 | 45 / 46 / 47 / 46 |
| 47 | C2-04 × C3-02 | 56,25 | 46 / 47 / 48 / 47 |
| 48 | C2-04 × C3-06 | 56,25 | 47 / 48 / 49 / 48 |
| 49 | C2-04 × C3-07 | 56,25 | 48 / 49 / 50 / 49 |
| 50 | C2-06 × C3-01 | 56,25 | 49 / 50 / 51 / 50 |
| 51 | C2-06 × C3-04 | 56,25 | 50 / 51 / 52 / 51 |
| 52 | C2-06 × C3-06 | 56,25 | 51 / 52 / 53 / 52 |
| 53 | C2-06 × C3-07 | 56,25 | 52 / 53 / 54 / 53 |
| 54 | C2-09 × C3-01 | 56,25 | 53 / 54 / 55 / 54 |
| 55 | C2-11 × C3-11 | 56,25 | 54 / 55 / 56 / 55 |
| 56 | C2-01 × C3-03 | 53,75 | 76 / 56 / 45 / 56 |
| 57 | C2-01 × C3-02 | 50 | 56 / 57 / 57 / 57 |
| 58 | C2-01 × C3-04 | 50 | 57 / 58 / 58 / 58 |
| 59 | C2-01 × C3-05 | 50 | 58 / 59 / 59 / 59 |
| 60 | C2-03 × C3-11 | 50 | 59 / 60 / 60 / 60 |
| 61 | C2-04 × C3-04 | 50 | 60 / 61 / 61 / 61 |
| 62 | C2-05 × C3-10 | 50 | 61 / 62 / 62 / 62 |
| 63 | C2-06 × C3-11 | 50 | 62 / 63 / 63 / 63 |
| 64 | C2-07 × C3-02 | 50 | 63 / 64 / 64 / 64 |
| 65 | C2-07 × C3-04 | 50 | 64 / 65 / 65 / 65 |
| 66 | C2-07 × C3-08 | 50 | 65 / 66 / 66 / 66 |
| 67 | C2-07 × C3-09 | 50 | 66 / 67 / 67 / 67 |
| 68 | C2-08 × C3-03 | 50 | 67 / 68 / 68 / 68 |
| 69 | C2-09 × C3-06 | 50 | 68 / 69 / 69 / 69 |
| 70 | C2-09 × C3-07 | 50 | 69 / 70 / 70 / 70 |
| 71 | C2-10 × C3-04 | 50 | 70 / 71 / 71 / 71 |
| 72 | C2-10 × C3-08 | 50 | 71 / 72 / 72 / 72 |
| 73 | C2-10 × C3-09 | 50 | 72 / 73 / 73 / 73 |
| 74 | C2-11 × C3-08 | 50 | 73 / 74 / 74 / 74 |
| 75 | C2-11 × C3-10 | 50 | 74 / 75 / 75 / 75 |
| 76 | C2-12 × C3-03 | 50 | 75 / 76 / 76 / 76 |
| 77 | C2-02 × C3-03 | 43,75 | 77 / 77 / 77 / 77 |
| 78 | C2-02 × C3-05 | 43,75 | 78 / 78 / 78 / 78 |
| 79 | C2-02 × C3-11 | 43,75 | 79 / 79 / 79 / 79 |
| 80 | C2-03 × C3-01 | 43,75 | 80 / 80 / 80 / 80 |
| 81 | C2-03 × C3-02 | 43,75 | 81 / 81 / 81 / 81 |
| 82 | C2-03 × C3-03 | 43,75 | 82 / 82 / 82 / 82 |
| 83 | C2-03 × C3-06 | 43,75 | 83 / 83 / 83 / 83 |
| 84 | C2-03 × C3-07 | 43,75 | 84 / 84 / 84 / 84 |
| 85 | C2-03 × C3-10 | 43,75 | 85 / 85 / 85 / 85 |
| 86 | C2-04 × C3-01 | 43,75 | 86 / 86 / 86 / 86 |
| 87 | C2-04 × C3-03 | 43,75 | 87 / 87 / 87 / 87 |
| 88 | C2-05 × C3-03 | 43,75 | 88 / 88 / 88 / 88 |
| 89 | C2-05 × C3-06 | 43,75 | 89 / 89 / 89 / 89 |
| 90 | C2-05 × C3-07 | 43,75 | 90 / 90 / 90 / 90 |
| 91 | C2-06 × C3-02 | 43,75 | 91 / 91 / 91 / 91 |
| 92 | C2-07 × C3-05 | 43,75 | 92 / 92 / 92 / 92 |
| 93 | C2-08 × C3-01 | 43,75 | 93 / 93 / 93 / 93 |
| 94 | C2-08 × C3-04 | 43,75 | 94 / 94 / 94 / 94 |
| 95 | C2-08 × C3-11 | 43,75 | 95 / 95 / 95 / 95 |
| 96 | C2-10 × C3-03 | 43,75 | 96 / 96 / 96 / 96 |
| 97 | C2-10 × C3-05 | 43,75 | 97 / 97 / 97 / 97 |
| 98 | C2-11 × C3-02 | 43,75 | 98 / 98 / 98 / 98 |
| 99 | C2-11 × C3-05 | 43,75 | 99 / 99 / 99 / 99 |
| 100 | C2-12 × C3-01 | 43,75 | 100 / 100 / 100 / 100 |
| 101 | C2-12 × C3-04 | 43,75 | 101 / 101 / 101 / 101 |
| 102 | C2-01 × C3-10 | 35 | 102 / 102 / 102 / 102 |
| 103 | C2-01 × C3-01 | 31,25 | 103 / 103 / 103 / 103 |
| 104 | C2-01 × C3-06 | 31,25 | 104 / 104 / 104 / 104 |
| 105 | C2-01 × C3-07 | 31,25 | 105 / 105 / 105 / 105 |
| 106 | C2-01 × C3-11 | 31,25 | 106 / 106 / 106 / 106 |
| 107 | C2-03 × C3-04 | 31,25 | 107 / 107 / 107 / 107 |
| 108 | C2-04 × C3-11 | 31,25 | 108 / 108 / 108 / 108 |
| 109 | C2-05 × C3-01 | 31,25 | 109 / 109 / 109 / 109 |
| 110 | C2-05 × C3-04 | 31,25 | 110 / 110 / 110 / 110 |
| 111 | C2-07 × C3-01 | 31,25 | 111 / 111 / 111 / 111 |
| 112 | C2-07 × C3-03 | 31,25 | 112 / 112 / 112 / 112 |
| 113 | C2-07 × C3-06 | 31,25 | 113 / 113 / 113 / 113 |
| 114 | C2-07 × C3-07 | 31,25 | 114 / 114 / 114 / 114 |
| 115 | C2-07 × C3-10 | 31,25 | 115 / 115 / 115 / 115 |
| 116 | C2-10 × C3-01 | 31,25 | 116 / 116 / 116 / 116 |
| 117 | C2-10 × C3-06 | 31,25 | 117 / 117 / 117 / 117 |
| 118 | C2-10 × C3-07 | 31,25 | 118 / 118 / 118 / 118 |
| 119 | C2-10 × C3-10 | 31,25 | 119 / 119 / 119 / 119 |
| 120 | C2-10 × C3-11 | 31,25 | 120 / 120 / 120 / 120 |
| 121 | C2-11 × C3-01 | 31,25 | 121 / 121 / 121 / 121 |
| 122 | C2-11 × C3-04 | 31,25 | 122 / 122 / 122 / 122 |
| 123 | C2-11 × C3-06 | 31,25 | 123 / 123 / 123 / 123 |
| 124 | C2-11 × C3-07 | 31,25 | 124 / 124 / 124 / 124 |
| 125 | C2-02 × C3-01 | 18,75 | 125 / 125 / 125 / 125 |
| 126 | C2-02 × C3-02 | 18,75 | 126 / 126 / 126 / 126 |
| 127 | C2-02 × C3-04 | 18,75 | 127 / 127 / 127 / 127 |
| 128 | C2-02 × C3-06 | 18,75 | 128 / 128 / 128 / 128 |
| 129 | C2-02 × C3-07 | 18,75 | 129 / 129 / 129 / 129 |
| 130 | C2-02 × C3-10 | 18,75 | 130 / 130 / 130 / 130 |
| 131 | C2-05 × C3-11 | 18,75 | 131 / 131 / 131 / 131 |
| 132 | C2-07 × C3-11 | 18,75 | 132 / 132 / 132 / 132 |
