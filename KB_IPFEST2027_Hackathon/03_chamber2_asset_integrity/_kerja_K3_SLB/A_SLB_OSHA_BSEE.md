# Riset A: Data K3 SLB sendiri dan data regulator AS tentang SLB

Disusun 2026-12-09 oleh subagen riset A. Cakupan: data keselamatan yang dilaporkan SLB sendiri (2019-2025), Form 10-K, OSHA, BSEE, dan pihak ketiga lain. Bahan IOGP, Indonesia, dan dataset publik dikerjakan subagen lain.

## Legenda tanda

- [dibaca] = halaman/berkas primer dibuka dan angka dibaca sendiri.
- [dari ringkasan] = dari cuplikan pencarian atau sumber sekunder, belum diverifikasi ke dokumen primer.
- [hitungan] = hasil hitungan sendiri dari data bersumber (skrip disebut).

Salinan permanen skrip SIR ada di `skrip/` dan baris SIR SLB di `data/sir_slb_rows.csv` (folder ini). CSV SIR penuh diunduh ulang dari https://www.osha.gov/sites/default/files/January2015toDecember2025.zip lalu jalankan `python -I skrip/sir_slb_owned.py data/sir_slb_rows.csv <csv_penuh>`.

Lokasi berkas unduhan (scratchpad sesi, bisa terhapus): `C:\Users\FAIZIQ~1\AppData\Local\Temp\claude\s\112383948929\scratchpad\riset_A_unduhan\`. Skrip: `...\scratchpad\riset_A_skrip\`.

---

## Bagian 1. Kinerja keselamatan SLB per tahun (data SLB sendiri)

### 1.1 Sumber primer yang dibaca

| Kode | Dokumen | Tautan | Halaman |
|---|---|---|---|
| PD21 | 2021 Performance Data (tahun 2019-2021) | https://www.slb.com/-/media/files/sustainability/2021/2021-slb-performance-data.pdf | tabel Health and Safety (hlm. 43 laporan 2021) |
| PD22 | Performance Data 2022 (tahun 2020-2022) | https://www.slb.com/-/media/files/sustainability/2022/performance-data-2022.pdf | tabel Health and safety |
| SR24 | SLB 2024 Sustainability Report (tahun 2022-2024) | https://www.slb.com/-/media/files/sustainability/2024/sustainability-report-2024.pdf (salinan yang diunduh: https://www.proxydocs.com/branding/966088/2025/sr.pdf) | hlm. 53 (tabel), hlm. 23 (narasi HSE), hlm. 6 (ringkasan) |
| PD25 | 2025 Performance Data (tahun 2023-2025) | https://www.slb.com/-/media/files/sustainability/2025/performance-data-2025.pdf | tabel Health and Safety |
| SR25 | SLB 2025 Sustainability Report (terbit 12 Mar 2026) | https://www.slb.com/-/media/files/sustainability/2025/sustainability-report-2025.pdf | hlm. 28-29 (Keeping People Safe) |

### 1.2 Tabel metrik (semua [dibaca] kecuali kolom bertanda [hitungan])

Definisi penyebut: SLB memakai **per 1 juta jam kerja** untuk TRIR/LTIR (catatan kaki PD21 dan PD22: "To convert ... per 200,000 work hours, divide by 5"), **per 100 juta jam kerja** untuk FAR, dan **per juta mil** untuk Automotive Accident Rate (karyawan + kontraktor). Cakupan data cedera/penyakit: 100% jam kerja karyawan dan 100% jam kerja kontraktor (baris "% data coverage", semua tahun). PD25 menyebut TRIR "as per IOGP". PD21 menyebut verifikasi pihak ketiga (PwC) untuk data cedera 2019-2021; SR24/PD25 menyebut attest pihak ketiga atas "certain ... health and safety ... metrics".

| Metrik | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | Sumber |
|---|---|---|---|---|---|---|---|---|
| Fatalitas karyawan | 2 | 1 | 2 | 1 | 0 | 2 | 0 | PD21, PD22, SR24, PD25 |
| Fatalitas kontraktor | 1 | 2 | 3 | 2 | 0 | 1 | 1 | sama |
| Fatalitas total perusahaan | 3 | 3 | 5 | 3 | 0 | 3 | 1 | sama |
| Fatalitas pihak ketiga | 3 | 3 | 0 (PD21: "--") | 3 | 1 | 0 | 1 | sama |
| FAR (per 100 juta jam) | 0,75 | 0,95 | 1,72 | 0,90 | 0 | 0,78 | 0,27 | sama |
| Automotive Accident Rate (per juta mil, karyawan+kontraktor) | 0,30 | 0,23 | 0,21 | 0,22 | 0,26 | 0,24 | 0,21 | sama |
| Total Recordable Incidents (karyawan+kontraktor) | 438 | 232 | 219 | 197 | 216 | 269 | 239 | sama |
| TRIR insiden (karyawan+kontraktor), per 1 juta jam | 1,10 | 0,73 | 0,75 | 0,59 | 0,59 | 0,70 | 0,64 | sama |
| TRIR insiden karyawan saja | 1,12 | 0,73 | 0,75 | 0,59 | 0,64 | 0,72 | 0,70 | sama |
| TR Injury Rate (karyawan+kontraktor) | 1,07 | 0,71 | 0,755 (PD22: 0,75) | 0,59 | 0,58 | 0,68 | 0,63 | sama |
| TRIR "as per IOGP" | - | - | - | 0,59 | 0,58 | 0,70 | 0,63 | SR24, PD25 |
| Lost Time Incident Rate (karyawan+kontraktor) | 0,52 | 0,37 | 0,45 | 0,32 | 0,32 | 0,39 | 0,35 | sama |
| LTIFR karyawan | 0,52 | 0,36 | 0,42 | 0,33 | 0,35 | 0,40 | 0,38 | sama |
| LTIFR kontraktor | 0,50 | 0,37 | 0,52 | 0,30 | 0,26 | 0,34 | 0,26 | sama |
| Lost Time Injury Events karyawan (LWDC + fatalitas) | 145 | 83 | 87 | 74 | 85 | 106 | 98 | sama |
| Lost Time Illness Rate (OIFR) karyawan | 0,007 | 0,013 | - | 0,009 | 0,004 | 0,008 | 0,004 | sama |
| Jam kerja karyawan | 281.135.730 | 230.078.830 | 230.271.210 | 227.669.940 | 245.240.750 | 265.696.000 | 254.738.440 | sama |
| Jam kerja total karyawan+kontraktor (juta) [hitungan] | ~398 | ~318 | ~292 | ~334 | ~366 | ~384 | ~373 | recordables / TRIR insiden; cek silang dengan FAR cocok (mis. 2021: 5/292 juta x 10^8 = 1,71) |
| Porsi jam kontraktor [hitungan] | ~29% | ~28% | ~21% | ~32% | ~33% | ~31% | ~32% | (total turunan - jam karyawan) / total; kasar karena pembulatan TRIR |
| Karyawan terlatih HAZWOPER (perkiraan) | n/a | 3.000 | 4.000 | 7.300 | 7.200 | 6.700 | 6.750 | sama |

Catatan definisi dan kejanggalan [dibaca]:
1. PD21 memuat catatan: TRIF 2021 final teraudit naik 0,01 untuk mengoreksi angka di Annual Report. Artinya angka di 10-K/annual report bisa berbeda tipis dari data sheet.
2. PD22 untuk 2020-2022 mencantumkan TRIR "Workforce" dan "Employees" identik persis (0,73; 0,75; 0,59), sedangkan PD25 untuk 2023 memberi angka berbeda (0,59 vs 0,64). Ada kemungkinan penyalinan atau perubahan definisi; tidak dijelaskan.
3. 2023: SR24 memberi TRIR insiden 0,59 dan TRIR "as per IOGP" 0,58 (injury). Jadi label "TRIR" di SLB kadang berarti incident (termasuk illness) kadang injury.
4. Penurunan tajam 2019 ke 2020 (438 ke 232 recordables; jam turun ~20%) bertepatan dengan pandemi dan dilepasnya bisnis hydraulic fracturing Amerika Utara (OneStim) pada akhir 2020 (PD21 catatan emisi menyebut "North American fracturing business, which was sold at the end of 2020"). Perbandingan lintas 2019/2020 tidak apel-ke-apel dari sisi portofolio layanan, khususnya pressure pumping darat AS.
5. Fatalitas total 2019-2025 = 18 (karyawan 8, kontraktor 10) ditambah 11 fatalitas pihak ketiga [hitungan dari tabel]. SLB tidak mempublikasikan rincian penyebab per fatalitas di laporan ini (tidak ketemu).
6. PD25 memuat target internal: "TRIF full-year performance 0.65 achieved" (TRIR 2025 = 0,63/0,64), "Product & Services Safety Audit Completion Rate 95%", "Safety Officer Compliance Rate 95%".
7. Tidak ada indikator process safety (LOPC Tier 1/2 API RP 754) di data sheet SLB. Yang paling dekat: "Number of industry-recognized incidents >1 bbl of oil" (2022: 5, 2023: 7, 2024: 7; SR24 hlm. 53) dan "Hydrocarbon bulk fluids spilled" (definisi di PD25 catatan 5: tumpahan >1 bbl akibat kegagalan peralatan/personel SLB). Tidak ada near-miss rate, HiPo rate, atau dropped-object count yang dipublikasikan, walau indeks SASB SR24 (hlm. 40) mencantumkan EM-SV-320a.1 "(3) near miss frequency rate" dengan rujukan ke hlm. 53, padahal hlm. 53 tidak memuat near miss.

### 1.3 Mekanisme keselamatan yang diklaim SLB (kutipan pendek)

| Mekanisme | Kutipan (<15 kata) | Sumber, tanda |
|---|---|---|
| Kerangka "SLB Safe" | "Our commitment to HSE excellence, known as SLB Safe" | SR25 hlm. 28 [dibaca] |
| Program prioritas 2025 | "we launched the Safe Today, Safer Tomorrow program" | SR25 hlm. 28 [dibaca] |
| Target nol fatalitas | "committed to working towards a fatality-free workplace" | SR25 hlm. 29 [dibaca] |
| Pelaporan bahaya/near-miss | "actively encouraged to report hazardous situations and near misses" | slb.com/about/health-safety-and-environment/fostering-a-strong-slb-safe-culture [dibaca] |
| Investigasi HiPo | "reporting and investigating incidents and high-potential events identifies root causes" | halaman yang sama [dibaca] |
| Life-Saving Rules | kampanye video bulanan "for all the Life-Saving Rules" | halaman yang sama [dibaca]; adopsi eksplisit IOGP 459 tidak disebut di halaman yang dibaca (tidak ketemu) |
| Fokus cedera tangan | "around 50% of personal injuries involve hands, arms, and fingers" | halaman yang sama [dibaca]; program Hands Clear (2025) dalam SLB Injury Prevention Program (SIPP), "8 Hands Safety Commitments" |
| HSE SLB Empowerment Team | "SLB boasts over 4,500 SET members" | halaman yang sama [dibaca]; SR24 hlm. 23 |
| Sistem manajemen | "prescribed control measures applicable to all SLB sites ... including contractors" | slb.com/.../our-approach-to-hse [dibaca]; ISO 45001 100% (PD25) |
| Leading/lagging indicators | "Performance objectives, including leading and lagging indicators, are set" | our-approach-to-hse [dibaca]; nilai indikator leading tidak dipublikasikan |
| Audit | "comprehensive coverage within three years for all assets and activities" | our-approach-to-hse [dibaca] |
| Zero-tolerance events (product/service safety) | "eliminate zero-tolerance events (ZTEs), which represent major or catastrophic incidents" | slb.com/.../hazardous-materials-management [dibaca]; jumlah ZTE tidak dipublikasikan |
| Sumber radiasi | "Management process to reduce the risks ... sources of ionizing radiation" | hazardous-materials-management [dibaca] |
| Transportasi darat | "fleet of over 25,000 vehicles" | slb.com/.../worker-safety-and-incident-prevention [dibaca] |
| Journey management | "Global Journey Management Center (GJMC), acting as a control tower" | halaman yang sama [dibaca]; aplikasi internal: road risk assessment, pretrip authorization, fatigue assessment |
| Telematika | "integrated AI-powered video telematics solutions globally" | halaman yang sama; SR24 hlm. 23 [dibaca] |
| Mechanical lifting / dropped objects | "4 Pillars of Mechanical Lifting"; pelatihan "dropped-object training" | worker-safety page [dibaca] |
| Mesin | "digital global machinery register (GMR)", >6.000 mesin, 28 negara | worker-safety page [dibaca] |
| AI computer vision di rig | "AI-based computer vision solutions" untuk peringatan kondisi berisiko | SR24 hlm. 23 [dibaca] |
| Kompensasi eksekutif | eksekutif punya "New Energy and/or HSE performance goals" | SR24 hlm. 10 [dibaca] |

Yang tidak ditemukan dalam bahan SLB yang dibaca: angka Stop Work Authority (jumlah intervensi), adopsi resmi IOGP Report 459, statistik insiden sumber radioaktif atau bahan peledak, rincian penyebab fatalitas, dan indikator process safety Tier 1/2.

---

## Bagian 2. Form 10-K

Sumber [dibaca], diambil via EDGAR (CIK 0000087347):
- 10-K FY2025, diajukan 2026-01-23: https://www.sec.gov/Archives/edgar/data/87347/000119312526021017/slb-20251231.htm
- 10-K FY2021, diajukan 2022-01-26: https://www.sec.gov/Archives/edgar/data/87347/000156459022002421/slb-10k_20211231.htm
- Exhibit 95 FY2025: https://www.sec.gov/Archives/edgar/data/87347/000119312526021017/slb-ex95.htm

Temuan:
1. **Human Capital tidak memuat angka keselamatan sama sekali** pada kedua 10-K. FY2025: tenaga kerja sekitar 109.000 orang (FY2021: sekitar 92.000), isi bagian ini tentang keberagaman, gender, dan pengembangan karier. Tidak ada TRIR, LTIR, atau fatalitas. [dibaca]
2. **Legal Proceedings** (Item 3) merujuk ke catatan Contingencies (Note 15 FY2025; Note 14 FY2021) dengan teks generik: SLB "party to various legal proceedings", probabilitas kerugian material dinilai "remote". Tidak ada kasus keselamatan yang disebut spesifik. [dibaca]
3. **Risk Factors** menyebut eksplisit bahaya inti operasi: "Our operations involve the use of radioactive materials, chemicals, explosives" serta risiko "blowouts at a well site or any loss of containment or well control". SLB menyatakan mengandalkan "contractual indemnities, releases, and limitations on liability". Ini relevan: secara hukum, risiko keselamatan sumur sebagian dialihkan ke operator melalui kontrak (knock-for-knock), sehingga 10-K bukan tempat SLB melaporkan insiden. [dibaca]
4. **Exhibit 95 (MSHA, tambang barit/bentonit anak usaha, FY2025)**: 4 lokasi (Amelia Barite Plant, Battle Mountain Grinding Plant, Greystone Mine, Mountain Springs Beneficiation Plant). Total 4 sitasi S&S Section 104, 1 order Section 107(a) (imminent danger) di Battle Mountain, nilai assessment yang diusulkan total sekitar US$6.773, **0 fatalitas tambang**. Bukan operasi wellsite, tetapi satu-satunya data pelanggaran keselamatan regulator yang SLB ungkapkan sendiri di 10-K. [dibaca; jumlah dolar = hitungan 755+5.147+871]

Kesimpulan bagian 2: 10-K tidak berguna untuk mengukur K3 wellsite SLB; nilainya hanya sebagai bukti bahwa SLB mengakui bahaya radioaktif, bahan peledak, dan well control sebagai risiko material.

## Bagian 3. OSHA

### 3.1 Severe Injury Reports (SIR)

Sumber [dibaca]: dataset penuh OSHA SIR Januari 2015 sampai Desember 2025, `https://www.osha.gov/sites/default/files/January2015toDecember2025.zip` (CSV 57,9 MB). Tautan di halaman https://www.osha.gov/severe-injury-reports menunjuk ke `January2015toNovember2025.zip` yang ternyata 404; nama berkas Desember 2025 ditemukan dengan mencoba nama lain.

