# Ringkasan ide gabungan Chamber 2 dan Chamber 3

**Pilihan utama untuk penyisihan adalah C2-12 × C3-08.** Gunakan video kamera inframerah untuk mendeteksi indikasi kebocoran metana dan urutkan temuan yang perlu diverifikasi berdasarkan estimasi kelas laju pelepasan. Pilih **Chamber 3** untuk abstrak karena keputusan utamanya adalah prioritas penanganan emisi.

Ringkasan ini mencakup **23 ide asal** dan **132 pasangan**. Skor diambil dari evaluasi kelayakan konsep, kesiapan data, peluang validasi, pembeda, dan manfaat. Evaluasi sebelumnya menghitung lima skenario bobot. Kinerja model pada video nyata dan dampak emisi masih perlu diuji. [Evaluasi lengkap, rubrik, dan sumber data](04_evaluasi_132_kombinasi_chamber_2_dan_3.md)

## Kandidat dengan peringkat tertinggi

| Peringkat | Pasangan | Skor / 100 | Gagasan utama | Kendala penentu |
|---:|---|---:|---|---|
| 1 | C2-12 × C3-08 | 83,75 | Deteksi pelepasan dari video OGI lalu urutkan temuan berdasarkan kelas laju. | Model video sudah ada, label ukuran harus diaudit, kelas laju bukan emisi terhindar. |
| 2 | C2-12 × C3-05 | 77,5 | Gunakan histori plume untuk prioritas survei, lalu OGI untuk pemeriksaan lokal. | Perlu pasangan alert–kunjungan, observasi negatif, dan hasil konfirmasi. |
| 3 | C2-12 × C3-09 | 77,5 | Gabungkan bukti visual OGI dengan sensor tetap untuk konfirmasi dan estimasi. | Fusi memerlukan pengamatan serempak, sumber publik terpisah tidak cukup. |
| 4 | C2-09 × C3-03 | 73,75 | Satukan prediksi trip kompresor dan penilaian risiko flaring nonrutin. | Belum ada data sensor, waktu trip, dan aliran flare berpasangan. |
| 5 | C2-08 × C3-09 | 71,25 | Deteksi anomali pipa lalu konfirmasi dan taksir laju dari sensor metana. | Data tekanan dan metana yang sinkron belum ditemukan untuk pipa sasaran. |
| 6 | C2-03 × C3-08 | 68,75 | Gabungkan foto RGB korosi dan OGI di komponen yang sama. | Butuh pasangan RGB–OGI dan ID komponen serta label independen. |

### Pilihan menurut data yang bisa kamu peroleh

- **Video OGI dengan label laju referensi** mendukung **C2-12 × C3-08**. Ini satu alur dan satu jenis data. Pembeda yang perlu diuji adalah apakah ranking menemukan lebih banyak kebocoran berlaju tinggi pada kuota review tetap dibanding ranking berdasarkan probabilitas deteksi saja. Peringkatnya pertama pada **4 dari 5 skenario bobot**.
- **Riwayat alert satelit yang terhubung ke hasil survei** memperkuat **C2-12 × C3-05**. Model menyarankan lokasi yang dikunjungi lebih dulu, lalu tim memakai OGI untuk konfirmasi di lapangan. Pasangan ini unggul pada skenario yang lebih menekankan pembeda dan manfaat.
- **Sensor kompresor, waktu trip, dan laju flare yang sinkron** membuat **C2-09 × C3-03** layak dipilih. Ini opsi terbaik di antara kandidat teratas kalau tim ingin fokus pada dampak gangguan proses terhadap flaring dan punya data operator yang cocok.
- **Foto korosi dan video OGI dari komponen yang sama** mendukung **C2-03 × C3-08**. Pilih arah ini kalau ingin mempertahankan inspeksi korosi. Uji manfaatnya sebagai satu kunjungan inspeksi dengan dua jenis bukti.

## Rekomendasi utama · C2-12 × C3-08

**Judul kerja:** *Prioritizing Methane Leak Verification from Optical Gas Imaging Video under a Fixed Review Budget*

### Masalah dan pengguna

