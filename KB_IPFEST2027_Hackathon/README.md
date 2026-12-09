# Knowledge Base: IPFEST 2027 Hackathon (mitra case SLB)

Folder ini memetakan lomba, case, mitra case (SLB), tiga chamber, data yang bisa dipakai, dan konteks migas Indonesia. Tujuannya satu: membantu tim memilih masalah dan menulis abstrak penyisihan yang tenggatnya 5 Januari 2027 pukul 23.59 WIB.

Disusun 6 Desember 2026. Semua riset web mencerminkan keadaan sampai tanggal itu.

## Mulai dari sini

Urutan baca yang disarankan, dari yang paling ringkas:

1. [00_lomba_dan_case/01_peta_lomba.md](00_lomba_dan_case/01_peta_lomba.md): aturan, tanggal, penilaian, dan hal yang perlu dicermati.
2. [00_lomba_dan_case/02_peta_case_dan_chamber.md](00_lomba_dan_case/02_peta_case_dan_chamber.md): isi case dan tiga chamber.
3. [01_mitra_SLB/00_ringkasan_SLB.md](01_mitra_SLB/00_ringkasan_SLB.md): SLB dalam satu dokumen.
4. [06_sintesis_scope/01_peta_masalah_dan_scope_feasible.md](06_sintesis_scope/01_peta_masalah_dan_scope_feasible.md): masalah apa yang nyata dan mana yang bisa dikerjakan.
5. [06_sintesis_scope/02_shortlist_ide_per_chamber.md](06_sintesis_scope/02_shortlist_ide_per_chamber.md): kandidat ide per chamber beserta datanya.
6. [06_sintesis_scope/03_bank_angka_dan_sitasi.md](06_sintesis_scope/03_bank_angka_dan_sitasi.md): angka yang siap dikutip dan yang masih harus dicek.
7. [00_lomba_dan_case/03_template_abstrak_dan_checklist.md](00_lomba_dan_case/03_template_abstrak_dan_checklist.md): dipakai saat menulis dan sebelum mengumpulkan.

Catatan riset rinci di folder 01 sampai 05 dibuka saat butuh sumber, tautan, atau rincian.

## Isi folder

### 00_lomba_dan_case: lomba dan case

| Berkas | Isi |
|---|---|
| [01_peta_lomba.md](00_lomba_dan_case/01_peta_lomba.md) | Identitas acara, aturan, format dua babak, kriteria penilaian, tanggal, biaya, hadiah, kontak, risiko |
| [02_peta_case_dan_chamber.md](00_lomba_dan_case/02_peta_case_dan_chamber.md) | Rantai logika case, tiga chamber, hubungan bagian abstrak dengan penilaian |
| [03_template_abstrak_dan_checklist.md](00_lomba_dan_case/03_template_abstrak_dan_checklist.md) | Struktur template, batas kata, format tampilan, checklist kepatuhan |
| [04_riwayat_hackathon_dan_benchmark.md](00_lomba_dan_case/04_riwayat_hackathon_dan_benchmark.md) | Hackathon IPFEST 2026 (edisi pertama), lomba sejenis, pola pemenang, cara menulis abstrak |
| [sumber_asli/](00_lomba_dan_case/sumber_asli/) | Teks hasil ekstraksi booklet, invitation letter (bagian umum dan Hackathon), dan struktur template |

### 01_mitra_SLB: mitra case