Batasan penting dataset:
- SIR hanya memuat laporan wajib cedera berat (rawat inap, amputasi, kehilangan mata) **di negara bagian yang diawasi OSHA federal**. Negara bagian state-plan (mis. New Mexico, Wyoming, California, Alaska, Utah) tidak tercakup, jadi Permian bagian New Mexico tidak terlihat.
- **Fatalitas tidak ada di SIR** (dilaporkan lewat jalur lain).
- Nama employer diisi bebas; pencocokan dilakukan dengan pola nama (Schlumberger, SLB, Smith International, M-I SWACO, Cameron, Sensia, ChampionX), lalu disaring manual.

Skrip: `riset_A_skrip\sir_slb.py` (pencocokan + ringkasan + pembanding) dan `riset_A_skrip\sir_slb_owned.py` (hanya entitas yang sudah dimiliki SLB pada tanggal kejadian: Cameron sejak 1 Apr 2016, ChampionX sejak 16 Jul 2025). Keluaran baris: `riset_A_hasil\sir_slb_rows.csv`.

Hasil [hitungan]:
- 51 baris cocok nama; **46 baris** milik SLB pada tanggal kejadian (5 dibuang: 3 Cameron sebelum April 2016, 2 ChampionX 2022 dan 2024). Satu baris "Cameron" Houston 2018 (NAICS 333132) kemungkinan juga Cameron milik SLB tetapi tidak dihitung karena nama tidak tegas.
- Per tahun (46): 2015: 1, 2016: 4, 2017: 5, **2018: 10, 2019: 11**, 2020: 3, 2021: 1, 2022: 2, 2023: 3, 2024: 4, 2025: 2. Puncak 2018-2019 bertepatan dengan bisnis hydraulic fracturing darat AS (OneStim) yang dijual akhir 2020.
- **Amputasi: 18 dari 46 (39%)**, hampir semua jari/ujung jari. Pembanding industri NAICS 213111+213112 (semua employer, n = 2.579): amputasi 30,1%.
- Bagian tubuh: jari/ujung jari mendominasi (sekitar 22 dari 51 baris cocok nama), konsisten dengan klaim SLB sendiri bahwa sekitar 50% cedera pribadi mengenai tangan, lengan, dan jari (Bagian 1.3).
- NAICS: 213112 (support activities for oil and gas operations) 31 baris; sisanya manufaktur (333132, 332911, 333914), distribusi (423840), dll. Negara bagian: Texas 31, Louisiana 9, Oklahoma 5, North Dakota 4.

