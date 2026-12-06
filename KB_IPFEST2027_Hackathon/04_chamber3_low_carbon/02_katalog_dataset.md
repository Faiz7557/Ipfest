# Katalog Dataset Terbuka untuk ML Manajemen Emisi Migas (Chamber 3, IPFEST 2027)

> STATUS: DRAF LENGKAP v3 (2026-12-06). Bagian 1-2 ditulis pertama (framing flaring dan carbon intensity berperingkat tertinggi), lalu 3-8.
> Konvensi tag: **[V]** = diverifikasi dengan membuka landing page/API pada 2026-12-06 (file dataset TIDAK diunduh, jadi isi kolom dan baris di dalam file belum diperiksa kecuali disebut). **[S]** = hanya dari snippet hasil pencarian, belum dibuka. **[M]** = dari ingatan/pengetahuan umum, belum dibuka. Ukuran, lisensi, dan cakupan Indonesia yang tidak terkonfirmasi ditulis "tidak terverifikasi", bukan ditebak.
> Kuota v3: 9 WebSearch (batas 20) dan sekitar 38 panggilan alat (batas 45). Catatan: v3 menulis ulang isi checkpoint 1-2 ke dalam struktur Bagian 1-8 (lihat Lampiran A).
> Struktur: 1 Flaring, 2 Carbon Intensity, 3 Metana (benchmark + plume), 4 Sensing darat/controlled release, 5 Inventori/infrastruktur, 6 Indonesia, 7 Tautan mati, 8 Perbandingan + top-10 + pairing + APA.
> Skala readiness (1-5): 5 = bisa dipakai besok (akses langsung, ukuran kecil, label jelas, lisensi jelas); 3 = perlu registrasi/ukuran besar/pra-pemrosesan; 1 = akses tertutup atau tidak ada label.

---

# BAGIAN 1. FLARING

## Takeaway
- Untuk proyek 4 minggu dengan data Indonesia, **VIIRS Nightfire annual flare site records (Zenodo, EOG)** adalah dataset flaring terbaik: kecil (27.8 MB), per-site, 2012-2025, dan Indonesia punya 237-298 site aktif per tahun [V]. Sinyalnya tahunan, bukan harian, sehingga tugas ML yang realistis adalah forecasting volume per-site/tahunan dan klasifikasi persistensi, bukan prediksi operasional per jam.
- File World Bank GGFR/GFMR (Excel, per negara dan per lokasi flare, 2012-2025) berasal dari sumber satelit yang sama dan dikalibrasi ke Cedigaz; cocok sebagai pembanding dan sitasi resmi [V halaman; isi file tidak dibuka].
- Dataset regulator (Alberta ST60B, North Dakota, NSTA) adalah satu-satunya jalur ke label flaring/venting **operasional** yang dilaporkan operator, tetapi tidak ada yang mencakup Indonesia. Gunakan hanya sebagai sumber latih untuk transfer learning/validasi metode, dengan keterbatasan itu dinyatakan eksplisit.
- Tidak ditemukan dataset publik berlabel untuk flare image/video (segmentasi api flare) maupun precursor operasional (compressor trip, process upset) yang jelas terkait migas; hanya analog (Shell compressor trips challenge, MetroPT).

## Cited Findings

### 1.1 VIIRS Nightfire (Earth Observation Group, Payne Institute, Colorado School of Mines)
- **Owner**: Earth Observation Group (EOG), Payne Institute for Public Policy, Colorado School of Mines. **Landing**: https://eogdata.mines.edu/products/vnf/ ; produk flare global https://eogdata.mines.edu/products/vnf/global_gas_flare.html [V]
- **Produk (halaman VNF)** [V]: (a) nightly VNF per satellite pass, versi V4.0 (terbaru), V3.5 (eksperimental), V3.0 (operasional), V2.1 (arsip NOAA); format CSV penuh dan "ezCSV" (subset kolom inti), gzip, plus KMZ untuk Google Earth; (b) Annual Global Gas Flare Analysis; (c) 2020 Gas Flare Global Catalog (web map). Halaman tidak menjelaskan produk bulanan; tidak menyebut tahun mulai nightly (hanya bahwa M11 malam tersedia sejak Des 2017).
- **Syarat akses** [V]: sejak 10 Januari 2025 semua data VNF di bawah **VIIRS Nightfire Data Use License**; pengguna harus menyetujui dan mengajukan lisensi lewat halaman lisensi Payne Institute; akses lewat VNF Subscriber Portal. Halaman tidak menyebut token. Konsekuensi: data nightly bukan "unduh langsung"; siapkan waktu untuk persetujuan lisensi (belum diuji berapa lama).
- **Annual flare site records MYC25Q4** (dari checkpoint 1-2, [V]): Zenodo DOI 10.5281/zenodo.23091822, lisensi CC BY-NC 4.0, 27,229 upstream flare site x 14 tahun (2012-2025), `annual_flare_site_records.csv` 27.8 MB. Record Zenodo: https://zenodo.org/records/23091822.
- **Indonesia** [V dari data yang ditanam di landing page]: ISO3 `IDN`, 237-298 site aktif/tahun; `bcm` 1.875 (2012), 0.811 (2020), 0.838 (2023), 0.866 (2024), 0.794 (2025); pembanding `bcm_cedigaz` 3.058 (2012) s.d. 1.711 (2025); `clear_fraction` hanya 0.11-0.36 (tutupan awan tinggi). Seri bulanan tingkat negara tidak tersedia untuk Indonesia (hanya Russia, Iraq, Venezuela, Libya, Iran).
- **Referensi metode**: Elvidge, Zhizhin, Hsu, Baugh (2013), Remote Sensing 5(9), 4423-4449 [V, tertera di halaman].
- **ML tasks**: forecasting volume per-site (panel 27k x 14), deteksi anomali/perubahan (site baru, site padam), klasifikasi persistensi (flare rutin vs intermiten), estimasi koreksi cloud-gap memakai `clear_fraction`. 
- **Quality issues**: gap 2012 vs 2020 antara `bcm` (satelit) dan `bcm_cedigaz` pada Indonesia sangat besar (ratio ~0.6 sampai 0.5), jadi kalibrasi dan cloud-bias harus dibahas; hanya deteksi malam hari; tidak membedakan flare vs venting; tutupan awan Indonesia rendah-clear-fraction; CC BY-NC (bukan komersial, sesuai untuk hackathon tetapi catat).
- **Readiness: 5** (annual CSV), **2** (nightly VNF, karena lisensi).