Dalam program *leak detection and repair* (LDAR), petugas perlu meninjau temuan, mengonfirmasi sumber, lalu menentukan tindak lanjut. Jika satu shift hanya punya waktu meninjau sebagian dari klip yang direkam, pilihannya adalah **klip mana yang harus diverifikasi dulu agar lebih banyak kebocoran berlaju tinggi ditemukan dalam waktu yang sama?** Konteksnya relevan di Indonesia. Survei LDAR Badak LNG yang didukung World Bank menemukan 247 kebocoran dalam waktu kurang dari dua minggu. Studi kasus tersebut memberi konteks operasional. Ketersediaan video atau label dari survei itu untuk proyek ini belum terkonfirmasi. [Studi kasus Badak LNG](https://www.worldbank.org/en/news/feature/2026/06/02/where-the-gas-went-fixing-leaks-to-boost-savings-and-energy-security-in-indonesia)

**C2-12** menyumbang deteksi indikasi pelepasan dari video inframerah. **C3-08** menambahkan estimasi kelas laju dan mengubahnya menjadi urutan verifikasi. Pengguna utamanya adalah petugas atau koordinator LDAR. Keputusan yang diuji berkaitan dengan pengelolaan emisi, sehingga proposal masuk **Chamber 3**.

### Cara kerjanya dari video sampai tindakan

| Tahap | Yang dilakukan prototipe | Yang diterima petugas |
|---|---|---|
| **1. Masukkan rekaman** | Terima klip dari kamera *optical gas imaging* (OGI) dan catat ID rekaman, waktu, serta ID komponen jika tersedia. Pertahankan ID kejadian agar beberapa klip dari kebocoran yang sama bisa ditinjau sebagai satu temuan. | Daftar rekaman dan penanda klip yang kualitasnya rendah. |
| **2. Deteksi indikasi pelepasan** | Model video memperkirakan probabilitas adanya indikasi kebocoran. Untuk prototipe awal, bandingkan CNN 2D dengan agregasi antar-frame dan model temporal ringan bila jumlah rekaman mendukung. | Klip yang perlu dilihat ulang beserta perkiraan keyakinan model. |
| **3. Perkirakan kelas laju** | Untuk klip yang dapat dinilai, model memperkirakan kelas rendah, sedang, atau tinggi berdasarkan label laju referensi. Tentukan batas kelas dari data latih atau kebutuhan review yang sudah disepakati. | Kelas laju perkiraan dan ketidakpastian. Klip meragukan masuk review manual. |
| **4. Susun antrean verifikasi** | Urutkan temuan unik berdasarkan probabilitas kebocoran dan peluang bahwa lajunya tinggi. Tampilkan alasan sederhana, seperti keyakinan deteksi dan kelas laju. | Daftar temuan prioritas, tautan ke klip, ID komponen, dan status verifikasi jika tersedia. |

**Contoh sintetis.** Klip A punya probabilitas kebocoran **98%**, tetapi peluang kelas tinggi **10% jika kebocoran memang ada**. Klip B punya probabilitas kebocoran **85%**, dengan peluang kelas tinggi **45% jika kebocoran ada**. Bila tujuan review adalah menemukan kebocoran berlaju tinggi, sebuah skor awal bisa mengalikan kedua probabilitas tersebut. Skor B menjadi **0,383** dan skor A **0,098**. B tampil lebih dulu walaupun model lebih yakin bahwa A mengandung kebocoran. Angka ini hanya ilustrasi. Sebelum dipakai sebagai probabilitas, keluaran model perlu diperiksa kalibrasinya pada data validasi.

### Data yang dibutuhkan dan kapan lingkup perlu dipersempit

| Kebutuhan | Data minimum | Pengaruh ke klaim |
|---|---|---|
| **Deteksi** | Video OGI dengan label ada atau tidak ada pelepasan, termasuk rekaman tanpa kebocoran. | Mendukung uji deteksi dan jumlah klip negatif yang masuk antrean. |
| **Estimasi kelas laju** | Laju referensi dari meter yang dipasangkan dengan klip dan satuan yang konsisten. | Memungkinkan pengujian apakah ranking benar-benar mengangkat kejadian berlaju tinggi. |
| **Uji pada kejadian baru** | ID rekaman atau kejadian, serta ID komponen, kamera, jarak, dan kondisi pengamatan jika tersedia. | Memungkinkan pemisahan data per kejadian dan analisis kapan model kehilangan keandalan. |
| **Dampak emisi lapangan** | Durasi pelepasan, tindakan yang dilakukan, dan pengukuran sebelum serta sesudah verifikasi atau perbaikan. | Dibutuhkan untuk menilai massa metana yang terlepas dan dampak aktual tindakan. |

**Sumber utama yang perlu diaudit adalah GasVid.** Paper VideoGasNet mendokumentasikan video pelepasan terkontrol dan laju referensi, tetapi akses ke arsip yang diperlukan serta ketentuan pakainya masih perlu diperiksa. **Gasformer Controlled Methane Release** bisa menjadi cadangan untuk menguji alur pada kondisi terkontrol. Konteks pengambilannya berbeda dari fasilitas migas. Jika tim hanya memperoleh label ada atau tidak ada pelepasan, persempit proyek menjadi prioritas **konfirmasi indikasi** dan keluarkan klaim kelas laju dari abstrak. [VideoGasNet dan GasVid](https://eao.stanford.edu/publications/journal-articles/videogasnet-deep-learning-natural-gas-methane-leak-classification) · [Eksperimen pelepasan terkontrol Gasformer](https://openaccess.thecvf.com/content/CVPR2024W/Vision4Ag/papers/Sarker_Gasformer_A_Transformer-based_Architecture_for_Segmenting_Methane_Emissions_from_Livestock_in_Optical_Gas_Imaging_CVPRW_2024_paper.pdf#page=4)

### Uji yang menentukan nilai proyek

1. **Pisahkan data berdasarkan kejadian pelepasan atau rekaman asli.** Simpan potongan dan frame dari satu kejadian dalam partisi yang sama. Uji pada komponen atau kondisi pengambilan yang berbeda jika jumlah kejadian independen mencukupi.
2. **Gunakan kuota review yang sama untuk semua metode.** Bandingkan urutan acak, urutan berdasarkan probabilitas deteksi, dan urutan yang mempertimbangkan kelas laju. Pilih nilai kuota sebelum membuka data uji. Misalnya, pakai 10 temuan per sesi jika jumlah kejadian dalam tiap sesi mendukung.
3. **Ukur hasil pada tingkat temuan.** Metrik utama adalah proporsi kejadian berlaju tinggi yang berhasil masuk daftar prioritas. Catat juga jumlah review tanpa pelepasan dan kasus ketika kelas laju tinggi diperkirakan rendah. Laporkan hasil per kondisi pencitraan bila metadata mencukupi.
4. **Tentukan kapan ranking berguna.** Pada kuota yang sama, ranking berbasis laju harus menjangkau lebih banyak kejadian berlaju tinggi daripada ranking berbasis deteksi saja, dengan beban review yang masih masuk akal. Jika hasilnya hanya unggul pada satu sesi atau satu jarak, nyatakan lingkup keberhasilannya sesuai kondisi tersebut.

**Kontribusi yang ditawarkan adalah kualitas keputusan review.** VideoGasNet sudah mendemonstrasikan deteksi dan klasifikasi ukuran kebocoran, sehingga mengganti arsitektur saja memberi pembeda yang kecil. Demo yang mewakili proyek ini adalah dua antrean dari klip uji yang sama dengan kuota review identik. Tunjukkan kejadian berlaju tinggi yang tertangkap, yang terlewat, dan keputusan yang bisa diverifikasi manusia. Estimasi kelas laju adalah taksiran besarnya pelepasan per satuan waktu. Perhitungan massa emisi atau pengurangan aktual tetap memerlukan durasi dan bukti tindak lanjut. [Hasil dan pembanding VideoGasNet](https://eao.stanford.edu/publications/journal-articles/videogasnet-deep-learning-natural-gas-methane-leak-classification) · [Uji konseptual dan simulasi ranking](04_evaluasi_132_kombinasi_chamber_2_dan_3.md)

## Peta 23 ide asal

| ID | Chamber 2 · Keandalan, inspeksi, keselamatan | ID | Chamber 3 · Pengelolaan emisi |
|---|---|---|---|
| C2-01 | Alarm gangguan sumur | C3-01 | Prioritas flare tahunan Indonesia |
| C2-02 | APD dan zona bahaya | C3-02 | Intensitas karbon dengan OPGEE |
| C2-03 | Inspeksi korosi visual | C3-03 | Trip kompresor dan flaring nonrutin |
| C2-04 | Risiko insiden pipa | C3-04 | Prakiraan flaring atau venting bulanan |
| C2-05 | Tekanan pecah pipa terkorosi | C3-05 | Prioritas survei sumber metana besar |
| C2-06 | NLP laporan HSE | C3-06 | Deteksi plume Sentinel-2 |
| C2-07 | Diagnosis rod pump | C3-07 | Segmentasi plume hiperspektral |
| C2-08 | Kebocoran pipa dari tekanan atau akustik | C3-08 | Kelas laju pelepasan dari video OGI |
| C2-09 | Anomali kompresor atau pompa | C3-09 | Sensor metana tetap untuk lokasi dan laju |
| C2-10 | Kegagalan ESP | C3-10 | Rekonsiliasi laporan dan observasi emisi |
| C2-11 | Deteksi dini well kick | C3-11 | Status flare dari video |
| C2-12 | Deteksi pelepasan gas lewat OGI | — | — |

## Semua 132 pasangan dalam satu kalimat

Setiap bagian memasangkan satu ide Chamber 2 dengan seluruh 11 opsi Chamber 3. **Peringkat 1 adalah tertinggi dari 132 pasangan.** Lihat laporan lengkap untuk skor, kelebihan, dan keterbatasan setiap pasangan. [Matriks evaluasi lengkap](04_evaluasi_132_kombinasi_chamber_2_dan_3.md#matriks-percobaan-konseptual-lengkap)

### C2-01 · Alarm gangguan sumur

Alarm sumur jadi masukan yang berguna jika ada bukti gangguan terkait emisi pada aset dan periode yang sama.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Kaitkan alarm sumur dengan histori flare tahunan. | 103 |
| C3-02 | Masukkan kehilangan produksi saat gangguan ke skenario intensitas karbon. | 57 |
| C3-03 | Uji urutan gangguan sumur lalu gangguan fasilitas dan flaring. | 56 |
| C3-04 | Agregasikan jumlah gangguan sumur untuk prediksi flaring bulanan. | 58 |
| C3-05 | Gunakan riwayat gangguan untuk menjadwalkan survei metana sumur. | 59 |
| C3-06 | Pakai alarm sumur untuk menyaring kandidat plume Sentinel-2. | 104 |
| C3-07 | Cocokkan gangguan sumur dengan plume hiperspektral. | 105 |
| C3-08 | Arahkan operator membawa kamera gas setelah alarm sumur. | 45 |
| C3-09 | Cocokkan alarm sumur dengan sensor metana di wellpad. | 14 |
| C3-10 | Tinjau selisih inventori saat periode gangguan sumur. | 102 |
| C3-11 | Periksa apakah flare padam saat sumur mengalami gangguan. | 106 |

### C2-02 · APD dan zona bahaya

Pemantauan zona kerja paling berguna saat menjadi bagian dari respons terhadap indikasi gas.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Gabungkan inspeksi APD dengan peta flare. | 125 |
| C3-02 | Tambahkan indikator APD pada skenario intensitas karbon. | 126 |
| C3-03 | Gunakan status zona dan APD saat tim merespons risiko trip. | 77 |
| C3-04 | Bandingkan pelanggaran APD dengan flare bulanan. | 127 |
| C3-05 | Masukkan batas akses zona ke jadwal survei metana. | 78 |
| C3-06 | Gabungkan CCTV APD dan Sentinel-2 untuk pemantauan umum. | 128 |
| C3-07 | Pasangkan APD dengan segmentasi plume hiperspektral. | 129 |
| C3-08 | Tampilkan temuan OGI beserta konteks zona kerja dari kamera. | 15 |
| C3-09 | Gabungkan alarm metana tetap dengan pemantauan okupansi zona. | 46 |
| C3-10 | Cocokkan data APD dengan inventori emisi. | 130 |
| C3-11 | Tampilkan zona akses ketika kamera mengindikasikan status flare abnormal. | 79 |

### C2-03 · Inspeksi korosi visual

Foto korosi dan video OGI bisa dipakai dalam satu kunjungan. Uji gabungan memerlukan pasangan data per komponen.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Gunakan histori flare sebagai konteks penjadwalan foto korosi. | 80 |
| C3-02 | Masukkan temuan kondisi aset ke skenario pemeliharaan dan intensitas karbon. | 81 |
| C3-03 | Kaitkan kondisi visual kompresor dengan risiko trip dan flaring. | 82 |
| C3-04 | Agregasikan hasil foto korosi dan histori flaring bulanan. | 107 |
| C3-05 | Gunakan indikasi visual korosi untuk memprioritaskan konfirmasi metana. | 16 |
| C3-06 | Gunakan peta plume Sentinel-2 untuk mengarahkan inspeksi foto. | 83 |
| C3-07 | Arahkan survei foto dari plume hiperspektral. | 84 |
| C3-08 | Gabungkan foto RGB korosi dan OGI di komponen yang sama. | 6 |
| C3-09 | Gunakan foto korosi untuk menilai kandidat sumber dari sensor metana. | 17 |
| C3-10 | Sertakan temuan korosi saat mengaudit selisih emisi. | 85 |
| C3-11 | Inspeksi kondisi fisik flare dan bandingkan dengan status video. | 60 |

### C2-04 · Risiko insiden pipa

Riwayat insiden membantu mengurutkan pemeriksaan. Estimasi risiko membutuhkan populasi segmen pembanding.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Gabungkan statistik insiden pipa dan peringkat lokasi flare. | 86 |
| C3-02 | Simulasikan emisi dan intensitas produksi akibat skenario insiden pipa. | 47 |
| C3-03 | Gunakan laporan insiden sebagai konteks gangguan pasokan ke kompresor. | 87 |
| C3-04 | Uji pola flaring bulanan setelah insiden jaringan. | 61 |
| C3-05 | Prioritaskan LDAR segmen pipa dengan riwayat insiden dan bukti plume. | 18 |
| C3-06 | Gunakan histori insiden untuk menyaring plume satelit dekat pipa. | 48 |
| C3-07 | Gabungkan insiden pipa dengan plume hiperspektral. | 49 |
| C3-08 | Urutkan segmen untuk OGI berdasarkan insiden dan konsekuensi. | 19 |
| C3-09 | Tempatkan sensor tetap di segmen menurut risiko, lalu kuantifikasi pelepasan. | 20 |
| C3-10 | Cocokkan pelepasan yang dilaporkan pada insiden dengan observasi. | 38 |
| C3-11 | Gunakan insiden pipa untuk memberi konteks status flare. | 108 |

### C2-05 · Tekanan pecah pipa terkorosi

Margin kekuatan pipa dan bukti pelepasan gas menjawab aspek risiko yang berbeda dan bisa mendukung satu prioritas inspeksi.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Sandingkan tekanan pecah pipa dan histori lokasi flare. | 109 |
| C3-02 | Masukkan skenario pelepasan setelah kegagalan pipa ke model intensitas karbon. | 44 |
| C3-03 | Kaitkan risiko pipa suplai dengan skenario trip kompresor dan flare. | 88 |
| C3-04 | Gabungkan tekanan pecah dengan flaring bulanan fasilitas. | 110 |
| C3-05 | Prioritaskan inspeksi pipa memakai margin integritas dan potensi metana. | 21 |
| C3-06 | Gunakan margin integritas saat memeriksa plume Sentinel-2 dekat pipa. | 89 |
| C3-07 | Gabungkan margin integritas dengan plume hiperspektral. | 90 |
| C3-08 | Gunakan OGI untuk konfirmasi emisi pada pipa berindikasi kerusakan. | 22 |
| C3-09 | Gabungkan margin struktural dan estimasi laju metana dari sensor. | 23 |
| C3-10 | Audit volume pelepasan pada skenario kegagalan pipa. | 62 |
| C3-11 | Gabungkan perkiraan tekanan pecah dengan klasifikasi video flare. | 131 |

### C2-06 · NLP laporan HSE

Narasi memberi konteks kejadian. Penilaian memerlukan catatan waktu, identitas aset, dan hasil yang bisa diverifikasi.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Kelompokkan catatan kejadian terkait flare lalu tinjau tren lokasi. | 50 |
| C3-02 | Ekstrak perubahan operasi dari laporan untuk skenario intensitas karbon. | 91 |
| C3-03 | Ekstrak urutan trip dan flaring dari catatan insiden. | 24 |
| C3-04 | Gunakan kejadian terkode sebagai fitur prakiraan flare bulanan. | 51 |
| C3-05 | Prioritaskan inspeksi metana dengan riwayat narasi kebocoran. | 25 |
| C3-06 | Gunakan narasi insiden untuk memverifikasi alert Sentinel-2. | 52 |
| C3-07 | Cocokkan deskripsi kejadian dengan plume hiperspektral. | 53 |
| C3-08 | Gabungkan log temuan OGI dan NLP untuk menyusun tiket LDAR. | 26 |
| C3-09 | Buat ringkasan alarm sensor, lalu ekstrak tindakan dari laporan teknisi. | 27 |
| C3-10 | Ekstrak laporan emisi lalu cocokkan dengan observasi independen. | 28 |
| C3-11 | Gunakan narasi untuk memberi label insiden pada video flare. | 63 |

### C2-07 · Diagnosis rod pump

Diagnosis rod pump bisa menambah konteks saat kru meninjau sumur. Data kartu dan sumber emisi berpasangan menjadi kendala.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Sandingkan diagnosis rod pump dengan histori flare lokasi. | 111 |
| C3-02 | Simulasikan dampak diagnosis pompa ke energi dan intensitas per barel. | 64 |
| C3-03 | Gunakan indikasi rod pump sebelum analisis trip kompresor. | 112 |
| C3-04 | Masukkan periode rod pump abnormal ke prakiraan flare bulanan. | 65 |
| C3-05 | Jadwalkan survei metana saat kunjungan diagnosis rod pump. | 92 |
| C3-06 | Gunakan plume Sentinel-2 untuk mengarahkan kunjungan rod pump. | 113 |
| C3-07 | Padukan plume hiperspektral dengan diagnosis rod pump. | 114 |
| C3-08 | Rekam OGI ketika kru memeriksa rod pump. | 66 |
| C3-09 | Kaitkan kondisi rod pump dengan rekaman metana wellpad. | 67 |
| C3-10 | Gunakan catatan diagnosis pompa sebagai lampiran audit emisi. | 115 |
| C3-11 | Gabungkan diagnosis kartu dan status flare di dashboard. | 132 |

### C2-08 · Kebocoran pipa dari tekanan atau akustik

Anomali tekanan atau akustik bisa memicu konfirmasi dengan OGI atau sensor metana.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Cocokkan dugaan kebocoran pipa dengan histori flare sekitar. | 93 |
| C3-02 | Konversi kebocoran terkonfirmasi menjadi skenario intensitas emisi. | 40 |
| C3-03 | Gunakan anomali tekanan jalur gas sebagai indikator gangguan menuju flare. | 68 |
| C3-04 | Tambahkan hasil deteksi pipa ke model flare bulanan. | 94 |
| C3-05 | Gunakan alarm tekanan atau akustik untuk memprioritaskan survei metana. | 7 |
| C3-06 | Gabungkan alarm tekanan dengan plume Sentinel-2 saat ada lintasan. | 29 |
| C3-07 | Gabungkan alarm tekanan dengan plume hiperspektral saat tersedia. | 30 |
| C3-08 | Gunakan alarm tekanan atau akustik untuk memicu konfirmasi OGI. | 8 |
| C3-09 | Deteksi anomali pipa lalu konfirmasi dan taksir laju dari sensor metana. | 5 |
| C3-10 | Cocokkan log alarm pipa dan estimasi pelepasan yang dilaporkan. | 31 |
| C3-11 | Pasangkan alarm pipa dengan video status flare setelah perubahan pasokan. | 95 |

### C2-09 · Anomali kompresor atau pompa

Trip, histori sensor, dan laju flare yang sinkron memberi jalur uji langsung untuk flaring nonrutin.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Gunakan histori anomali kompresor untuk konteks review flare tahunan. | 54 |
| C3-02 | Simulasikan dampak efisiensi dan kegagalan kompresor ke intensitas karbon. | 32 |
| C3-03 | Satukan prediksi trip kompresor dan penilaian risiko flaring nonrutin. | 4 |
| C3-04 | Gunakan jumlah anomali kompresor untuk prediksi volume flare bulanan. | 33 |
| C3-05 | Prioritaskan LDAR pada kompresor beranomali. | 34 |
| C3-06 | Kaitkan alarm kompresor dengan plume Sentinel-2 yang kebetulan teramati. | 69 |
| C3-07 | Gunakan plume hiperspektral guna meninjau alarm fasilitas kompresi. | 70 |
| C3-08 | Picu inspeksi OGI setelah alarm kompresor. | 9 |
| C3-09 | Gabungkan alarm kompresor dengan sensor metana di sekitar seal. | 10 |
| C3-10 | Cocokkan event kompresor, laporan, dan pengukuran metana. | 35 |
| C3-11 | Validasi efek gangguan kompresor melalui video flare. | 36 |

### C2-10 · Kegagalan ESP

Data daya, produksi, dan histori trip diperlukan untuk menilai kaitan ESP dengan emisi.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Gabungkan histori ESP dan flare tahunan. | 116 |
| C3-02 | Estimasi perubahan intensitas per barel dari kegagalan dan energi ESP. | 41 |
| C3-03 | Uji apakah trip ESP ikut memengaruhi kompresi dan flare. | 96 |
| C3-04 | Agregasikan downtime ESP sebagai prediktor flare bulanan. | 71 |
| C3-05 | Gabungkan rencana kunjungan ESP dan LDAR wellpad. | 97 |
| C3-06 | Gunakan deteksi satelit untuk menjadwalkan kunjungan terkait ESP. | 117 |
| C3-07 | Pasangkan plume hiperspektral dan histori ESP. | 118 |
| C3-08 | Tambahkan konfirmasi OGI saat kru merespons trip ESP. | 72 |
| C3-09 | Periksa sensor metana sekitar wellpad setelah alarm ESP. | 73 |
| C3-10 | Kaitkan laporan workover ESP dengan selisih inventori emisi. | 119 |
| C3-11 | Periksa status flare setelah trip ESP. | 120 |

### C2-11 · Deteksi dini well kick

Kejadian langka dan singkat menuntut log pengeboran serta bukti pelepasan gas yang bertimestamp.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Cocokkan insiden kick dan estimasi flare tahunan. | 121 |
| C3-02 | Tambahkan skenario emisi kejadian kick ke kajian intensitas. | 98 |
| C3-03 | Analisis respons penanganan gas dan flare setelah kick. | 42 |
| C3-04 | Gunakan indikator kick sebagai fitur flaring bulanan. | 122 |
| C3-05 | Jadwalkan inspeksi metana setelah insiden pengeboran terkonfirmasi. | 99 |
| C3-06 | Cari plume Sentinel-2 saat kejadian kick tercatat. | 123 |
| C3-07 | Cari plume hiperspektral setelah indikasi kick. | 124 |
| C3-08 | Gunakan OGI untuk dokumentasi kebocoran pascakejadian. | 74 |
| C3-09 | Gabungkan log pengeboran dan sensor metana untuk kajian pelepasan. | 43 |
| C3-10 | Cocokkan laporan kick dengan pengukuran untuk audit pelepasan. | 75 |
| C3-11 | Gunakan video flare untuk membaca fase penanganan gas setelah kejadian. | 55 |

### C2-12 · Deteksi pelepasan gas lewat OGI

OGI bisa dipakai untuk menilai klip secara langsung atau untuk mengonfirmasi indikasi dari satelit dan sensor tetap.

| Opsi C3 | Ringkasan ide gabungan | Peringkat |
|---|---|---:|
| C3-01 | Gunakan tren flare untuk merencanakan kunjungan OGI. | 100 |
| C3-02 | Masukkan taksiran kebocoran OGI ke skenario intensitas karbon. | 37 |
| C3-03 | Pakai OGI untuk verifikasi pelepasan ketika kompresor bermasalah. | 76 |
| C3-04 | Pakai temuan OGI untuk konteks prakiraan venting bulanan. | 101 |
| C3-05 | Gunakan histori plume untuk prioritas survei, lalu OGI untuk pemeriksaan lokal. | 2 |
| C3-06 | Gunakan Sentinel-2 sebagai penyaring wilayah dan OGI sebagai verifikasi. | 11 |
| C3-07 | Lokalisasi plume dengan hiperspektral lalu telusuri komponen memakai OGI. | 12 |
| C3-08 | Deteksi pelepasan dari video OGI lalu urutkan temuan berdasarkan kelas laju. | 1 |
| C3-09 | Gabungkan bukti visual OGI dengan sensor tetap untuk konfirmasi dan estimasi. | 3 |
| C3-10 | Cocokkan bukti OGI dan laporan emisi untuk membuka kasus audit LDAR. | 13 |
| C3-11 | Gunakan inspeksi OGI dan video api untuk membedakan indikasi pelepasan dan status flare. | 39 |