Event OIICS 2 digit, SLB (n = 46) vs pembanding NAICS 213111+213112 (n = 2.579) [hitungan, `sir_slb_owned.py`]:

| Kode OIICS | Arti | SLB n (%) | Industri n (%) |
|---|---|---|---|
| 64 | Caught in / compressed by equipment | 12 (26,1%) | 729 (28,3%) |
| 62 | Struck by object or equipment | 11 (23,9%) | 669 (25,9%) |
| 60 + 65 | Contact unspecified / caught-entangled (kode 2023+) | 5 (10,9%) | 146 (5,7%) |
| 43 + 41 | Fall to lower level | 5 (10,9%) | 291 (11,3%) |
| 42 | Fall on same level | 4 (8,7%) | 109 (4,2%) |
| 53 | Exposure to temperature extremes (heat stress) | 4 (8,7%) | 105 (4,1%) |
| 31 + 32 | Fire / explosion | 0 | 192 (7,4%) |
| 2x | Transportation | 1 (2,2%, forklift nonroadway) | 102 (4,0%) |
| lain | listrik, bahan kimia, overexertion, nonclassifiable | 4 | sisanya |

Catatan: OIICS berganti versi mulai 2023 (kode 3-4 digit berubah), jadi gabungan 2 digit lintas versi bersifat kasar.