| Berkas | Isi |
|---|---|
| [00_ringkasan_SLB.md](01_mitra_SLB/00_ringkasan_SLB.md) | Ringkasan satu dokumen: siapa SLB, bisnisnya, rekam jejak, rencana, masalah, dan ruang kosong per chamber |
| [01_profil_korporat_dan_strategi.md](01_mitra_SLB/01_profil_korporat_dan_strategi.md) | Sejarah, struktur divisi, keuangan sampai Q3 2026, strategi, akuisisi, sustainability, pesaing |
| [02_portofolio_digital_dan_AI.md](01_mitra_SLB/02_portofolio_digital_dan_AI.md) | Lumi, Tela, Delfi, Agora, OptiSite, Neuro, kemitraan AI, hasil terkuantifikasi, batas yang diakui SLB |
| [03_SLB_di_Indonesia.md](01_mitra_SLB/03_SLB_di_Indonesia.md) | Jejak di Indonesia, kontrak 2025–2026, studi kasus digital, lapangan mature, hubungan dengan kampus |
| [04_masalah_tantangan_dan_roadmap.md](01_mitra_SLB/04_masalah_tantangan_dan_roadmap.md) | Tantangan bisnis dan teknis SLB, masalah pelanggan beserta angkanya, target 2030 |
| [05_penutup_celah_riset_SLB.md](01_mitra_SLB/05_penutup_celah_riset_SLB.md) | Berita Juli–Desember 2026, tool emisi, fitur ML produk lain, pesaing, risk factors Form 10-K, celah Indonesia |

### 02 sampai 04: tiga chamber

Setiap chamber punya dua berkas dengan nama yang sama. Chamber 2 punya berkas tambahan [03_K3_SLB_mekanisme_realisasi_masalah.md](03_chamber2_asset_integrity/03_K3_SLB_mekanisme_realisasi_masalah.md) (9 Des 2026): kinerja K3 SLB vs IOGP, failure mode dominan, mekanisme vs realisasi, dan tiga kandidat masalah ML. Catatan kerjanya ada di `03_chamber2_asset_integrity/_kerja_K3_SLB/`. Uji kelayakan fusi narasi OSHA + cuaca untuk kandidat K1 ada di [04_K1_fusi_narasi_konteks.md](03_chamber2_asset_integrity/04_K1_fusi_narasi_konteks.md), skripnya di `_kerja_K1/`. Modul rekomendasi barrier dari data penegakan OSHA (arsip DataLumos 100441) ada di [05_K1_rekomendasi_barrier.md](03_chamber2_asset_integrity/05_K1_rekomendasi_barrier.md).

| Folder | `01_lanskap_teknis_dan_kandidat_masalah.md` | `02_katalog_dataset.md` |
|---|---|---|
| [02_chamber1_upstream](02_chamber1_upstream/) | Well log, drilling, produksi: workflow konvensional, ML terkini, 12 kandidat masalah | Volve, FORCE 2020, SPWLA, Utah FORGE, data regulator, akses data Indonesia, top-10 |
| [03_chamber2_asset_integrity](03_chamber2_asset_integrity/) | Predictive maintenance, pipa dan korosi, inspeksi visual, early warning, unsafe acts, 12 kandidat masalah | Petrobras 3W, data rotating equipment, citra korosi dan retak, PPE, data insiden, top-10 |
| [04_chamber3_low_carbon](04_chamber3_low_carbon/) | Metana, flaring dan venting, carbon intensity, regulasi, 11 kandidat masalah | VIIRS, World Bank GGFR, Climate TRACE, benchmark metana, OPGEE, cakupan Indonesia, top-10 |

### 05_konteks_indonesia

| Berkas | Isi |
|---|---|
| [01_industri_migas_indonesia.md](05_konteks_indonesia/01_industri_migas_indonesia.md) | Produksi dan target, aset mature, pengeboran, biaya, keselamatan, emisi, digital, akses data, lima fakta terkuat per chamber |
| [02_angka_kunci_per_chamber_dan_preseden_2026.md](05_konteks_indonesia/02_angka_kunci_per_chamber_dan_preseden_2026.md) | Tabel angka per chamber dengan status verifikasi, metana Indonesia dari IEA, preseden Hackathon 2026 |

### 06_sintesis_scope