### 1.2 World Bank GGFR / GFMR
- **Owner**: Global Flaring and Methane Reduction Partnership (GFMR; sebelumnya GGFR), World Bank. **Landing**: https://www.worldbank.org/en/programs/gasflaringreduction/global-flaring-data [V]
- **File** [V]: dua file Excel 2012-2025: (1) "Flare Volume and Flaring Intensity Estimates by Economy"; (2) "Flare Volume Estimates by Individual Flare Location". Nama kolom TIDAK tercantum di halaman dan file tidak dibuka. PDF pendamping: Global Gas Flaring Tracker (edisi Juni 2026 untuk data 2025, Juli 2025, Juni 2024, Mar 2023, Mei 2022, Apr 2021, 2020), "Methodology for Determining Flare Volumes from Satellite Data", "GFMR Gas Flaring Definitions".
- **Sumber data** [V]: volume flare dari NOAA, Payne Institute (Colorado School of Mines), World Bank/GFMR; produksi minyak dari EIA (hanya crude+lease condensate); impor dari UN Comtrade. Intensitas flaring = volume per barel minyak, sehingga langsung terkait framing carbon intensity.
- **Lisensi**: halaman landing TIDAK menyatakan lisensi atau sitasi atau DOI [V]. Katalog World Bank (https://datacatalog.worldbank.org/search/dataset/0037743) menyebut CC BY 4.0, tetapi entri katalog itu usang (hanya 2017-2021, metadata terakhir diperbarui 18 Jan 2023, tanpa DOI) [V]. Perlakuan: kutip CC BY 4.0 dengan catatan "dari katalog lama; konfirmasi ke GFMR".
- **Indonesia**: di halaman, Indonesia hanya muncul sebagai studi kasus regulasi, bukan di data [V]. Baris Indonesia di file Excel sangat mungkin ada (sumber satelit sama dengan EOG) tetapi **tidak terverifikasi** karena file tidak dibuka.
- **ML tasks**: forecasting volume/intensitas per negara (panel pendek, 14 tahun), pembanding target untuk 1.1. **Quality**: panel country-level kecil (sedikit sampel); estimasi satelit, bukan pengukuran.
- **Readiness: 4**.

### 1.3 SkyTruth Flaring
- **Owner**: SkyTruth. **Landing**: https://skytruth.org/flaring/ ; peta: flaring.skytruth.org [V halaman]. Peta publik gratis (frekuensi dan volume); halaman menyebut "free public map and datasets" tanpa format unduhan, tanpa sumber (rujukan ke halaman Methods yang tidak dibuka), tanpa lisensi; update terakhir menambah data tahunan 2024 (Agustus 2025); tahun awal tidak disebut [V]. Tidak ada klaim cakupan Indonesia (satu-satunya analisis regional: Niger Delta) [V].
- **Catatan**: kemungkinan besar turunan VIIRS yang sama (inferensi, [M]); jangan dipakai sebagai sumber independen. **Readiness: 2** (format unduhan tidak terkonfirmasi). Tag: **[V parsial]**.

### 1.4 Data regulator
| Regulator | Data | Status verifikasi | Catatan |
|---|---|---|---|
| Alberta AER **ST60B** (Upstream Petroleum Industry Emissions Report) | Ringkasan volume flared dan vented per sektor, solution gas conserved; ranking operator per volume flared/vented/produksi. Tahun: 2015-2019 (ZIP gabungan), 2020, 2021, 2022, 2023, 2024, 2025 (file ST60-B-2026.xlsx, raw data) | [V] https://www.aer.ca/providing-information/data-and-reports/statistical-reports/st60b | PDF + XLSX (2025), ZIP untuk tahun lama; beberapa label tahun tidak cocok dengan nama file (mis. "2021" = ST60B_2022.zip); lisensi TIDAK dinyatakan (hanya "© Alberta Energy Regulator 2026", tautan Copyright and Disclaimer tidak dibaca); tidak menyebut incineration; tahunan |
| North Dakota DMR (Oil and Gas Division) | Statistik bulanan produksi gas, gas capture; pers "Director's Cut" memuat target gas capture | [S] ; fetch langsung ke https://www.dmr.nd.gov/oilgas/stats/statisticsvw.shtml gagal (ECONNREFUSED); hasil pencarian menunjuk varian `.asp`: https://dmr.nd.gov/oilgas/stats/statisticsvw.asp dan https://www.dmr.nd.gov/oilgas/mprindex.asp | File "historical monthly gas production and sales" kemungkinan sumber flaring (EIA memakainya) tetapi file flared-volume spesifik tidak terkonfirmasi; sebagian laporan tidak lagi diperbarui; format dominan PDF |
| Texas RRC | Produksi bulanan minyak/gas per lapangan, produksi lepas pantai, historical sejak 1935 | [V halaman produksi] https://www.rrc.texas.gov/oil-and-gas/research-and-statistics/production-data/ | Halaman TIDAK menyebut dataset flaring/venting, format, atau lisensi; halaman "Data Sets Available for Downloading" tidak dibuka. Jangan klaim ada data flaring RRC terbuka |
| UK NSTA | Laporan Emissions Monitoring Report (EMR) tahunan dengan lampiran tabel; data produksi/emisi via Open Data Hub https://open-data-ukcs-transition.hub.arcgis.com/search ; data aset GHG dari EEMS; daftar aset flaring rutin | [V] halaman data centre (tema Wells, Production, Seismic, Infrastructure, Fields, Exploration, Licences); [S] sisanya | URL `/data-centre/data-and-reports/flaring-and-venting/` 404; nama dataset flaring/venting per-field dan lisensi (OGL?) TIDAK terkonfirmasi |
| Norwegia (Sodir/Norwegian Offshore Directorate) | Factpages lapangan, produksi, emisi | [S: pencarian tidak menemukan] ; https://www.sodir.no/en/facts/data-and-services/ 403 | Tidak terverifikasi; lisensi (NLOD) hanya dari ingatan [M] |

- **Indonesia**: tidak ada satu pun regulator di atas yang mencakup Indonesia. Pelaporan flaring Indonesia (SKK Migas/Ditjen Migas) tidak ditemukan sebagai dataset terbuka (lihat Bagian 6).
- **ML tasks**: prediksi volume flared dari produksi/gas-oil ratio per operator-tahun (ST60B), analisis intensitas, klasifikasi operator berintensitas tinggi. **Quality**: agregasi tahunan, tidak ada sensor operasional; kondisi regulasi (Alberta, ND) berbeda dari Indonesia.
- **Readiness**: ST60B **3**; ND **2**; Texas **1** (untuk flaring); NSTA **2**; Sodir **1**.

### 1.5 Flare image/video sets dan precursor operasional
- Tidak ditemukan dataset publik berlabel citra/video flare (segmentasi api, estimasi combustion efficiency) dari pencarian dan fetch yang dilakukan. **[Tidak ditemukan; bukan berarti tidak ada]**.
- **Precursor operasional** (compressor trip, process upset) [S]: tidak ditemukan dataset publik berlabel upset pada plant migas. Analog terdekat: (a) **Shell compressor trips challenge**: https://github.com/aihack20/shell_challenge, time series kompresor tekanan rendah, 131,904 baris x 405 kolom, tanpa periode shutdown (cleaned); lisensi dan keberlanjutan akses TIDAK terverifikasi; (b) **MetroPT-3 (UCI)**: DOI 10.24432/C5VW3R, CC BY 4.0, 15 sinyal kompresor kereta, Feb-Agu 2020, laporan kegagalan terpisah (kompresor udara kereta, bukan migas); (c) MetroPT2 (Zenodo 7766691). Semuanya hanya analog domain.
- **Gap besar**: label "flaring event" operasional per jam tidak tersedia publik di mana pun; untuk Indonesia hanya mungkin lewat kemitraan SLB/operator.

## Gaps (Bagian 1)
1. Kolom dan baris Indonesia di file Excel World Bank belum diperiksa (butuh unduhan; belum dilakukan sesuai aturan).
2. Lisensi World Bank (CC BY 4.0 di katalog lama vs tidak dinyatakan di halaman), ST60B, SkyTruth, NSTA tidak terkonfirmasi.
3. Dataset flaring per-jam/per-hari berlabel dengan parameter operasional: tidak ditemukan.
4. Waktu persetujuan lisensi VNF nightly tidak diketahui.
5. Texas RRC: ada atau tidaknya data flaring/venting terbuka belum terjawab.

---

# BAGIAN 2. CARBON INTENSITY (CI) PER BARREL

## Takeaway
- Tidak ada dataset CI per-lapangan yang sekaligus terbuka bebas, terunduh massal, dan memuat label ground-truth. Yang ada adalah **hasil model** (OPGEE/OCI+/Masnadi), bukan pengukuran. Konsekuensi untuk abstrak: framing "CI monitoring/forecasting" harus diposisikan sebagai surrogate model atas keluaran OPGEE atau pelacakan emisi aset, bukan validasi terhadap CI terukur.
- Untuk Indonesia: **RMI OCI+** punya 7 aset modeled (Minas, Duri, Banyu Urip, Suban, Senoro Toili, Tangguh, Peciko) [V] dan **Climate TRACE** punya aset migas Indonesia lewat API tanpa autentikasi [V]. Keduanya punya batas: OCI+ berhak cipta penuh dan melarang scraping; Climate TRACE menyembunyikan aktivitas/faktor emisi ("license restricted") dan berkonfiden rendah.
- OPGEE v3.0b adalah jalur reproducible yang paling bisa dipertanggungjawabkan: model terbuka, bisa dijalankan sendiri dengan input lapangan yang disimulasikan atau dari literatur publik.

## Cited Findings

### 2.1 OPGEE (Oil Production Greenhouse gas Emissions Estimator)
- **Owner**: Stanford Environmental Assessment and Optimization group (Brandt) . **Landing**: https://eao.stanford.edu/research-project/opgee-oil-production-greenhouse-gas-emissions-estimator [V checkpoint 2].
- **Versi**: v3.0b (14 Mei 2022), Excel XLSM via Google Drive + dokumentasi PDF; repo dev `arbrandt/OPGEE` (beta, "Do not cite"); versi Excel terbaru disebut di halaman EAO mengarah ke https://github.com/RMI/ogsi_OPGEE_excel . Pada 2026-12-06 URL itu (dibuka langsung) mengembalikan **404** [V], jadi lokasi Excel terbaru tidak terkonfirmasi; gunakan landing EAO. 
- **Input**: parameter lapangan (produksi minyak, GOR, WOR, kedalaman, API gravity, metode recovery, flaring/venting rate, steam-oil ratio, dll.) [M, dari pengetahuan umum OPGEE; daftar lengkap tidak diperiksa]. **Output**: CI total dan per tahap (gCO2e/MJ). Lisensi: tidak terverifikasi (open-source/academic [M]). DOI: tidak ada yang terverifikasi.
- **ML tasks**: surrogate regression (parameter lapangan -> CI) dengan membangkitkan sampel lewat OPGEE (data sintetis, label jelas); analisis sensitivitas dan SHAP; forecasting CI dengan skenario penurunan flaring/venting. **Quality**: label = keluaran model, bukan ukuran; asumsi default Indonesia tidak diperiksa; Excel makro sulit diotomasi (butuh Windows Excel).
- **Readiness: 3**.

### 2.2 Masnadi et al. 2018 (Science)
- Masnadi, M. S., et al. (2018). Global carbon intensity of crude oil production. Science 361(6405), 851-853. DOI 10.1126/science.aar6859 [V checkpoint 2]. Accepted manuscript di OSTI: https://www.osti.gov/pages/biblio/1485127 [V]. science.org mengembalikan 403 untuk akses otomatis.
- **Isi** [S]: estimasi CI tahun 2015 untuk 8,966 lapangan on-stream di 90 negara (~98% produksi crude+kondensat 2015), data dari ~800 referensi (SM 1.4.1, 1.4.4, tabel S17), kurva CI tingkat lapangan (fig. S19) dan "Results Data Excel file" sebagai Supplementary Materials. Lokasi file spreadsheet tidak terkonfirmasi; rata-rata 10.3 g CO2e/MJ [S]. Cakupan Indonesia: **tidak terverifikasi** (kemungkinan ada karena 90 negara, tetapi daftar negara tidak dilihat).
- **Lisensi**: suplemen jurnal (hak cipta Science/AAAS; ketentuan tidak diperiksa). **Quality**: snapshot 2015 (usang), satu tahun saja sehingga tidak bisa untuk forecasting temporal; bisa untuk cross-sectional regression. **Readiness: 2**.

### 2.3 RMI OCI+ (Oil Climate Index plus Gas)
- **Owner**: RMI. **Landing**: https://ociplus.rmi.org/ ; negara Indonesia https://ociplus.rmi.org/supply-chain/country/IDN ; metodologi https://ociplus.rmi.org/methodology ; terms https://ociplus.rmi.org/about/termsofuse [V checkpoint 2].
- **Isi**: v3.1.0 (update terakhir 5 Des 2026), >500 upstream field tahun 2023 (~70% produksi global), banner "includes 2025 results". Indonesia: 7 modeled assets + IDN Average; upstream methane intensity 1.04 kgCH4/boe, total 1.32 kgCH4/boe; "Flare Rate: High Flare". Menu "download data" (CSV).
- **Lisensi/syarat**: "All rights reserved"; dilarang scraping otomatis; sitasi wajib "RMI, Oil Climate Index plus Gas Model v.2.1.0, 2025" (catatan: versi di sitasi 2.1.0 vs situs v3.1.0 perlu dikonfirmasi). Input produksi lapangan proprietary.
- **ML tasks**: cross-sectional CI/methane-intensity benchmark; fitur pembanding untuk Indonesia (7 aset). **Quality**: n kecil untuk Indonesia (7), hasil model; download manual saja. **Readiness: 3** (unduh manual CSV, bukan untuk redistribusi).

### 2.4 Climate TRACE (oil and gas asset-level)
- **Owner**: Climate TRACE coalition. **Landing**: https://climatetrace.org/data [V].
- **Akses** [V]: Download tool (per negara/sektor atau query kustom), paket zip, GeoPackage batas wilayah, **Public API (beta)** (cari aset per sektor/pemilik/lokasi, detail aset), **Google BigQuery** `trace-data-383422.climate_trace`, geospatial resolusi tinggi atas permintaan. Rilis 5.13.0 (diumumkan 24 Nov 2026), data bulanan hingga September 2026. Format tabel utama tidak dinyatakan; tahun mulai tidak dinyatakan. Lisensi: "licensed Creative Commons 4.0" (varian CC BY? tidak dinyatakan eksplisit; periksa data guide PDF) [V].
- **Indonesia** [V checkpoint 2]: API v6/v7 tanpa autentikasi; subsektor `oil-and-gas-production`, `oil-and-gas-refining`, `oil-and-gas-transport`; contoh aset `Indonesia_OtherBasins_OtherResources` (NativeId `RMI84001462`, pemilik a.l. PT Pertamina EP); `EmissionsQuantity` ada tetapi Activity/EmissionsFactor/Capacity = "license restricted", confidence "low"/"very low". Contoh: https://api.climatetrace.org/v6/assets?countries=IDN&subsectors=oil-and-gas-production&limit=3 ; https://api.climatetrace.org/v7/definitions/subsectors .
- **ML tasks**: panel emisi aset-bulan, forecasting emisi, klasifikasi/clustering aset, deteksi anomali; **tidak** cocok untuk CI per barrel karena produksi (activity) dibatasi. **Quality**: banyak nilai turunan dari model/proxy; confidence rendah di Indonesia; API beta berubah (v6 vs v7).
- **Readiness: 4** (akses terbuka, Indonesia ada), tetapi nilai ilmiah label terbatas.

### 2.5 Norwegia dan UK (emisi tingkat lapangan)
- **Norwegia (Sodir / Miljødirektoratet)**: tidak terverifikasi. Pencarian tidak menemukan halaman Sodir untuk emisi lapangan; https://www.sodir.no/en/facts/data-and-services/ mengembalikan 403 [V]. Jangan dikutip sampai dibuka manual di browser.
- **UK NSTA**: EMR tahunan (PDF dengan tabel lampiran), metodologi intensitas fasilitas memakai data EEMS dan produksi (https://www.nstauthority.co.uk/media/xapbqieh/emr-2025-methodology.pdf) [S]; laporan EMR 2024 https://www.nstauthority.co.uk/media/nugh4i0q/emissions-monitoring-report-2024.pdf [S]. Data mentah per-fasilitas via Open Data Hub: dataset spesifik tidak terkonfirmasi. 
- Berguna untuk **validasi metode** (intensitas per fasilitas offshore); tidak mencakup Indonesia. **Readiness: 2**.

### 2.6 CARB crude CI tables
- https://ww2.arb.ca.gov/resources/documents/lcfs-crude-oil-life-cycle-assessment : 403 via WebFetch, dan dari jaringan Indonesia CloudFront menyatakan "configured to block access from your country" [V checkpoint 2]. Akibatnya **tidak bisa diakses dari Indonesia tanpa VPN**; tidak diverifikasi isinya. Berisi nilai CI crude berbasis OPGEE untuk LCFS (dari ingatan [M]; tidak diverifikasi). **Readiness: 1** untuk tim ini; gunakan Masnadi/OPGEE sebagai gantinya.

## Gaps (Bagian 2)
1. Tidak ada CI terukur (ground truth) per-lapangan; semua adalah keluaran model.
2. Lokasi file Excel OPGEE terbaru tidak terkonfirmasi (repo RMI 404).
3. Daftar negara/lapangan Indonesia dalam Masnadi 2018 tidak diperiksa; Science suplemen tidak bisa dibuka otomatis.
4. Lisensi Climate TRACE (varian CC 4.0) dan format paket zip perlu dicek di data guide.
5. Dataset emisi lapangan Norwegia dan UK belum terkonfirmasi; CARB tidak dapat diakses dari Indonesia.
6. Produksi per lapangan Indonesia (penyebut CI) tidak terbuka dalam bentuk dataset (lihat Bagian 6).

---

# BAGIAN 3. METANA: BENCHMARK ML DAN DATA PLUME

## Takeaway
- Semua benchmark berlabel (STARCOP, MHS, METER-ML, CH4Net, MARS-S2L, MethaneS2CM) berukuran 10-100 GB dan kebanyakan **non-komersial**; hanya METER-ML (CC BY 4.0) dan Stanford controlled-release (CC BY 4.0) yang bebas. Untuk 4 minggu, subset kecil (STARCOP `train_easy` 9 GB + test 5.6 GB; MethaneS2CM 16.1 GB) layak; MHS (>10 TB) tidak.
- **Tidak ada benchmark berlabel yang terbukti memuat Indonesia.** METER-ML hanya AS [V]. MARS-S2L membawa label negara (sehingga Indonesia mungkin ada), tetapi jumlah plume Indonesia **tidak terverifikasi**. Cakupan geografis satelit global (TROPOMI, EMIT 54N-54S) mencakup Indonesia secara geometris, tetapi ketersediaan plume terdeteksi di Indonesia tidak diperiksa.
- Metana satelit di tropis basah (awan, kanopi, laut gelap) adalah risiko utama; sebut sebagai keterbatasan.

## Cited Findings (semua [V] checkpoint 1 kecuali ditandai)

| Dataset | Owner/landing | DOI | Lisensi | Akses | Ukuran/format | Isi/waktu | Task | Isu mutu | R |
|---|---|---|---|---|---|---|---|---|---|
| **STARCOP** | Zenodo https://zenodo.org/records/7863343 (Ruzicka et al.) | 10.5281/zenodo.7863343; paper 10.1038/s41598-023-44918-6 | CC BY-NC 4.0 | Langsung, tanpa registrasi | 60.8 GB total (test 5.6 GB, train_easy 9.0 GB, 5 bagian train_remaining 9.0-9.4 GB, CSV indeks) | AVIRIS-NG + simulasi WorldView-3, mask plume | Segmentasi plume | Cakupan geografis (AS) dan Indonesia tidak terverifikasi; ukuran besar | 4 |
| **Methane Hot Spots (MethaneMapper)** | UCSB-VRL, GitHub mhs_dataset | tidak ada | "UCSB license" | Google Form lalu SFTP | >10 TB | >1200 flight line AVIRIS-NG, >4000 plume site, 2015-2022 | Deteksi hiperspektral | Terlalu besar; akses manual | 1 |
| **METER-ML** | Stanford ML Group https://stanfordmlgroup.github.io/projects/meter-ml/ ; Zenodo 6911013 | di record Zenodo (tidak dicatat) | CC BY 4.0 | Langsung | 111.2 GB; 86,599 citra (train 85,066 / valid 515 / test 1,018), NAIP + Sentinel-1 + Sentinel-2 | 6 kelas fasilitas + negatif, AS saja | Klasifikasi fasilitas | AS saja, bukan plume | 3 |
| **CH4Net** | HF `av555/ch4net`; kode https://github.com/annavaughan/CH4Net | 10.57967/hf/2117 | cc-by-nc-nd-4.0 (kode MIT) | GATED (bagikan info akun HF) | 9.76 GB | Sentinel-2 plume, README kosong | Segmentasi plume | README kosong, ND tidak boleh turunan | 3 |
| **MARS-S2L** | UNEP IMEO https://huggingface.co/datasets/UNEP-IMEO/MARS-S2L | 10.57967/hf/5879 | CC BY-NC-SA 4.0 | Tidak gated | 96 GB; ~87,000 pasangan citra S2/Landsat 200x200 GeoTIFF; >5,600 plume terverifikasi | Label: mask, flux rate kg/h, sektor, negara | Segmentasi, regresi laju emisi | Indonesia: ada atau tidak tidak diperiksa | 3 |
| **MethaneS2CM** | HF H1deaki/MethaneS2CM | tidak dicatat | CC-BY-NC-4.0 | Tidak gated | 16.1 GB, patch 32x32, label Carbon Mapper | Sentinel-2 | Klasifikasi/segmentasi | Patch kecil, label turunan Carbon Mapper | 4 |
| **Project Eucalyptus (Orbio Earth)** | https://github.com/Orbio-Earth/Project-Eucalyptus | tidak ada | "research and non-commercial use" | Langsung | Model + notebook + toolkit plume sintetis | Sentinel-2, Landsat 8/9, EMIT | Detection, simulasi plume | Lisensi non-komersial | 3 |
| **Synthetic S2 plumes (Gorrono et al. 2023)** | Harvard Dataverse; AMT https://amt.copernicus.org/articles/16/89/2023/ | 10.7910/DVN/KRNPEH | tidak dicatat | Langsung | tidak dicatat | WRF-LES, 3 lokasi (Korpeje, Hassi Messaoud, Permian) | Augmentasi, kuantifikasi | Hanya 3 lokasi | 3 |
| **Carbon Mapper** | https://carbonmapper.org/data ; portal data.carbonmapper.org ; terms https://carbonmapper.org/terms | tidak ada | Kustom, NON-KOMERSIAL, atribusi "Source: Carbon Mapper" | Registrasi untuk portal, Data API, STAC API; tidak ada bulk download tertera | Berkelanjutan; sumber: aircraft, EMIT, Tanager-1 | Super-emitter CH4 dan CO2 global; rentang waktu tidak dinyatakan | Plume list, label lemah | Redistribusi dilarang; Indonesia tidak dinyatakan [V] | 3 |
| **EMIT L2B CH4 plume complexes 60 m V002 (EMITL2BCH4PLM)** | NASA/JPL https://earth.jpl.nasa.gov/emit/data/data-portal/Greenhouse-Gases/ ; CMR record | 10.5067/EMIT/EMITL2BCH4PLM.002 | NASA open (tidak dikutip lisensi eksplisit) | Earthdata (login standar) | COG + GeoJSON; ~79.7 KB/granule; total ~131.3 MB | 2022-08-09 s.d. 2026-08-31; 54N-54S | Plume catalog, validasi | Plume Indonesia: tidak diperiksa; resolusi 60 m, awan | 4 |
| **SRON TROPOMI weekly plumes** | https://www.sron.nl/methane-emissions/ ; FTP ftp.sron.nl/pub/memo/ | tidak dicatat | CC BY 4.0 | FTP langsung | CSV mingguan | Plume terdeteksi TROPOMI (resolusi kasar ~5.5x7 km [M]) | Deteksi anomali, time series | Hanya super-emitter besar; Indonesia tidak diperiksa | 4 |
| **Sentinel-5P TROPOMI CH4 (GEE)** | `COPERNICUS/S5P/OFFL/L3_CH4` | tidak dicatat | Copernicus open [M] | Earth Engine (akun GEE) | Raster global | 2019-02-08 s.d. 2026-12-02 | Time series regional, background | Awan tropis, resolusi kasar | 4 |
| **MethaneSAT / MethaneAIR** | https://www.methanesat.org/project-updates/methanesat-loses-contact-satellite | tidak dicatat | formulir akses GEE | Formulir | Arsip terbatas | Satelit hilang kontak 20 Jun 2025; data lama di GEE | Kuantifikasi area | Seri berhenti | 2 |
| **GHGSat** | https://earth.esa.int/eogateway/missions/ghgsat | tidak ada | Proposal ESA | Proposal | tidak ada arsip terbuka | | | Tidak terbuka | 1 |
| **AVIRIS-NG California plumes** | ORNL DAAC | 10.3334/ORNLDAAC/1727 | NASA open | Earthdata | 114.472 GB | 2016-09-10 s.d. 2017-11-13 | Segmentasi hiperspektral | Hanya California, besar | 2 |
| **UNEP IMEO data (MARS, Methane Alert)** | Lihat MARS-S2L; portal IMEO tidak dibuka | | | | | | | **[M]**: layanan MARS/notifikasi; tidak diverifikasi di v3 | 2 |

**Catatan Indonesia**: untuk metana, tidak ada satu pun benchmark berlabel yang terverifikasi memuat Indonesia. Pendekatan realistis: latih di STARCOP/MARS-S2L, lalu sebagai uji transfer/inferensi terapkan ke EMIT/SRON/Carbon Mapper di area migas Indonesia (Kalimantan Timur, Sumatera Tengah, Natuna) tanpa label.

## Gaps (Bagian 3)
1. Indonesia dalam MARS-S2L, EMIT, Carbon Mapper, SRON belum dicek (butuh query data, bukan sekadar landing page).
2. UNEP IMEO data portal belum dibuka; lisensi dan DOI beberapa dataset tidak dicatat pada checkpoint 1.
3. Tidak ada label plume Indonesia dari pengukuran lapangan.

---

# BAGIAN 4. SENSING DARAT DAN CONTROLLED RELEASE

## Takeaway
- **Stanford SU-Controlled-Releases-2022** (CC BY 4.0, ~230 MB) adalah satu-satunya dataset controlled-release yang benar-benar kecil, terbuka, dan terverifikasi; cocok untuk kuantifikasi (sensor satelit vs laju rilis sebenarnya). Bukan data Indonesia (Arizona).
- **GasVid** adalah dataset video OGI/IR paling dikenal untuk klasifikasi ukuran kebocoran, tetapi akses via Google Drive pemilik dan **tidak saya verifikasi** (landing page tidak dibuka; URL GitHub tebakan 404).
- Dataset continuous-monitoring: hanya contoh kecil (DLQ).

## Cited Findings
- **Stanford single-blind satellite test (Sherwin et al. 2024)** [V]: paper AMT https://amt.copernicus.org/articles/17/765/2024/ ; Zenodo concept DOI 10.5281/zenodo.10149991, versi 10.5281/zenodo.10149992 (https://zenodo.org/records/10149992); CC BY 4.0; zip 230,104,076 byte (~230 MB); 82 controlled release, 9 sistem satelit, Arizona, 10 Okt-30 Nov 2022. Task: kalibrasi/regresi error kuantifikasi, deteksi probability-of-detection vs laju rilis. Isu: n=82, satu lokasi gurun, tanpa vegetasi tropis. Readiness **5**.
- **DLQ (Colorado School of Mines)** [V]: https://github.com/wsdaniels/DLQ ; sampel 1 minggu data CMS (8 sensor, per menit) + `leak_data.csv` METEC (1 Feb-16 Mei 2022); MIT. Task: deteksi/lokalisasi/kuantifikasi dari sensor titik. Isu: sampel hanya seminggu; METEC penuh tidak dibuka. Readiness **3**.
- **METEC (CSU)**: data penuh di luar sampel DLQ tidak diverifikasi **[M]**.
- **GasVid (Wang et al., Stanford)** [S]: dikenalkan bersama GasNet (arXiv 1904.08500) dan VideoGasNet (Energy, 2022); video kamera IR di separator pad sumur, 5 jarak, laju bocor tercatat per video, ~0.7 juta frame, laju 5.3-2051.6 gCH4/jam; rentang jarak dilaporkan 4.6-15.6 m atau 4.6-18.6 m (sumber berbeda); VideoGasNet mencapai ~78.2% (kecil/sedang/besar). Akses: folder Google Drive penulis (tautan di repo LangGas) [S]. Lisensi dan DOI: tidak terverifikasi. Isu: latar langit cerah, struktur seperti cerobong, tanpa ground truth segmentasi [S]. Referensi: https://arxiv.org/pdf/1904.08500 ; https://eao.stanford.edu/publications/journal-articles/videogasnet-deep-learning-natural-gas-methane-leak-classification . Readiness **2**.
- **Sumber lain OGI/gas video** [S, tidak dibuka]: IGS RGB-thermal benchmark (arXiv 2403.17712), segmentation paper (arXiv 2505.00295), `weathon/sim_gas` di Hugging Face (data simulasi). Tidak dievaluasi.

## Gaps (Bagian 4)
1. Tautan unduh GasVid, lisensi, dan ukuran sebenarnya belum diverifikasi.
2. Data sensor kontinu terbuka berukuran besar (METEC penuh, Project Canary, dll.) tidak ditemukan atau tidak diperiksa.
3. Tidak ada data sensor/OGI dari fasilitas tropis atau Indonesia.

---

# BAGIAN 5. INVENTORI DAN INFRASTRUKTUR

## Takeaway
- **OGIM v3.1** (CC BY 4.0, 190 negara, 7.6 juta record, 3.8 GB GeoPackage) adalah tulang punggung georeferensi: menghubungkan titik flare VIIRS, aset Climate TRACE, dan plume ke fasilitas yang sama. Kehadiran Indonesia diharapkan (190 negara) tetapi jumlah fitur Indonesia tidak diperiksa.
- EDGAR, IEA Methane Tracker, dan EPA GHGRP adalah inventori agregat (negara/fasilitas AS); berguna sebagai kovariat atau pembanding, bukan label ML untuk deteksi.
- Dataset precursor operasional (compressor trip, process upset): tidak ada yang berlabel dan berasal dari migas (lihat 1.5).

## Cited Findings
- **OGIM** [V]: Environmental Defense Fund/MethaneSAT (pemilik tepat tidak dicatat; tertulis di Zenodo) . https://zenodo.org/records/13259749/latest ; API https://zenodo.org/api/records/13259749/versions/latest . **v3.1 (24 Nov 2026)**: DOI 10.5281/zenodo.24505991, CC BY 4.0, `OGIM_v3.1.gpkg` 3,794,464,768 byte (~3.8 GB), 190 negara, 7.6 juta record. Versi sebelumnya v2.7 (28 Mar 2025, ~6.7 juta fitur). ML: join spasial, estimasi proxy aktivitas, fitur kepadatan infrastruktur. Isu: sumber heterogen, kelengkapan Indonesia tidak terukur. Readiness **4**.
- **EDGAR_2026_GHG** [V]: JRC, https://edgar.jrc.ec.europa.eu/emissions_data_and_maps ; 1970-2025, CO2/CH4/N2O/F-gas; time series dan gridmaps per sektor, data bulanan untuk tahun terakhir; sub-nasional 1990-2025; format, lisensi, kode sektor 1B2 (fugitive migas), dan DOI TIDAK tertera di halaman (halaman dataset https://edgar.jrc.ec.europa.eu/dataset_ghg2026 tidak dibuka). Grid 0.1 derajat (checkpoint 1). Indonesia ada secara cakupan global (negara). Isu: inventori top-down. Readiness **3**.
- **IEA Global Methane Tracker 2026** [V]: https://www.iea.org/data-and-statistics/data-tools/methane-tracker ; update 4 Mei 2026; CC BY 4.0; "Free". Estimasi emisi metana per negara/sektor (angka Indonesia belum diekstrak). Catatan: URL lama `/data-product/methane-tracker` 404. Readiness **3**.
- **EPA GHGRP / Subpart W** [V parsial]: https://www.epa.gov/ghgreporting/data-sets ; Subpart W (Petroleum and Natural Gas Systems) tersedia lewat Envirofacts dan FLIGHT (unduh grafik/daftar fasilitas); halaman tidak menyebut tahun Subpart W, format, atau lisensi. 2023 Data Summary Spreadsheets (checkpoint 1). Hanya fasilitas AS. Task: pembelajaran model emisi fasilitas, bukan Indonesia. Readiness **3**.
- **Global Energy Monitor GOGET** [V]: https://globalenergymonitor.org/projects/global-oil-gas-extraction-tracker/ ; rilis Maret 2026; 95 negara, 6,481 active extraction area. Lisensi tidak dicatat (GEM umumnya CC BY 4.0 [M], tidak diverifikasi). Indonesia: kemungkinan ada (tidak diperiksa). Readiness **3**.
- **Precursor operasional**: lihat 1.5 (Shell compressor trips, MetroPT-3, MetroPT2; semua analog, tidak berlabel flaring).

## Gaps (Bagian 5)
1. Kolom/layer flare OGIM dan jumlah fitur Indonesia belum diperiksa (file 3.8 GB tidak diunduh).
2. Lisensi GEM, EDGAR, tahun/format Subpart W belum terkonfirmasi.
3. Tidak ada data operasional (SCADA) berlabel publik.

---

# BAGIAN 6. INDONESIA

## Takeaway
- **Tidak ada dataset resmi Indonesia berbentuk terstruktur (CSV/API) untuk flaring atau emisi metana migas per lapangan yang berhasil diverifikasi.** Publikasi resmi berbentuk PDF (Handbook ESDM 2010-2025; Buku Statistik Migas 2024 108 halaman). Ditjen Migas sendiri menyatakan pelaporan emisi GRK migas masih manual dan belum ada pemantauan daring [S].
- Karena itu data Indonesia di proyek ini harus berasal dari dataset global (VIIRS 237-298 site, Climate TRACE, OCI+ 7 aset, OGIM), dengan angka resmi ESDM/SKK Migas hanya sebagai anchor/validasi manual.

## Cited Findings

### 6.1 Sumber domestik
| Sumber | Status | Isi (terverifikasi) | Catatan |
|---|---|---|---|
| **ESDM Handbook of Energy & Economic Statistics of Indonesia** | [V] https://www.esdm.go.id/en/publication/handbook-of-energy-economic-statistics-of-indonesia | 15 edisi (2010 dan 2012-2025; tidak ada 2011; 2018 = "Final Edition"), semua PDF, terbaru 2025 | Halaman tidak menjelaskan isi; ada tidaknya tabel flaring TIDAK terverifikasi; tanpa lisensi |
| **Buku Statistik Migas 2024 (Ditjen Migas)** | [V parsial] https://migas.esdm.go.id/cms/uploads/Statistik%20Migas/Buku%20Statistik%202024.pdf | PDF 108 halaman, 8.4 MB; teks tidak terbaca otomatis (stream terkompresi) | Isi tabel flaring/gas utilization TIDAK terverifikasi |
| **SKK Migas laporan tahunan** | [V gagal] halaman https://www.skkmigas.go.id/en/publication/annual-report mengembalikan 403 | tidak ada | [S] snapshot Juni 2024 pertemuan SKK Migas-KKKS: 370 flare stack, 207 MMSCFD; belum ada angka tahunan resmi yang ditemukan |
| **Regulasi flaring** | [S] Permen ESDM 17/2021 (https://www.iea.org/policies/25647 ; https://flaringventingregulations.worldbank.org/indonesia) | Wajib lapor bila flaring >1 hari dengan volume >20 MMSCFD; batas flaring rutin 2 mmscf/hari (rata-rata 6 bulan, lapangan minyak) dan 3% feed gas (lapangan gas) | Berguna untuk definisi label "flaring anomali" |
| **KLHK/KLH inventori GRK (IGRK-MPV, SRN PPI, SIGN-SMART)** | [V gagal] srn.menlhk.go.id DNS tidak ditemukan; [S] laporan IGRK-MPV 2021, 2023, 2024 di kemenlh.go.id ; inventori sektor energi ESDM 2018 (PDF, bab emisi fugitive migas) https://www.esdm.go.id/assets/media/content/content-inventarisasi-emisi-gas-rumah-kaca-sektor-energi-tahun-2018.pdf | tidak dibuka | Pelaporan manual dari badan usaha |
| **Pertamina sustainability data** | [S] SR 2024 PHE: halaman HTML https://phe.pertamina.com/uploads/SR/2024%20IR%20SD%20ID/files/basic-html/page150.html (dan page142/189/205) ; listing https://www.sustainabilityreports.com/pt-pertamina-persero/2024/sustainability-report | OGMP 2.0 (Mei 2024), Zero Routine Flaring 2030, target -40% metana dari baseline 2021; program utilisasi flaring PHE -294 kt CO2e (2024) | Angka Scope 1 saling bertentangan antar sumber (PHE ~12,458 kt CO2e dengan urutan kolom tidak jelas; pihak ketiga 24.38 Mt, AI-extracted); PDF Persero 2024 tidak ditemukan; PDF 2023: https://pertamina.com///Media/File/Sustainability-Report-PT-Pertamina-(Persero)-2023.pdf [S] |

### 6.2 Apa yang dimuat tiap dataset global untuk Indonesia
| Dataset | Indonesia | Bukti |
|---|---|---|
| VIIRS Nightfire annual (Zenodo) | Ya, 237-298 site/tahun, seri bcm 2012-2025 | [V] |
| World Bank GGFR/GFMR Excel | Sangat mungkin ya; tidak terverifikasi (file tidak dibuka); halaman hanya menyebut Indonesia sebagai studi kasus regulasi | [V parsial] |
| SkyTruth | Tidak dinyatakan | [V] |
| Regulator ND/Texas/AER/NSTA/Sodir | Tidak (negara lain) | [V] |
| Climate TRACE | Ya (aset migas, confidence rendah, activity dibatasi) | [V] |
| RMI OCI+ | Ya, 7 aset + rata-rata IDN | [V] |
| OPGEE | Tidak ada data Indonesia bawaan yang diverifikasi | tidak terverifikasi |
| Masnadi 2018 | Tidak terverifikasi | |
| METER-ML | Tidak (AS saja) | [V] |
| STARCOP, MHS, CH4Net, MARS-S2L, MethaneS2CM | Tidak terverifikasi (cek label negara MARS-S2L) | |
| EMIT/SRON/TROPOMI/Carbon Mapper | Cakupan geografis global; plume Indonesia tidak diperiksa | [V landing] |
| Stanford controlled release, DLQ, GasVid | Tidak (AS) | [V/S] |
| OGIM v3.1, GEM GOGET, EDGAR, IEA | Cakupan global; jumlah/kolom Indonesia tidak diperiksa | [V landing] |
| EPA GHGRP | Tidak (AS) | [V] |

## Gaps (Bagian 6)
1. Isi tabel flaring di Handbook ESDM dan Buku Statistik Migas belum dibaca (PDF; butuh ekstraksi manual).
2. Angka flaring resmi tahunan SKK Migas tidak ditemukan; snapshot 207 MMSCFD (2024) hanya dari ringkasan pencarian.
3. Portal SRN PPI tidak dapat diakses (DNS); inventori KLHK belum dibuka.
4. Scope 1 Pertamina Persero 2024 tidak terkonfirmasi.
5. Produksi per lapangan Indonesia (penyebut CI) tidak tersedia terbuka.

---

# BAGIAN 7. TAUTAN MATI / PINDAH / TERBLOKIR (per 2026-12-06)

Dari checkpoint 1:
- `methane.jpl.nasa.gov` (JPL Methane Source Finder): DNS tidak ditemukan.
- `docs.carbonmapper.org`: DNS tidak ditemukan.
- `lpdaac.usgs.gov/products/...`: 301 ke https://www.earthdata.nasa.gov/centers/lp-daac.
- `paperswithcode.com/datasets`: dialihkan ke https://huggingface.co/papers/trending.
- `oci.carnegieendowment.org`: dialihkan ke beranda carnegieendowment.org.
- `signsmart.menlhk.go.id`, `satudata.esdm.go.id`, `data.esdm.go.id`: tidak merespons.
- `www.ghgsat.com/en/open-data-program/`, `www.kayrros.com/methane-watch/`, `www.iea.org/data-and-statistics/data-product/methane-tracker`: 404 (IEA: gunakan `/data-tools/methane-tracker`).

Tambahan v3:
- `https://github.com/RMI/ogsi_OPGEE_excel`: 404 (tertera di halaman Stanford EAO sebagai lokasi OPGEE Excel terbaru).
- `https://www.nstauthority.co.uk/data-centre/data-and-reports/flaring-and-venting/`: 404 (gunakan `/data-centre/` dan Open Data Hub).
- `https://www.dmr.nd.gov/oilgas/stats/statisticsvw.shtml`: koneksi ditolak; varian `.asp` muncul di pencarian [S].
- `srn.menlhk.go.id`: DNS tidak ditemukan.
- `https://www.skkmigas.go.id/en/publication/annual-report`: 403.
- `https://www.sodir.no/en/facts/data-and-services/`: 403.
- `https://www.science.org/doi/10.1126/science.aar6859`: 403 untuk akses otomatis (checkpoint 1).
- `https://ww2.arb.ca.gov/...lcfs-crude-oil-life-cycle-assessment` (CARB): 403, dan diblokir dari Indonesia.
- `https://github.com/weathon/LangGas`: 404 (tertera sebagai perujuk ke GasVid, hanya dari ringkasan pencarian; tebakan URL saya, tidak pasti benar).
- Entri katalog World Bank https://datacatalog.worldbank.org/search/dataset/0037743: hidup tetapi usang (hanya 2017-2021).
- EPA GHGRP `/ghgreporting/data-sets`: hidup tetapi tidak memuat tautan unduh Subpart W.

---

# BAGIAN 8. PERBANDINGAN, PERINGKAT, DAN PAIRING

## Takeaway
- Top-3 untuk proyek 4 minggu: (1) VIIRS annual flare site records, (2) Climate TRACE API, (3) Stanford controlled release. Dataset berlabel metana berat/non-komersial diposisikan sebagai pelengkap.
- Hanya sub-area flaring yang punya jalur data Indonesia yang nyata dan kecil; metana tidak punya label Indonesia; CI punya 7 aset Indonesia di OCI+ tetapi berhak cipta penuh.
- Hasil awal (preliminary model) yang realistis: forecasting volume flare per-site memakai VIIRS annual (latih di luar Indonesia, uji di 237-298 site Indonesia).

## 8.1 Tabel perbandingan
Kolom Indonesia: Y = terverifikasi memuat Indonesia; (Y?) = cakupan global tetapi Indonesia tidak diperiksa; N = tidak/AS-saja; ? = tidak terverifikasi. R = readiness 1-5.

| Dataset | Sub-area | Resolusi/cakupan | Indonesia | Ukuran/format | Lisensi | Akses | Label | Tugas ML | R |
|---|---|---|---|---|---|---|---|---|---|
| VIIRS annual flare site records (EOG, Zenodo) | Flaring | Per-site, global, 2012-2025 | Y | 27.8 MB CSV | CC BY-NC 4.0 | Langsung | Volume bcm (hasil satelit) | Forecasting, anomali | 5 |
| VIIRS Nightfire nightly (EOG) | Flaring | Per-pass, global | (Y?) | CSV gzip/KMZ | VNF Data Use License (2025) | Lisensi + subscriber portal | Deteksi suhu/RH | Deteksi, time series | 2 |
| World Bank GGFR/GFMR | Flaring/CI | Negara + per-lokasi, 2012-2025 | (Y?) | Excel x2 | Tidak dinyatakan di halaman (CC BY 4.0 di katalog usang) | Langsung | Volume, intensitas | Forecasting panel | 4 |
| SkyTruth Flaring | Flaring | Peta global | ? | tidak jelas | tidak dinyatakan | Peta publik | - | Visualisasi | 2 |
| Alberta ST60B | Flaring | Operator/sektor, tahunan, 2015-2025 | N | PDF/XLSX/ZIP | tidak dinyatakan | Langsung | Volume dilaporkan | Regresi intensitas | 3 |
| North Dakota DMR | Flaring | Statewide bulanan | N | PDF/data (tidak pasti) | tidak dinyatakan | Langsung [S] | Gas capture | Time series | 2 |
| Texas RRC production | Flaring (tidak terbukti) | Per-lapangan bulanan | N | ? | tidak dinyatakan | Langsung | Produksi | - | 1 |
| UK NSTA EMR / open data | Flaring/CI | Per-fasilitas/aset | N | PDF/ArcGIS | tidak terkonfirmasi | Langsung | Emisi dilaporkan | Intensitas | 2 |
| Shell compressor trips (analog) | Precursor | Time series kompresor | N | 131,904x405 | tidak terverifikasi | GitHub [S] | Trip | Deteksi anomali | 2 |
| MetroPT-3 (analog) | Precursor | Time series kompresor kereta | N | CSV | CC BY 4.0 | UCI | Kegagalan | Prediksi kegagalan | 3 |
| OPGEE v3.0b | CI | Per-lapangan (model) | ? | XLSM | tidak terverifikasi | Google Drive | CI model | Surrogate | 3 |
| Masnadi 2018 SM | CI | 8,966 lapangan, 2015 | ? | Excel (lokasi ?) | hak cipta jurnal | Science SM | CI model | Regresi | 2 |
| RMI OCI+ | CI | >500 lapangan, 2023 | Y (7 aset) | CSV manual | All rights reserved | Unduh manual | CI model | Benchmark | 3 |
| Climate TRACE | CI/Inventori | Aset-bulan, global | Y | zip/API/BigQuery | CC 4.0 (varian ?) | API tanpa auth | Emisi model | Forecasting | 4 |
| CARB crude CI | CI | Per-crude | ? | ? | ? | Diblokir dari ID | - | - | 1 |
| STARCOP | Metana | AVIRIS-NG, 60.8 GB | ? | GeoTIFF/zip | CC BY-NC 4.0 | Langsung | Mask plume | Segmentasi | 4 |
| Methane Hot Spots | Metana | AVIRIS-NG, >10 TB | ? | - | UCSB license | Form + SFTP | Plume | Deteksi | 1 |
| METER-ML | Metana | AS, 111.2 GB | N | Citra | CC BY 4.0 | Langsung | Fasilitas | Klasifikasi | 3 |
| CH4Net | Metana | S2, 9.76 GB | ? | HF | cc-by-nc-nd-4.0 | Gated | Mask | Segmentasi | 3 |
| MARS-S2L | Metana | S2/Landsat 96 GB | (Y?) | GeoTIFF | CC BY-NC-SA 4.0 | HF | Mask, flux, negara | Segmentasi, regresi | 3 |
| MethaneS2CM | Metana | S2 patch 16.1 GB | ? | HF | CC-BY-NC-4.0 | HF | Label CM | Klasifikasi | 4 |
| Synthetic S2 plumes | Metana | 3 lokasi | N | ? | ? | Dataverse | Plume sintetis | Augmentasi | 3 |
| Carbon Mapper | Metana | Global, berkelanjutan | (Y?) | API/STAC | Kustom non-komersial | Registrasi | Plume | Katalog | 3 |
| EMIT L2B plume | Metana | 60 m, 54N-54S, 2022-2026 | (Y?) | COG+GeoJSON, ~131 MB | NASA open | Earthdata | Plume | Katalog, validasi | 4 |
| SRON TROPOMI plumes | Metana | Mingguan, global | (Y?) | CSV | CC BY 4.0 | FTP | Deteksi | Time series | 4 |
| S5P TROPOMI CH4 (GEE) | Metana | Global 2019-2026 | (Y?) | Raster | Copernicus open [M] | GEE | - | Anomali regional | 4 |
| MethaneSAT | Metana | Hilang 2025 | ? | - | formulir | Formulir | - | - | 2 |
| GHGSat | Metana | - | ? | - | Proposal ESA | Proposal | - | - | 1 |
| AVIRIS-NG California | Metana | 114 GB, 2016-2017 | N | - | NASA open | Earthdata | Plume | Segmentasi | 2 |
| Stanford controlled release | Kontrol rilis | 82 rilis, 2022 | N | 230 MB zip | CC BY 4.0 | Langsung | Laju rilis sebenarnya | Kuantifikasi | 5 |
| DLQ/METEC sampel | Sensor | 8 sensor, 1 minggu | N | CSV | MIT | GitHub | Bocor | Lokalisasi | 3 |
| GasVid | OGI | ~0.7 juta frame | N | Video (Drive) | ? | Drive [S] | Laju bocor | Klasifikasi video | 2 |
| OGIM v3.1 | Infrastruktur | 190 negara, 7.6 juta record | (Y?) | 3.8 GB GPKG | CC BY 4.0 | Zenodo | Aset | Fitur geospasial | 4 |
| GEM GOGET | Infrastruktur | 95 negara | (Y?) | ? | tidak dicatat | Unduh | Area ekstraksi | Fitur | 3 |
| EDGAR 2026 | Inventori | 0.1 derajat, 1970-2025 | (Y?) | ? | ? | Unduh | Emisi model | Kovariat | 3 |
| IEA Methane Tracker 2026 | Inventori | Negara | (Y?) | ? | CC BY 4.0 | Unduh | Estimasi | Kovariat | 3 |
| EPA GHGRP Subpart W | Inventori | Fasilitas AS | N | ? | ? | Envirofacts | Emisi lapor | Model fasilitas | 3 |
| ESDM Handbook / Buku Statistik Migas | Indonesia | Nasional tahunan | Y | PDF | tidak dinyatakan | Unduh | - | Anchor manual | 2 |

## 8.2 Top-10 untuk proyek mahasiswa 4 minggu
Kriteria: akses langsung tanpa persetujuan panjang, ukuran muat di laptop/Colab, label jelas, lisensi sesuai non-komersial hackathon, kedekatan Indonesia.

| # | Dataset | Alasan singkat | Catatan risiko |
|---|---|---|---|
| 1 | VIIRS annual flare site records (Zenodo) | 27.8 MB, per-site, Indonesia 237-298 site, 14 tahun | NC; hanya tahunan; bias awan |
| 2 | World Bank GGFR/GFMR Excel | Sitasi resmi, intensitas per negara, rujukan silang ke #1 | Lisensi tidak dinyatakan; isi file belum dibuka |
| 3 | Climate TRACE (API/BigQuery) | Aset migas Indonesia, API tanpa auth | Confidence rendah, activity dibatasi |
| 4 | Stanford SU-Controlled-Releases-2022 | 230 MB, CC BY 4.0, ground truth laju rilis | Bukan Indonesia, n=82 |
| 5 | STARCOP (train_easy + test) | Segmentasi plume baseline siap | NC; 14.6 GB untuk subset; tidak Indonesia |
| 6 | OGIM v3.1 | Georeferensi aset 190 negara, CC BY 4.0 | 3.8 GB; kualitas Indonesia tidak diukur |
| 7 | EMIT L2B CH4 plume complexes | ~131 MB total, tropis tercakup | Plume Indonesia tidak diperiksa |
| 8 | SRON TROPOMI weekly plumes | CSV, CC BY 4.0 | Hanya emitter besar |
| 9 | OPGEE v3.0b | Generator label CI yang bisa direproduksi | Lisensi/versi terbaru tidak terkonfirmasi |
| 10 | MARS-S2L | Label flux dan negara, 96 GB tidak gated | Berat; Indonesia tidak diverifikasi |

Peringkat 11 (di luar top-10): RMI OCI+ (nilai tinggi untuk 7 aset Indonesia, tetapi hak cipta penuh dan dilarang scraping; pakai hanya sebagai anchor dengan sitasi).

## 8.3 Pasangan dataset terbaik per sub-area

| Sub-area | Pasangan terbaik | Preliminary model dalam 4 minggu | Keterkaitan dengan lapangan Indonesia |
|---|---|---|---|
| **Flaring** | VIIRS annual flare site records + World Bank GGFR (kalibrasi/intensitas) + OGIM (georeferensi) | Gradient boosting/LSTM kecil: prediksi volume flare site-tahun berikutnya dari lag, jumlah deteksi, clear_fraction; latih global non-Indonesia, uji hold-out 2023-2025 pada site Indonesia; baseline naive persistence | **Sedang-tinggi** secara geografis (237-298 site IDN, koordinat), **rendah** untuk label operasional (tidak ada data jam/proses). Pengikat ke lapangan bernama: Climate TRACE (pemilik a.l. PT Pertamina EP) + OGIM. Anchor nasional: 207 MMSCFD ESDM 2024 [S] vs `bcm` VIIRS (0.794 bcm 2025) perlu konversi satuan dan dicek |
| **Carbon intensity** | Climate TRACE (emisi aset Indonesia) + OPGEE v3.0b (surrogate label) + RMI OCI+ (7 aset Indonesia sebagai anchor) | Surrogate regression OPGEE (parameter lapangan sintetis -> CI) + SHAP; skenario penurunan flaring dengan keluaran model; validasi kasar terhadap 7 aset OCI+ | **Sedang**: 7 aset bernama (Minas, Duri, Banyu Urip, Suban, Senoro Toili, Tangguh, Peciko), tetapi label = hasil model dan produksi per lapangan tidak terbuka |
| **Metana** | Stanford controlled release (kalibrasi kuantifikasi) + STARCOP (latih segmentasi) + EMIT/SRON (inferensi tanpa label di wilayah Indonesia) | U-Net kecil di STARCOP train_easy -> IoU/F1 di STARCOP test; kalibrasi detection-limit dengan Stanford 82 rilis; demonstrasi qualitatif pada tile EMIT/SRON Indonesia | **Lemah**: tidak ada label Indonesia; transfer ke tropis berawan tidak terbukti; hanya demonstrasi |

## 8.4 Daftar pustaka APA (top-10)
Status: tautan/DOI dari verifikasi di atas; penulis dan tahun yang ditandai [verifikasi] berasal dari ingatan atau tidak terbaca di landing page, **periksa ulang sebelum submit**.

1. Earth Observation Group. (2026). *VIIRS Nightfire annual global gas flare site records, MYC25Q4* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.23091822 [penulis catatan Zenodo: verifikasi]. Metode: Elvidge, C. D., Zhizhin, M., Hsu, F.-C., & Baugh, K. E. (2013). VIIRS Nightfire: Satellite pyrometry at night. *Remote Sensing, 5*(9), 4423-4449.
2. Global Flaring and Methane Reduction Partnership, World Bank. (2026). *Global flaring data* [Data set]. https://www.worldbank.org/en/programs/gasflaringreduction/global-flaring-data
3. Climate TRACE Coalition. (2026). *Climate TRACE emissions data, release 5.13.0* [Data set]. https://climatetrace.org/data
4. Sherwin, E. D., et al. (2024). Single-blind test of nine methane-sensing satellite systems from three continents. *Atmospheric Measurement Techniques, 17*, 765-782. https://amt.copernicus.org/articles/17/765/2024/ [daftar penulis lengkap dan DOI jurnal: verifikasi]. Data: *SU-Controlled-Releases-2022* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.10149992
5. Ruzicka, V., et al. (2023). Semantic segmentation of methane plumes with hyperspectral machine learning models. *Scientific Reports, 13*, Article 19999. https://doi.org/10.1038/s41598-023-44918-6 [judul/penulis: verifikasi]. Data: *STARCOP* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.7863343
6. Oil and Gas Infrastructure Mapping (OGIM) Database, version 3.1 [Data set]. (2026). Zenodo. https://doi.org/10.5281/zenodo.24505991 [pembuat: verifikasi].
7. NASA Jet Propulsion Laboratory. (n.d.). *EMIT L2B estimated methane plume complexes 60 m V002* [Data set]. NASA EOSDIS. https://doi.org/10.5067/EMIT/EMITL2BCH4PLM.002
8. SRON Netherlands Institute for Space Research. (n.d.). *Weekly TROPOMI methane plume detections* [Data set]. https://www.sron.nl/methane-emissions/
9. Stanford Environmental Assessment and Optimization Group. (2022). *OPGEE: Oil Production Greenhouse gas Emissions Estimator, v3.0b* [Software]. https://eao.stanford.edu/research-project/opgee-oil-production-greenhouse-gas-emissions-estimator
10. United Nations Environment Programme International Methane Emissions Observatory. (n.d.). *MARS-S2L* [Data set]. Hugging Face. https://doi.org/10.57967/hf/5879

## Gaps (Bagian 8)
1. Isi tabel perbandingan untuk kolom ukuran/lisensi banyak yang "?" karena tidak terverifikasi.
2. Preliminary model belum dijalankan (di luar lingkup tugas katalog); skema evaluasi hanya rencana.
3. APA: penulis/tahun beberapa entri perlu pengecekan.

---

# LAMPIRAN A. CATATAN CHECKPOINT 1-2 (asli, dipertahankan)

> Catatan metode (checkpoint 1): semua entri diverifikasi dengan membuka landing page pada 2026-12-06 (tanpa mengunduh file dataset). Kuota WebSearch habis di tengah pekerjaan checkpoint 1; penemuan dataset baru mengandalkan URL yang sudah dikenal. Pada v3, 9 pencarian tambahan dipakai (total dalam sesi ini, di bawah batas 20).

Ringkasan item yang ditulis ulang di Bagian 1-6: STARCOP, MHS, METER-ML, CH4Net, MARS-S2L, MethaneS2CM, Eucalyptus, synthetic plumes, Carbon Mapper, EMIT, SRON, S5P GEE, MethaneSAT, GHGSat, AVIRIS-NG (Bagian 3); Stanford controlled release, DLQ (Bagian 4); VIIRS Nightfire MYC25Q4, World Bank (Bagian 1); Climate TRACE, RMI OCI+, OPGEE, Masnadi, CARB (Bagian 2); GEM, OGIM, EDGAR, IEA, EPA (Bagian 5); tautan mati (Bagian 7). Seluruh angka dari checkpoint dibawa apa adanya.