Narasi contoh (parafrase singkat, [dibaca] dari kolom Final Narrative):
1. 24 Feb 2018, Karnes City TX: tim rig down cement head + manifold dari rig floor memakai winch line; tangan pekerja terjepit, ujung jari teramputasi. (cementing, caught between)
2. 26 Mei 2018, Mentone TX: saat melepas tekanan sumur dan memindahkan jalur pompa, crown valve terbuka dan "blew up"; satu pekerja patah lengan, pekerja kedua juga cedera. (pelepasan tekanan, struck by; kandidat kejadian process safety)
3. 15 Sep 2018, Garden City TX: pekerja di atas BOP pada pressure control trailer menyelaraskan tool trap dengan kunci; kunci tergelincir, jatuh sekitar 7,5 kaki. (wireline pressure control, fall from height)
4. 5 Sep 2018, Mentone TX: setelah menarik wireline keluar lubang dan membongkar rangkaian 16 gun, pekerja pingsan karena heat stress. (perforasi/wireline, heat)
5. 29 Apr 2017, Flat TX: pekerja menurunkan treating iron setelah menyambung koneksi, kehilangan keseimbangan, beban jatuh menimpa. (pressure pumping, dropped object/manual handling)
6. 2 Agu 2016, Tilden TX: mengganti plug catcher, saat connection cap didorong, tangan terjepit, amputasi. (flowback/well testing, caught between)
7. 4 Jan 2023, Vidor TX: memasang bushing ke wellhead dibantu forklift, tangan terjepit antara mast forklift dan bushing, beberapa jari teramputasi. (wellhead/forklift, caught between)
8. 8 Jul 2023, New Baden TX: pekerja memanjat frac stack valve saat beban tak seimbang bergeser, jatuh 7 kaki. (frac tree / pressure pumping, fall from height)
9. 17 Jun 2024, Mansfield LA: memantau shaker saat shift luar ruangan, dehidrasi berujung gagal ginjal. (drilling fluids, heat)
10. 4 Okt 2018, Houston TX (Smith International): pekerja ditemukan di dalam housing vertical lathe dengan patah leher, rahang, rusuk. (manufaktur, caught in machinery)

### 3.2 Data inspeksi dan penegakan OSHA (establishment search / enforcement)

- Establishment search OSHA (`osha.gov/ords/imis/establishment.search`) mengembalikan halaman "Human Verification" (AWS WAF CAPTCHA). Tidak dicoba melewati. **Tidak ketemu**: jumlah inspeksi, inspeksi accident/fatality, standar dikutip, dan denda per tahun untuk Schlumberger Technology Corp.
- Katalog bulk DOL (`enforcedata.dol.gov/views/data_catalogs.php`) kini dirender JavaScript; tautan bulk OSHA tidak terbaca lewat fetch otomatis. API DOL butuh registrasi kunci (tidak dilakukan).
- Pencarian web hanya memunculkan rekaman inspeksi lama (1985-1989, mis. inspeksi accident Schlumberger Well Services New Iberia LA 1985 karena pekerja tenggelam, satu sitasi serius) [dari ringkasan]. Agregator pihak ketiga safetyrecord.org per lokasi (mis. Cleburne TX: 2 inspeksi 2012-2013, 1 pelanggaran, US$4.200) [dari ringkasan, bukan data DOL resmi].
- Halaman data fatalitas OSHA (`osha.gov/fatalities`) tidak menampilkan tautan berkas lewat fetch otomatis. **Tidak ketemu** daftar fatalitas OSHA untuk SLB.

## Bagian 4. BSEE

Metode: 2 pencarian web terarah (site:bsee.gov + Schlumberger + wireline/perforating/CT/cementing/well testing), lalu 18 PDF laporan investigasi BSEE (district dan panel, 2012-2026) yang muncul diunduh dan di-grep teks penuhnya untuk "Schlumberger", "SLB", "Smith International", "M-I SWACO", "Cameron". 2 PDF gagal diunduh (timeout www.bsee.gov). Daftar URL: `riset_A_unduhan\bsee\urls.txt`.