| Berkas | Isi |
|---|---|
| [01_peta_masalah_dan_scope_feasible.md](06_sintesis_scope/01_peta_masalah_dan_scope_feasible.md) | Peta masalah per chamber, perbandingan chamber, hal di luar scope, pelajaran dari edisi 2026 |
| [02_shortlist_ide_per_chamber.md](06_sintesis_scope/02_shortlist_ide_per_chamber.md) | Kandidat ide terkuat per chamber, peringkat lintas chamber, pertanyaan terbuka |
| [03_bank_angka_dan_sitasi.md](06_sintesis_scope/03_bank_angka_dan_sitasi.md) | Angka siap kutip, angka yang perlu dicek ulang, angka yang tidak ditemukan |

## Cara membaca status verifikasi

Setiap catatan riset menandai asal tiap klaim. Tandanya berbeda antar berkas karena ditulis terpisah. Legenda lengkap ada di bagian atas tiap berkas. Ringkasnya:

| Arti | Tanda yang dipakai |
|---|---|
| Halaman sumber dibuka dan angkanya dibaca | `[V]`, `[T]`, `[V-LP]`, `[page-read]`, `[TERVERIFIKASI]`, `[terverifikasi]` |
| Hanya dari cuplikan hasil pencarian atau sumber sekunder; halaman primer belum dibuka | `[S]`, `[C]`, `[snippet]`, `[SNIPPET]`, `[cuplikan]`, `[V-2nd]` |
| Belum terverifikasi: dari cuplikan yang halamannya gagal dibuka, atau dari ingatan model | `[I]`, `[M]`, `[TV]`, `[BELUM TERVERIFIKASI]`, `[BELUM DIVERIFIKASI]`, `[belum terverifikasi]` |
| Hasil hitungan dari angka bersumber | `[hitungan]`, "(turunan)" |
| Berkas panitia di folder ini | `[L]` |

Satu pengecualian: di [03_chamber2_asset_integrity/01_lanskap_teknis_dan_kandidat_masalah.md](03_chamber2_asset_integrity/01_lanskap_teknis_dan_kandidat_masalah.md), `[V]` berarti klaim vendor, bukan "terverifikasi".

Aturan pakai untuk abstrak: kutip hanya klaim yang sumbernya sudah dibuka, dan buka sendiri tautannya sebelum dikutip. Klaim dari cuplikan atau ingatan dipakai sebagai petunjuk arah, bukan sebagai kutipan.

## Batasan knowledge base ini

- Kuota pencarian web sempat habis di tengah riset. Celah yang tersisa dicatat di blok "Gaps" tiap berkas, tidak diisi dengan tebakan.
- Beberapa situs menolak akses otomatis (investor SLB, sebagian halaman IEA, PHMSA, BSEE, beberapa media Indonesia). Faktanya ditandai belum terverifikasi.
- Hampir semua angka hasil produk SLB adalah klaim SLB sendiri. SLB mempublikasikan penghematan waktu, jarang metrik akurasi.
- Tidak ada dataset yang diunduh dan tidak ada model yang dijalankan. Katalog dataset berisi tautan, lisensi, ukuran, dan penilaian kesiapan dari dokumentasi masing-masing.
- Case final, dataset final, dan nama juri belum diumumkan.
- Angka akhir tahun 2026 (lifting, investasi, insiden) baru terbit sekitar Januari 2027.

## Yang perlu dilakukan tim

1. Konfirmasi ke panitia: nama tim yang memuat singkatan fakultas, tanggal rilis case final, dan batas jumlah lampiran. Rinciannya di [01_peta_lomba.md](00_lomba_dan_case/01_peta_lomba.md) bagian 9.
2. Cek email ketua tim dan Instagram @ipfest27 untuk Online Preliminary Technical Meeting 11 Desember 2026.
3. Pilih chamber dan masalah memakai [06_sintesis_scope/](06_sintesis_scope/).
4. Unduh dataset pilihan dan jalankan model dasar untuk mengisi "preliminary findings".
5. Buka ulang setiap sumber yang akan dikutip.