Hasil [dibaca]: **hanya 1 dari 16 laporan yang terbaca menyebut SLB**. Laporan BSEE district (form EV2010R) umumnya menyebut operator dan "contractor" tanpa nama, atau nama disunting (redacted), sehingga pencarian nama kontraktor lewat teks laporan BSEE tidak andal.

| Tanggal | Lokasi | Kejadian | Peran SLB | Sebab langsung dan dasar menurut BSEE | Sumber |
|---|---|---|---|---|---|
| 23 Jul 2013 | South Timbalier 220, sumur A-3, jack-up Hercules 265 (operator Walter Oil & Gas) | Blowout gas saat tripping out setelah perforasi TCP underbalanced dan sebelum gravel pack; 44 kru evakuasi dengan life boat, luka ringan (paparan ZnBr2), gas menyala setelah sekitar 13 jam, terbakar 71 jam, platform dan derrick hancur, kerugian >US$10 juta | Penyedia TCP gun "Schlumberger 4.72" TCP gun assembly", DST/packer "Schlumberger packer", ada "Schlumberger service representative" di rig. BOP stack buatan Cameron (saat itu belum milik SLB) | Panel: densitas brine ZnBr2 tidak dihitung untuk rentang suhu sumur sehingga overbalance hilang; kru rig floor tidak mengenali kick dini (trip tank naik 1 bbl saat pipa diam tidak ditindaklanjuti); penutupan BOP terlambat, erosi pasir; prosedur tanggap tidak memperhitungkan sifat kaustik fluida. Komite SME menilai "gun gas trapped below the packer" dan swabbing sebagai faktor kecil yang secara kumulatif bisa berkontribusi pada underbalance. Tanggung jawab utama ditujukan ke operator dan kontraktor rig, bukan SLB. | BSEE Panel Report ST 220, https://www.bsee.gov/sites/bsee.gov/files/southtimbalier-220-panel-report9-8-2015.pdf [dibaca] |

Klasifikasi: kejadian process safety (loss of well control, LOPC besar + kebakaran = setara Tier 1 API RP 754), fungsi perforasi/completion. SLB terlibat sebagai kontraktor jasa, bukan pihak penyebab utama.

Laporan lain yang dibaca dan tidak menyebut SLB (mis. EW 305 Talos 2020: grease seal unit wireline pecah karena influx gas; GC 389 Murphy 2024: pekerja tidak terlatih membongkar tool wireline) menunjukkan pola bahaya wireline offshore, tetapi kontraktornya tidak teridentifikasi [dari ringkasan pencarian; nama kontraktor tidak ada di teks].

Tidak ketemu: database insiden BSEE yang bisa disaring per nama kontraktor (BSEE incident statistics hanya per operator/kategori). BSEE INC (Incidents of Non-Compliance) juga diterbitkan ke operator, bukan kontraktor.

## Bagian 5. Pihak ketiga lain

### 5.1 Havtil (regulator Norwegia, dulu PSA): Gullfaks C, 25 Jan 2023 [dibaca, halaman ringkasan; PDF penuh belum dibuka]
Sumber: https://www.havtil.no/en/supervision/investigation-reports/2023/equinor--gullfaks-c--investigation-of-fractures-in-coiled-tubing/
- Kejadian: saat clean-up setelah operasi fracturing di sumur produksi, string coiled tubing patah di permukaan saat sirkulasi, disusul patahan lain dekat reel, injector head, dan di dalam sumur. Blind shear ram BOP CT diaktifkan untuk menutup sumur.
- Konsekuensi: personel di dek terpapar H2S, mungkin melampaui ceiling 10 ppm; potensi cedera akibat energi lentur string yang lepas.
- Sebab langsung: sulphide stress cracking akibat H2S yang terbentuk dari reaksi oxygen scavenger dengan asam sitrat yang dipompa; material CT rentan H2S.
- Sebab dasar: pencampuran bahan kimia, pemilihan material dan uji kompatibilitas, perencanaan dan manajemen perubahan, organisasi dan antarmuka, kapasitas dan keahlian.
- **Ketidaksesuaian untuk SLB**: SLB (penyedia jasa CT, peralatan, dan bahan kimia) tidak memastikan informasi kompatibilitas dan pencampuran kimia diolah dan dikomunikasikan ke pengguna. Ketidaksesuaian terpisah untuk Equinor (perencanaan).
- Klasifikasi: CT, process safety (LOPC H2S; tier API RP 754 tidak bisa dipastikan dari ringkasan), juga integritas aset (kegagalan material tubular). Sangat relevan untuk Chamber 2.

### 5.2 NRC (AS): sumber radioaktif well logging
- **EA-03-010, Schlumberger Technology Corporation** [dibaca]: https://www.nrc.gov/reading-rm/doc-collections/enforcement/actions/materials/ea03010. Pada 21 Mei 2002 setelah job logging dekat Havre, Montana, kru melepas sumber Cs-137 1,3 Ci dari tool tetapi tidak mengembalikannya ke kontainer berperisai; dua anggota kru memalsukan catatan survei radiasi yang tidak dilakukan. Sumber tertinggal di rig floor sekitar 56 jam; 31 anggota publik (pekerja ladang minyak) terpapar, 13 melampaui batas tahunan 0,1 rem (paparan 0,2-0,4 rem). Pelanggaran disengaja (willful). Denda sipil US$90.000, Severity Level III.
- Event Notification Report 27 Okt 2014: sumber Cs-137 125 mCi milik STC hilang di kaverna Strategic Petroleum Reserve (Louisiana) dan ditinggalkan di tempat (abandoned in place) [dari ringkasan pencarian].
- Event Notification Report 19 Sep 2017: Agreement State Alabama, "well logging sources stuck down hole", licensee Schlumberger [dari ringkasan pencarian].
- Hitungan sistematis jumlah event NRC per tahun untuk Schlumberger: **tidak dilakukan** (ENR berupa halaman harian; tidak ada filter licensee yang bisa diakses otomatis).

### 5.3 UK HSE: Schlumberger Oilfield UK, Ensco 101, April 2008 [dari ringkasan]
Sumber sekunder: Irwin Mitchell (Des 2010) https://www.irwinmitchell.com/newsandmedia/2010/december/schlumberger-oilfield-uk-fined-over-radiation-safety-breach ; The Scotsman (403 saat dibuka). Sumber radioaktif tidak terpasang dengan benar saat persiapan dan tergeletak di drill floor rig Ensco 101 (Laut Utara, sekitar 200 mil dari Dundee) sekitar 4 jam; dilaporkan 14 karyawan terpapar (satu sumber saja). Denda £300.000 setelah pengakuan bersalah dini (semula £450.000). Inspektur HSE: risiko pekerja gagal memuat sumber dengan benar tidak teridentifikasi dalam penilaian risiko perusahaan.
Pola yang sama dengan kasus NRC 2002: sumber logging tertinggal di rig floor karena langkah pengembalian ke kontainer dan survei radiasi tidak dijalankan.

### 5.4 Violation Tracker (Good Jobs First), agregasi data agensi [dibaca dari halaman parent "Schlumberger", sekunder]
Sumber: https://violationtracker.goodjobsfirst.org/parent/schlumberger (diambil via curl; WebFetch 403). Sejak 2000 untuk perusahaan yang kini dimiliki SLB: 59 rekaman, total US$246,8 juta, didominasi sanksi ekonomi OFAC (US$234,1 juta). Kelompok "safety-related offenses": 27 rekaman, US$400.435; "workplace safety or health violation": 20 rekaman, US$249.769. Semua entri OSHA yang tampil bernilai >= US$5.000 (ambang tampilan diduga), jadi sitasi kecil tidak terlihat.
Rekaman OSHA untuk entitas yang sudah milik SLB pada tahunnya, 2015-2026 [hitungan dari daftar]: STC 2015 US$5.600; Smith International 2015 US$21.000; STC 2018 US$7.760; STC 2019 US$26.520; "Schlumberger" 2019 US$15.706; STC 2020 US$5.852; STC 2021 US$18.431; STC 2023 US$9.375; STC 2025 US$9.458; ChampionX 2026 US$33.100. Total sekitar **US$152.800 dalam 10 rekaman**. Rincian standar yang dikutip tidak terlihat di halaman ringkasan.

### 5.5 Lain-lain
- Kematian karyawan di fasilitas Schlumberger Sugar Land TX (berita ABC13, kemungkinan Januari 2021); penyebab tidak disebut [dari ringkasan].
- NOPSEMA: ada formulir "investigation brief" dengan duty holder Schlumberger Australia Pty Ltd (kantor Perth), isi kosong [dari ringkasan]; tidak bernilai bukti.
- US CSB: tidak ditemukan investigasi CSB yang menjadikan SLB pihak utama.
- Kecelakaan bahan peledak perforasi yang melibatkan SLB dengan laporan regulator: **tidak ketemu**.

## Bagian 6. Klasifikasi insiden ke kategori IOGP

Klasifikasi manual dari narasi (OSHA SIR, BSEE, Havtil, NRC, UK HSE). "PS" = process safety menurut API RP 754 (LOPC); "KK" = keselamatan kerja (personal). "?" = fungsi tidak bisa dipastikan dari narasi. Nomor SIR mengacu urutan baris di `riset_A_hasil\sir_slb_rows.csv`.

### 6.1 Insiden OSHA SIR (46, semua KK; tanggal M/D/Y diubah ke Y-M-D)

| No | Tanggal | Lokasi | Kategori IOGP | Fungsi |
|---|---|---|---|---|
| 1 | 2015-04-08 | Houston TX (M-I SWACO, gudang) | dropped object | lainnya (gudang) |
| 5 | 2016-05-12 | Maurice LA, rig floor | caught in/between | ? |
| 6 | 2016-08-02 | Tilden TX, plug catcher | caught in/between | well testing/flowback |
| 7 | 2016-08-04 | Midland TX, rig down | exposure (panas) | ? |
| 8 | 2016-09-27 | Tilden TX, flare stack jatuh dari trailer | dropped object | well testing |
| 9 | 2017-02-07 | Williston ND, hatch tangki kimia | caught in/between | transport/kimia |
| 10 | 2017-04-29 | Flat TX, treating iron | dropped object | pressure pumping |
| 11 | 2017-07-18 | Big Lake TX, kabel light plant | caught in/between | lainnya |
| 12 | 2017-09-04 | Pecos TX, ujung jari teramputasi | caught in/between (kemungkinan) | ? |
| 13 | 2017-09-04 | El Reno OK, valve bar | slip/trip/jatuh sama level | pressure pumping |
| 14 | 2018-02-24 | Karnes City TX, cement head | caught in/between | cementing |
| 15 | 2018-05-26 | Mentone TX, crown valve "blew up" saat bleed-off | struck by (pelepasan tekanan); kandidat PS | pressure pumping/well service |
| 16 | 2018-07-12 | Midland TX, valve POD | caught in/between | pressure pumping |
| 17 | 2018-07-27 | Catarina TX, plug valve | lainnya (overexertion) | pressure pumping |
| 18 | 2018-07-29 | Jourdanton TX (Xtreme Coil), sengatan listrik | exposure (listrik) | CT (bengkel) |
| 19 | 2018-09-05 | Mentone TX, setelah bongkar 16 gun | exposure (panas) | perforasi/wireline |
| 20 | 2018-09-15 | Garden City TX, jatuh dari BOP pressure control | fall from height | wireline |
| 21 | 2018-09-19 | Garden City TX, percikan kimia | exposure (kimia) | pressure pumping (kemungkinan) |
| 22 | 2018-10-03 | Larose LA, multi-sample tool | caught in/between | wireline (bengkel) |
| 23 | 2018-10-04 | Houston TX (Smith), vertical lathe | caught in/between | manufaktur |
| 24 | 2019-01-02 | San Augustine TX, jatuh dari flatbed | fall from height | transport/kimia |
| 25 | 2019-01-11 | Jourdanton TX (Xtreme Coil), plunger | caught in/between | CT (bengkel) |
| 26 | 2019-01-22 | White Earth ND, licin di containment | slip/trip | ? |
| 27 | 2019-02-22 | Blossburg PA, licin saat rigging | slip/trip | ? |
| 28 | 2019-02-25 | Williston ND (Rod Lift), es | slip/trip | artificial lift |
| 29 | 2019-04-01 | Dilley TX, perawatan pompa | caught in/between | pressure pumping (kemungkinan) |
| 30 | 2019-05-17 | Odessa TX, pin tail bearing | caught in/between | ? |
| 31 | 2019-07-20 | Von Ormy TX, tangga frac pump | fall from height | pressure pumping |
| 32 | 2019-08-25 | Williston ND, bench grinder | caught in/between | bengkel |
| 33 | 2019-08-27 | Pyote TX, tongs | caught in/between | ? (well services) |
| 34 | 2019-10-14 | Midland TX, centrifuge slide | struck by | drilling fluids (M-I) |
| 35 | 2020-02-17 | Crane TX (Rod Lift), outrigger crane | caught in/between | artificial lift/lifting |
| 36 | 2020-09-17 | Longview TX, forklift di wellsite | exposure (panas) | ? |
| 37 | 2020-11-03 | Maurice LA, perawatan BOP | caught in/between | pressure control |
| 38 | 2021-08-16 | Lancaster OH (Cameron), jib crane | caught in/between | manufaktur |
| 40 | 2022-08-18 | Von Ormy TX, serpihan ke mata | struck by | bengkel |
| 41 | 2022-11-09 | Houston TX, bit jatuh dari furnace | dropped object | manufaktur |
| 42 | 2023-01-04 | Vidor TX, bushing wellhead + forklift | caught in/between | wellhead |
| 43 | 2023-02-02 | Oklahoma City (Cameron), rubber mill | caught in/between | manufaktur |
| 44 | 2023-07-08 | New Baden TX, frac stack | fall from height | pressure pumping (frac tree) |
| 45 | 2024-04-12 | Bartlesville OK, motor jatuh dari forklift | dropped object | manufaktur |
| 46 | 2024-06-17 | Mansfield LA, shaker | exposure (panas) | drilling fluids |
| 47 | 2024-07-17 | Midland TX, landing joint workover | caught in/between | well services |
| 48 | 2024-09-13 | Ville Platte LA (Cameron), terpeleset | slip/trip | manufaktur |
| 50 | 2025-06-30 | Bartlesville OK, stator | caught in/between | manufaktur |
| 51 | 2025-11-04 | Oklahoma City (Cameron), J-hook crane | caught in/between | manufaktur |

### 6.2 Insiden dari sumber lain

| Insiden | Tanggal | Sumber | Kategori IOGP | Fungsi | KK / PS |
|---|---|---|---|---|---|
| Blowout + kebakaran Hercules 265, ST 220 | 2013-07-23 | BSEE panel [dibaca] | explosion/fire/burns | perforasi (TCP) / completion | PS, setara Tier 1 (SLB kontraktor, bukan penyebab utama) |
| Patahnya CT + paparan H2S, Gullfaks C | 2023-01-25 | Havtil [dibaca] | exposure (kimia) | coiled tubing | PS (LOPC H2S), tier tak pasti; ketidaksesuaian SLB |
| Sumber Cs-137 tertinggal di rig floor 56 jam, Montana | 2002-05-21 | NRC EA-03-010 [dibaca] | exposure (radiasi) | wireline logging | KK/radiasi (bukan LOPC API 754) |
| Sumber radioaktif tergeletak di drill floor Ensco 101 | 2008-04 | UK HSE via sekunder [dari ringkasan] | exposure (radiasi) | wireline logging | KK/radiasi |
| Sumber Cs-137 hilang di kaverna SPR Louisiana | 2014-10 | NRC ENR [dari ringkasan] | lainnya (kehilangan sumber) | wireline logging | radiasi, tanpa korban |
| Sumber logging tersangkut di lubang, Alabama | 2017-09 | NRC ENR [dari ringkasan] | lainnya | wireline logging | radiasi, tanpa korban |
| Kematian karyawan di fasilitas Sugar Land | 2021 (?) | ABC13 [dari ringkasan] | tidak diketahui | lainnya | KK |

### 6.3 Pareto sederhana [hitungan dari 6.1 dan 6.2; 53 insiden, 46 di antaranya SIR AS]

| Kategori IOGP | Jumlah | % | Kumulatif |
|---|---|---|---|
| Caught in/under/between | 22 | 41,5% | 41,5% |
| Exposure (panas 4, kimia 2, radiasi 2, listrik 1) | 9 | 17,0% | 58,5% |
| Struck by + dropped object (line of fire non-caught) | 8 (dropped 5, struck by lain 3) | 15,1% | 73,6% |
| Slip/trip/jatuh sama level | 5 | 9,4% | 83,0% |
| Fall from height | 4 | 7,5% | 90,6% |
| Explosion/fire/burns | 1 | 1,9% | 92,5% |
| Land transport | 0 | 0% | 92,5% |
| Lainnya/tidak diketahui (overexertion 1, kehilangan/tersangkut sumber 2, tak diketahui 1) | 4 | 7,5% | 100% |

Interpretasi dan batasan:
- Data ini **bias ke cedera berat non-fatal di AS** (SIR) dan tidak memuat satu pun dari 18 fatalitas yang SLB laporkan 2019-2025 (penyebabnya tidak dipublikasikan). Kategori pembunuh utama versi IOGP (line of fire, transport darat) tidak terwakili adil: SIR tidak memuat fatalitas, dan kecelakaan jalan raya fatal tidak masuk.
- Dua kategori yang paling konsisten lintas sumber: (1) **caught in/between, khususnya jari/tangan** (SIR 22 kasus; amputasi 39% vs industri 30%; klaim SLB sendiri bahwa sekitar 50% cedera mengenai tangan/lengan/jari), dan (2) **kegagalan kendali bahaya spesifik wellsite**: sumber radioaktif tertinggal di rig floor (2002, 2008), pelepasan tekanan/LOPC (ST 220 2013, crown valve 2018, Gullfaks C 2023).
- Fungsi yang paling sering muncul di SIR wellsite: pressure pumping (sekitar 9-10 kasus, terkonsentrasi 2017-2019 sebelum OneStim dijual), wireline/perforasi (4), well testing/flowback (2), cementing (1), CT (2, bengkel). Sejumlah besar (sekitar 14) terjadi di bengkel/manufaktur, bukan wellsite.

## Bagian 7. Bukti yang melawan narasi "K3 SLB bermasalah"

1. **Tren TRIR membaik jangka panjang** [dibaca]: TRIR karyawan+kontraktor 1,10 (2019) ke 0,63-0,64 (2025), LTIR 0,52 ke 0,35. Catatan: sebagian penurunan 2019-2020 adalah efek portofolio (jual OneStim) dan pandemi; 2022-2024 justru naik (0,59 ke 0,70) sebelum turun lagi 2025.
2. **Fatalitas rendah relatif terhadap jam kerja** [dibaca]: 0 fatalitas tahun 2023 (FAR 0), 1 fatalitas 2025 (FAR 0,27 per 100 juta jam) dari sekitar 373 juta jam kerja [hitungan]. Bandingkan dengan FAR IOGP 2025 yang dikumpulkan subagen B (tidak dihitung di sini agar tidak duplikasi).
3. **Data diaudit pihak ketiga dan cakupan 100% kontraktor** [dibaca]: PwC (2019-2021) dan attest pihak ketiga (2024-2025); cakupan jam kerja kontraktor 100%. Ini lebih transparan daripada banyak kontraktor jasa lain (tidak diverifikasi pembandingnya).
4. **Automotive Accident Rate stabil rendah** sekitar 0,21-0,30 per juta mil (2019-2025) dengan armada >25.000 kendaraan [dibaca]; SLB diperingkat kedua terbaik di kategorinya oleh NETS (2023) [dibaca, klaim SLB].
5. **Jejak SIR SLB kecil dibanding industri**: 46 laporan cedera berat SLB dari 2.579 laporan NAICS 213111/213112 (sekitar 1,8%) dalam 11 tahun di negara bagian federal OSHA [hitungan; tanpa penyebut jam kerja AS sehingga bukan rate]. Tidak ada satu pun SIR SLB berkategori fire/explosion, padahal di industri 7,4%.
6. **Penalti OSHA kecil**: sekitar US$152.800 dalam 10 rekaman >= US$5.000 selama 2015-2026 (Violation Tracker) [hitungan dari sumber sekunder]; MSHA 2025: 0 fatalitas, assessment sekitar US$6.800 [dibaca].
7. **Penghargaan pihak ketiga**: Energy Workforce & Technology Council Gold Award (recordable rate terendah, kategori >15 juta jam paparan) 2024 dan 2025 [dibaca, klaim SLB di SR24/SR25].
8. **Pada insiden besar offshore AS (ST 220, 2013), BSEE menempatkan penyebab utama pada operator dan kontraktor rig**, bukan SLB [dibaca].

Bukti yang tetap mendukung narasi masalah: kenaikan TRIR 2022-2024; 18 fatalitas 2019-2025 tanpa rincian penyebab publik; porsi amputasi di SIR lebih tinggi dari industri; dua kasus sumber radioaktif tertinggal di rig floor dengan pelanggaran disengaja (NRC 2002); ketidaksesuaian SLB di Gullfaks C 2023 terkait komunikasi kompatibilitas kimia.

## Bagian 8. Celah

Yang dicari tetapi tidak ketemu atau tidak bisa diakses:
1. **OSHA establishment search dan accident detail** (`osha.gov/ords/imis/...`): diblokir halaman "Human Verification" (AWS WAF CAPTCHA, HTTP 405). Tidak dicoba dilewati. Satu percobaan WebFetch ke halaman accident detail ditolak oleh pengaturan izin sesi. Akibatnya jumlah inspeksi, inspeksi fatality/accident, standar dikutip, dan denda per tahun untuk Schlumberger Technology Corp **tidak ketemu** dari sumber primer.
2. **Bulk data enforcement DOL** (`enforcedata.dol.gov`): halaman katalog dirender JavaScript; API DOL butuh registrasi kunci (tidak dilakukan).
3. **Data fatalitas OSHA** (`osha.gov/fatalities`): tautan berkas tidak terbaca lewat fetch otomatis.
4. **Tautan dataset SIR di situs OSHA rusak** (November 2025 = 404); dipakai berkas Desember 2025 yang ada.
5. **Penyebab 18 fatalitas SLB 2019-2025**: SLB tidak mempublikasikan. Tidak ketemu di 10-K maupun laporan keberlanjutan.
6. **Indikator leading, near-miss rate, HiPo, Stop Work, Tier 1/2 PSE, jumlah ZTE**: diklaim ada secara internal, tidak dipublikasikan. Indeks SASB SR24 merujuk near-miss frequency ke hlm. 53 tetapi angkanya tidak ada.
7. **Adopsi resmi IOGP Life-Saving Rules (Report 459)**: SLB menyebut "Life-Saving Rules" tetapi rujukan eksplisit ke IOGP 459 tidak ditemukan di bahan yang dibaca.
8. **BSEE**: laporan district umumnya tidak menamai kontraktor; tidak ada database insiden BSEE per kontraktor. Dua PDF BSEE timeout.
9. **NRC**: hitungan sistematis Event Notification Reports yang menyebut Schlumberger per tahun tidak dilakukan (tidak ada filter otomatis); hanya contoh.
10. **UK HSE Ensco 101 (2008)**: artikel The Scotsman 403; data dari ringkasan sekunder. Register penuntutan HSE tidak dibuka.
11. **Havtil Gullfaks C**: hanya halaman ringkasan yang dibaca; PDF laporan penuh belum dibuka.
12. Tidak ada temuan insiden SLB di Indonesia (sesuai catatan awal; tidak diriset ulang).

