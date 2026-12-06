# Lanskap Teknis ML untuk Low-Carbon Petroleum Operations & Intelligent Emissions Management (Chamber 3, IPFEST 2027) dan Kandidat Masalah

Catatan metode (baca dulu):
- Tanggal riset: 2026-12-06. Konteks case dibaca dari `C:\Uner\Lomba\IPfest ITB\Penyisihan\KB_IPFEST2027_Hackathon\00_lomba_dan_case\sumber_asli\booklet_preliminary_case.txt` (Chamber 3: "detect and quantify methane leaks from sensor or imagery data, predict flaring and venting events from operational parameters, or monitor and forecast carbon intensity per barrel produced"; target NZE 2060; deadline abstrak 5 Januari 2027).
- Kuota WebSearch sesi ini habis di tengah riset (limit bersama 200 pencarian). Setelah itu saya hanya membuka URL primer yang sudah diketahui lewat WebFetch. Akibatnya beberapa topik tidak sempat dicari (ditandai di bagian Gaps).
- Label yang dipakai: **[TERVERIFIKASI]** = halaman sumber dibuka langsung pada sesi ini; **[SNIPPET]** = angka berasal dari ringkasan hasil pencarian, halaman sumbernya tidak berhasil dibuka (403/404/paywall) sehingga perlu dicek ulang sebelum dikutip di abstrak; **[BELUM DIVERIFIKASI]** = dari ingatan penulis, hanya ditaruh di Gaps sebagai pointer.
- Semua angka di "Cited Findings" punya URL. Angka tanpa URL yang bisa dibuka dipindah ke Gaps.

---

## 1. Methane: sumber emisi, workflow konvensional (LDAR), teknologi deteksi dan limit-nya, serta state of the art ML

### Takeaway
Workflow konvensional (inventory berbasis emission factor + survei LDAR periodik dengan handheld/OGI) terdokumentasi meleset jauh dari pengukuran: survei aerial di AS menemukan loss rate 2.95% (sekitar 3x inventory pemerintah) dan 0.05–1.66% well site menyumbang 50–79% emisi. ML sudah operasional untuk deteksi plume satelit (MARS-S2L: 78% plume terdeteksi pada FPR 8%), tetapi limit deteksi satelit publik masih kelas 1–3 t/h (Sentinel-2/Landsat) dan kuantifikasi masih punya error besar (hanya 55% estimasi satelit berada dalam ±50% nilai meter).

### Cited Findings

**A. Sumber emisi dan skala**
- [TERVERIFIKASI] 2025: emisi metana fosil global 124 Mt/tahun; "oil is the largest source at 45 Mt, followed by coal at 43 Mt, and natural gas at 36 Mt"; sektor fosil sekitar 35% emisi metana antropogenik — [IEA Global Methane Tracker 2026, Key findings](https://www.iea.org/reports/global-methane-tracker-2026/key-findings)
- [TERVERIFIKASI] Upstream menyumbang 80% metana oil and gas; downstream (terutama transport gas) 20%. Abandoned oil and gas wells sekitar 3.5 Mt (2025) — [IEA GMT 2026, Understanding methane emissions](https://www.iea.org/reports/global-methane-tracker-2026/understanding-methane-emissions). Catatan konflik: halaman ini menulis oil ~44 Mt, gas ~34 Mt, coal ~39 Mt, sedangkan Key findings menulis 45/36/43 Mt; kemungkinan beda perlakuan abandoned facilities, belum dikonfirmasi.
- [TERVERIFIKASI] Sumber emisi metana migas menurut Ditjen Migas: flaring (pembakaran tidak sempurna), fugitive dari kebocoran pipa, pompa, kompresor, dan venting — [Ditjen Migas ESDM, 11 Juni 2026](https://migas.esdm.go.id/post/Pemerintah-Inventarisasi-Pengelolaan-Emisi-Metana-di-Industri-Migas-Siapkan-Langkah-Strategis-dan-Regulasi)
- [TERVERIFIKASI] Dalam satu studi yang dikutip IEA, 55–60% site yang dikunjungi tidak menunjukkan emisi dan top 10% sumber menyumbang sekitar 90% metana teramati — [IEA GMT 2026, Understanding methane emissions](https://www.iea.org/reports/global-methane-tracker-2026/understanding-methane-emissions)

**B. Gap inventory vs measurement dan super-emitter**
- [TERVERIFIKASI] Sherwin et al. (2024, Nature, DOI 10.1038/s41586-024-07117-5): 15 survei aerial, hampir satu juta site; loss rate rata-rata tertimbang 6 region 2.95% (95% CI 2.79–3.14%) dari produksi gas, kira-kira 3x estimasi inventory pemerintah; rentang region 0.75% sampai 9.63%; 0.05–1.66% well site menyumbang 50–79% emisi well site di 11 dari 15 survei; midstream 18–57% emisi regional; nilai gas hilang sekitar US$1 miliar/tahun dan social cost US$9.3 miliar/tahun — [Stanford EAO, ringkasan paper](https://eao.stanford.edu/publications/journal-articles/us-oil-and-gas-system-emissions-nearly-one-million-aerial-site); [DOI](https://www.nature.com/articles/s41586-024-07117-5)
- [TERVERIFIKASI] Cusworth et al. (2026, Nature Communications, DOI 10.1038/s41467-026-68804-7): super-emitter (>100 kg CH4/h) menyumbang sekitar 50% (rentang 37–73%) emisi regional Permian New Mexico; >500 sumber super-emitting, sekitar 300 teramati pada beberapa hari; durasi median event pendek sekitar 2.4 jam; 18 event "unbounded" (kebanyakan dari compressor) memancar sepanjang kampanye sekitar 2.5 minggu — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936207)
- [TERVERIFIKASI] Lauvaux et al. (2021 preprint; terbit di Science 2022): ratusan pelepasan sangat besar dari TROPOMI 2019–2020 setara 8–12% emisi metana produksi oil and gas global — [arXiv 2105.06387](https://arxiv.org/abs/2105.06387)
- [TERVERIFIKASI] Indonesia: IEA mencatat ketersediaan measured data untuk Indonesia "none" — [IEA GMT 2026, Key findings](https://www.iea.org/reports/global-methane-tracker-2026/key-findings)
- [TERVERIFIKASI] Contoh under-reporting Indonesia (batu bara, bukan migas): analisis independen yang dikutip menyebut intensitas metana tambang batu bara 12.5x lebih tinggi dari emission factor resmi — [Petromindo, 5 Mei 2026](https://www.petromindo.com/news/article/indonesia-ranks-2nd-in-fossil-fuel-methane-emissions-in-south-and-se-asia-iea-says)

**C. Workflow konvensional LDAR dan bukti lapangan Indonesia**
- [TERVERIFIKASI] Kampanye LDAR intensif World Bank GFMR + Pertamina di PT Badak NGL (Desember 2025): >21,000 komponen disurvei, >247 kebocoran signifikan ditemukan dalam <2 minggu; sekitar 100 diperbaiki di tempat dan 80 lagi dalam bulan-bulan berikutnya; reduksi sekitar 145 t CH4/tahun (naik ke hampir 200 t/tahun bila semua diperbaiki); biaya survei <US$50,000; payback sekitar 4 bulan; abatement cost sekitar $9/tCO2e; replikasi ke aset Pertamina lain pada 2026 berpotensi menangkap tambahan 4,000 t CH4/tahun (sekitar US$3 juta gas/tahun) — [World Bank feature, 2 Juni 2026](https://www.worldbank.org/en/news/feature/2026/06/02/where-the-gas-went-fixing-leaks-to-boost-savings-and-energy-security-in-indonesia)
- [TERVERIFIKASI] Keterbatasan pelaporan Indonesia: pelaporan GHG/metana online belum tersedia, data dikumpulkan manual dari laporan operator; pemerintah sedang melakukan "inventarisasi untuk pengelolaan atau manajemen metana" — [Ditjen Migas, 11 Juni 2026](https://migas.esdm.go.id/post/Pemerintah-Inventarisasi-Pengelolaan-Emisi-Metana-di-Industri-Migas-Siapkan-Langkah-Strategis-dan-Regulasi)
- [TERVERIFIKASI] OGI tidak memberi hasil kuantitatif/ukuran leak secara langsung (motivasi VideoGasNet) — [Stanford EAO, VideoGasNet](https://eao.stanford.edu/publications/journal-articles/videogasnet-deep-learning-natural-gas-methane-leak-classification)
- [TERVERIFIKASI] US EPA: fase-out routine flaring associated gas berlaku 7 Mei 2026; proposal Oktober 2026 mengusulkan mencabut Super Emitter Program (lihat bagian 4) — [Greenberg Traurig, Okt 2026](https://www.gtlaw.com/ar/insights/2026/10/epas-second-oooobc-proposal-associated-gas-flaring-super-emitter-program)

**D. Teknologi deteksi dan limit of detection**
- [TERVERIFIKASI] Jacob et al. (2022, ACP, DOI 10.5194/acp-22-9617-2022): dua kelas instrumen, area flux mapper (presisi <1%, pixel 0.1–10 km) dan point source imager; kelas threshold: GHGSat ~100 kg/h, Carbon Mapper ~100 kg/h, WorldView-3 ~100 kg/h (permukaan terang), PRISMA/EnMAP ~500 kg/h, MethaneSAT ~500 kg/h, Sentinel-2/Landsat 1,000–10,000 kg/h, TROPOMI >~25,000 kg/h — [ACP](https://acp.copernicus.org/articles/22/9617/2022/)
- [TERVERIFIKASI] Sherwin et al. (2024, AMT, DOI 10.5194/amt-17-765-2024), single-blind 9 satelit, 82 controlled release (Okt–Nov 2022), 134 estimasi dari 6 tim: emisi terkecil terdeteksi (t/h) WorldView-3 0.0332; GHGSat-C 0.401; PRISMA 0.414; Ziyuan-1 1.03; EnMAP 1.10; Sentinel-2 1.19; Gaofen-5 1.26; Landsat 8/9 1.39. 0 false positive; 41 false negative (30% estimasi), 25 di antaranya pada Sentinel-2 dan Landsat; 55% estimasi non-zero berada dalam ±50% nilai meter (63% tanpa Maxar). Caveat penulis: lokasi gurun, lokasi release diketahui, jadi belum tentu representatif lapangan — [AMT](https://amt.copernicus.org/articles/17/765/2024/)
- [TERVERIFIKASI] Varon et al. (2021, AMT, DOI 10.5194/amt-14-2771-2021): Sentinel-2 limit deteksi sekitar 3 t/h (2.6 t/h Hassi Messaoud, 3.5 t/h Korpezhe); presisi kolom 30–90% di permukaan favorable, 49% savanna, >200% di urban/farmland; butuh permukaan homogen dan arid — [AMT](https://amt.copernicus.org/articles/14/2771/2021/)
- [TERVERIFIKASI] El Abbadi et al. (2024, ES&T, DOI 10.1021/acs.est.4c02439), aircraft: >700 pengukuran single-blind dalam 6 minggu; release 1 sampai >1,500 kg CH4/h; pesawat konsisten mengkuantifikasi >10 kg/h; GHGSat-AV dan Insight M mendeteksi <5 kg/h; parity slope imaging spectrometer 0.76–1.13 dengan R² 0.61–0.93 — [Stanford EAO](https://eao.stanford.edu/publications/journal-articles/technological-maturity-aircraft-based-methane-sensing-greenhouse-gas)
- [TERVERIFIKASI] MethaneSAT: kontak hilang 20 Juni 2025, satelit kehilangan daya dan "likely not recoverable"; tidak ada pengganti diumumkan; data yang sudah diunduh tetap diproses — [MethaneSAT, 1 Juli 2025](https://methanesat.org/project-updates/methanesat-loses-contact-satellite). IEA mencatat MethaneSAT sempat mencakup 16 negara — [IEA GMT 2026](https://www.iea.org/reports/global-methane-tracker-2026/key-findings)
- [SNIPPET] Tanager-1 (Carbon Mapper/Planet) diluncurkan Agustus 2024 dan data plume-nya publik lewat Carbon Mapper data portal — [CleanTechnica, 21 Juli 2025](https://cleantechnica.com/2025/07/21/methanesats-silence-wont-save-methane-emitters-from-scrutiny/?amp=1)

**E. Continuous monitoring (fixed sensor) dan controlled release METEC**
- [SNIPPET] Preprint METEC (Nov 2024, belum peer-review): 6 solusi punya 90% detection limit dalam rentang 0.5–6.8 kg CH4/h; mean relative quantification error 33.4–96.1% untuk leak 0.1–1 kg/h (3 solusi) dan 2.8–32.8% untuk leak lebih besar (9 solusi) — [ChemRxiv](https://chemrxiv.org/engage/chemrxiv/article-details/673f839a5a82cea2fa46b483)
- [TERVERIFIKASI] Cheptonui et al. (2025, Elementa, DOI 10.1525/elementa.2025.00020), 3 solusi CM: semua underestimate, percentage error −41 sampai −82% (contoh: release 1063 kg diestimasi 244 kg); time to detection 5.5–21.2 jam; hanya 7–71% estimasi sample-based berada dalam factor of 3 — [METEC, Colorado State University](https://metec.colostate.edu/continuous-monitoring-solutions/)
- [SNIPPET] Ilonze et al. (2024, ES&T 58(25), 10941–10955) adalah evaluasi single-blind CM di METEC; program ADED berjalan 2021–2024 dan digantikan ADED 2.0 — [METEC ADED](https://metec.colostate.edu/aded/)

**F. ML: plume detection dan segmentation**
- [TERVERIFIKASI] MARS-S2L (UNEP IMEO; arXiv 2511.21777, v3 24 April 2026): dilatih pada >80,000 citra Sentinel-2/Landsat; mengidentifikasi 78% plume dengan false positive rate 8% pada 697 site yang belum pernah dilihat; operasional: 2,776 notifikasi ke 25 negara, 6 persistent emitter termitigasi (termasuk super-emitter di Aljazair sekitar 27,000 t CH4/tahun) — [arXiv](https://arxiv.org/abs/2511.21777)
- [SNIPPET] MARS-S2L: tiap hari 06:30 GMT citra baru atas ~3,800 emitter diproses; semua plume divalidasi manual minimal dua analis sebelum dipublikasi; dataset ~87,000 pasang citra dengan >5,600 plume terverifikasi; lisensi data/model CC BY-NC-SA, kode LGPL v3 — [marss2l docs](https://unep-imeo-mars.github.io/marss2l/); [Hugging Face dataset card](https://huggingface.co/datasets/UNEP-IMEO/MARS-S2L/blob/main/README.md)
- [TERVERIFIKASI] CH4Net (Vaughan et al., 2024, AMT, DOI 10.5194/amt-17-2583-2024): U-Net, 13 band Sentinel-2; 10,046 tile (925 berplume) dari 23 site super-emitter Turkmenistan 2017–2021; test 2021 scene-level: accuracy 0.80, precision 0.30, recall 0.84, FPR 0.24; baseline MBMP: precision 0.11, recall 0.24; pixel-level IoU 0.57 (baseline 0.50). Limitasi: hanya semi-arid Turkmenistan, false positive dari permukaan terang dan awan tipis, label dari satu annotator, tidak mengkuantifikasi emisi — [AMT](https://amt.copernicus.org/articles/17/2583/2024/)
- [TERVERIFIKASI] STARCOP / HyperSTARCOP (Růžička et al., 2023, Scientific Reports, DOI 10.1038/s41598-023-44918-6): U-Net + MobileNetV2 (~6.6M parameter) pada AVIRIS-NG Permian; 1,878 plume event; F1 plume kuat 81.96 vs baseline mag1c 67.45; F1 plume lemah 43.42 vs 39.95; FPR per tile 43.66 vs 75.43; zero-shot ke EMIT: F1 49.45 vs 35.25 (precision 73.17, recall 38.78). Failure mode: false positive mag1c di urban, atap, badan air, panel surya, jalan; recall turun; IoU tidak dilaporkan; dataset hanya Permian — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10656523/)
- [TERVERIFIKASI] MethaneMapper (Kumar et al., CVPR 2023): transformer hyperspectral, 0.63 mAP, ~5x lebih kecil dari SOTA saat itu; dataset >1,200 flight line AVIRIS-NG 2015–2022 dengan >4,000 plume site — [arXiv 2304.02767](https://arxiv.org/abs/2304.02767)
- [TERVERIFIKASI] Herec et al. (arXiv 2606.03675, 2 Juni 2026): Mag1c-SAS ~80x lebih cepat dari Mag1c; dipasangkan LinkNet memberi AUPRC >30 pp di atas baseline Mag1c pada EMIT-MSeg dan F1 ~4 pp lebih tinggi pada STARCOP; untuk deteksi onboard satelit — [arXiv](https://arxiv.org/abs/2606.03675)
- [TERVERIFIKASI] Rouet-Leduc et al. (arXiv 2308.11003, 2023): deep learning pada Sentinel-2 dengan klaim kualitatif "dramatically reduced false positive rates"; angka threshold tidak ada di abstrak — [arXiv](https://arxiv.org/abs/2308.11003)
- [SNIPPET] Satu paper segmentasi Sentinel-2 (2025) melaporkan F1 78.39% pada validation set — [arXiv 2508.16282](https://arxiv.org/html/2508.16282v1)

**G. ML: OGI video**
- [TERVERIFIKASI] GasNet (Wang et al., 2019/2020): ~1 juta frame berlabel; leak 5.3–2,051.6 g CH4/h; jarak 4.6–15.6 m; akurasi deteksi sampai 99%; >97% untuk leak besar (~710 g/h) pada ~5–7 m; >94% pada ~5–10 m; pada ~13–16 m hanya baik untuk leak >950 g/h, selain itu turun cepat — [arXiv 1904.08500](https://arxiv.org/abs/1904.08500)
- [TERVERIFIKASI] VideoGasNet (Wang et al., 2022, Energy, DOI 10.1016/j.energy.2021.121516): 3D CNN, dataset GasVid ~0.7 juta frame; leak/non-leak hampir 100%; klasifikasi small/medium/large 78.2%; 8 kelas hanya 39.1% — [Stanford EAO](https://eao.stanford.edu/publications/journal-articles/videogasnet-deep-learning-natural-gas-methane-leak-classification)

### Inferences
- Limit deteksi menentukan framing yang jujur: Sentinel-2/Landsat (gratis, global) hanya menangkap kelas super-emitter 1–3 t/h di permukaan arid homogen. Untuk Indonesia (tropis, vegetasi, offshore) klaim "deteksi leak dari Sentinel-2" berisiko tinggi; hyperspectral (EMIT/EnMAP/PRISMA/Tanager) lebih masuk akal tetapi cakupannya berbasis tasking.
- Kuantifikasi lebih lemah dari deteksi di semua platform (satelit 55% dalam ±50%; CM underestimate −41 sampai −82%). Tim mahasiswa lebih aman menjanjikan "detection + triage + uncertainty band" daripada "akurat mengkuantifikasi".
- Kasus Badak NGL memberi angka lokal yang kuat untuk narasi "conventional workflow": survei manual component-by-component (21,000 komponen, 2 minggu) efektif tetapi episodik, sedangkan event super-emitter bisa berdurasi median ~2.4 jam sehingga survei periodik hampir pasti melewatkannya.
- Distribusi heavy-tailed (sebagian kecil site = mayoritas emisi) adalah dasar ekonomi untuk LDAR prioritization/super-emitter risk scoring: model yang hanya menaikkan "emisi ditemukan per kunjungan" sudah bernilai.

### Gaps
- [BELUM DIVERIFIKASI] Detail regulasi LDAR AS: EPA Method 21 (leak definition 500 ppm), frekuensi OGI OOOOa (semiannual well site, quarterly compressor station) dan OOOOb (Appendix K, opsi advanced technology/periodic screening). Pointer: [EPA oil and gas rules](https://www.epa.gov/controlling-air-pollution-oil-and-natural-gas-operations). Tidak sempat dibuka karena kuota search habis.
- [BELUM DIVERIFIKASI] Alvarez et al. (2018, Science, DOI 10.1126/science.aar7204): 13 Tg/tahun, 2.3% loss, ~60% di atas EPA inventory. Brandt et al. (2016, ES&T, DOI 10.1021/acs.est.6b04303): top 5% leak >50% emisi. Rutherford et al. (2021, Nature Communications): penyebab gap inventory (tanks/unintentional). Angka dari ingatan, cek di DOI.
- [BELUM DIVERIFIKASI] Bridger Photonics GML: sensitivitas kelas ~1–3 kg/h pada 90% POD; Bell et al. (2023, ES&T, DOI 10.1021/acs.est.2c09235) untuk CM (halaman ACS 403).
- [BELUM DIVERIFIKASI] MethaNet (Jongaramrungruang et al., 2022, RSE, DOI 10.1016/j.rse.2021.112809) deep-learning regressor emisi dari citra plume; IME dan cross-sectional flux (Varon et al., 2018, AMT, DOI 10.5194/amt-11-5673-2018). Metrik error tidak sempat diverifikasi.
- Tidak ditemukan sumber terverifikasi untuk: breakdown emisi per jenis equipment (pneumatics, tanks, compressors, unlit flares) dalam persen; inversi sensor CM berbasis ML open-source (pointer dari ingatan: Daniels et al., Elementa 2024, DOI 10.1525/elementa.2023.00110); optimasi survei LDAR (FEAST, LDAR-Sim); source attribution otomatis; limit deteksi resmi Tanager-1 (hanya kelas ~100 kg/h untuk Carbon Mapper dari Jacob 2022).
- Tidak ada controlled-release test di kondisi tropis lembap atau offshore Asia Tenggara yang ditemukan.

---

## 2. Flaring dan venting: penyebab, estimasi konvensional, combustion efficiency, dan state of the art ML

### Takeaway
Flaring global naik tiga tahun berturut-turut ke 167 bcm (2025). Estimasi konvensional bertumpu pada metering/engineering estimate dan satelit VIIRS; VIIRS akurat secara agregat (IQR −6% sampai +3% untuk 1,000 flare) tetapi bias kuat untuk flare kecil, dan asumsi destruction efficiency 98% terbukti terlalu optimistis (91.1% terukur). Literatur ML untuk prediksi flaring dari data operasi masih tipis dan hampir seluruhnya paper industri tanpa data publik, sehingga ini celah novelty sekaligus risiko data.

### Cited Findings

**A. Skala dan penyebab**
- [TERVERIFIKASI] 2025: flaring global 167 bcm, tertinggi sejak 2019, naik tiga tahun berturut-turut; nilai gas terbuang sekitar US$54 miliar; menghapus routine flaring butuh investasi awal US$70–100 miliar; 9 negara (Russia, Iran, Iraq, Venezuela, Mexico, Libya, Algeria, Nigeria, United States) menyumbang >4/5 flaring; Kazakhstan turun 87% sejak 2012 — [World Bank press release, 23 Juni 2026](https://www.worldbank.org/en/news/press-release/2026/06/23/global-gas-flaring-rises-energy-security); [World Bank 2026 Global Gas Flaring Tracker Report](https://www.worldbank.org/en/programs/gasflaringreduction/publication/2026-global-gas-flaring-tracker-report)
- [TERVERIFIKASI] 2025: flaring menghasilkan 429 Mt CO2e, termasuk sekitar 50 Mt CO2e dari metana tidak terbakar; 2024 direvisi menjadi 157 bcm; 9 negara teratas = 83% flaring tetapi 46% produksi minyak; Russia, Mexico, Iran menyumbang >60% kenaikan — [Down To Earth, merangkum laporan World Bank 2026](https://www.downtoearth.org.in/energy/nine-countries-responsible-for-83-of-global-gas-flaring-in-2025-says-world-bank-report). Konflik: laporan 2025 dan halaman data World Bank menulis 2024 = 151 bcm (389 Mt CO2e, 46 Mt CO2e metana) — [World Bank 2025 report](https://www.worldbank.org/en/programs/gasflaringreduction/publication/2025-global-gas-flaring-tracker-report); [World Bank global flaring data](https://www.worldbank.org/en/programs/gasflaringreduction/global-flaring-data). Revisi terjadi karena metodologi 2026 yang diperbarui (tiga satelit NOAA, katalog lokasi flare baru).
- [TERVERIFIKASI] Klasifikasi Indonesia (Permen ESDM 17/2021): routine, non-routine, dan safety flaring — [Ditjen Migas, 11 Juni 2026](https://migas.esdm.go.id/post/Pemerintah-Inventarisasi-Pengelolaan-Emisi-Metana-di-Industri-Migas-Siapkan-Langkah-Strategis-dan-Regulasi)
- [TERVERIFIKASI] Shutdown compressor train offshore menyebabkan event-driven flaring 1 sampai 10 jam per kejadian (SPE 210008, 2022) — [ringkasan via JPT/SPE](https://jpt.spe.org/integrated-machine-learning-and-big-data-analytics-helps-prevent-events-that-could-lead-to-flaring) [SNIPPET, halaman tidak terbaca penuh]
- [TERVERIFIKASI] Di AS, pengurangan flaring terbesar 2025 (0.4 bcm, 7%) dikaitkan dengan tambahan kapasitas pipa Permian, yaitu bukti bahwa kekurangan infrastruktur gas adalah penyebab utama routine flaring — [Payne Institute, 24 Juni 2026](https://payneinstitute.mines.edu/the-world-bank-2026-global-gas-flaring-tracker-report-shows-a-rise-in-flaring-for-the-third-year-in-a-row/)

**B. Estimasi konvensional dan limitasinya**
- [TERVERIFIKASI] Metodologi World Bank: sensor VIIRS (NOAA) mendeteksi panas flare sebagai emisi infrared; Payne Institute (Colorado School of Mines) mengkuantifikasi; kalibrasi dengan data negara Cedigaz; sumber panas non-flare disaring dengan hanya mengambil emisi >1,100°C; tidak ada pernyataan uncertainty terkuantifikasi di halaman — [World Bank global flaring data](https://www.worldbank.org/en/programs/gasflaringreduction/global-flaring-data)
- [TERVERIFIKASI] Brandt (2020, Environmental Research Communications, DOI 10.1088/2515-7620/ab8e17): 1,054 estimasi flare VIIRS Nightfire offshore di 9 negara (2012–2018) vs volume laporan pemerintah; 80.8% berada dalam 0.5 order of magnitude (faktor ~3.16) dan 93.7% dalam 1 order; rasio agregat 0.9898; untuk jumlah 1,000 flare IQR sekitar −6% sampai +3%; bias kuat pada kelas terkecil (<10^6 m³/tahun) dengan median ratio 0.06 — [IOPscience](https://iopscience.iop.org/article/10.1088/2515-7620/ab8e17)
- [TERVERIFIKASI] Selisih satelit vs laporan nyata: regulator Nigeria melaporkan ~6.08 bcm (2025) vs estimasi World Bank 6.6 bcm, dikaitkan dengan beda metode satelit vs pengukuran on-site — [World Bank press release 2026 dan liputan terkait, via ringkasan pencarian](https://www.zawya.com/en/economy/africa/nigeria-8-other-countries-account-for-83-of-global-gas-flaring-lzokncfy) [SNIPPET]
- [TERVERIFIKASI] Indonesia: data flaring dikumpulkan manual dari laporan operator; kriteria penghargaan gas suar 2026 menilai "data dan akurasi volume pembakaran gas suar tahun 2025" — [Ditjen Migas, 23 Juli 2026](https://www.migas.esdm.go.id/post/Dorong-Komitmen-Zero-Routine-Flaring-2030-Ditjen-Migas-Gelar-Seleksi-Apresiasi-Pengelolaan-Gas-Suar-2026)

**C. Combustion efficiency dan unlit flare**
- [TERVERIFIKASI] Plant et al. (2022, Science, DOI 10.1126/science.abq0385): sampling airborne di 3 basin (>80% flaring AS); flare efektif hanya menghancurkan 91.1% metana (95% CI 90.2–91.8%) vs asumsi 98%; unlit flare dan pembakaran tidak efisien berkontribusi setara; implikasi sekitar 5x lipat emisi metana flaring, setara 4–10% total emisi metana oil and gas AS — [Stanford EAO](https://eao.stanford.edu/publications/journal-articles/inefficient-and-unlit-natural-gas-flares-both-emit-large-quantities)
- [SNIPPET] Flare ditemukan unlit sekitar 3–5% waktu; >600 intercept plume dari ~300 flare (Permian, Eagle Ford, Bakken) — [University of Michigan news, 2022](https://news.engin.umich.edu/2022/09/flaring-allows-more-methane-into-the-atmosphere-than-we-thought/)

**D. ML untuk flaring**
- [SNIPPET] SPE 210008 (Singh, Miller, Brinkley, 2022), compressor train offshore: model PCA non-adaptif hanya memprediksi ~70% shutdown event dengan banyak false alarm; versi adaptif menangkap event beberapa jam sebelumnya di dua studi kasus; contribution chart mengidentifikasi 4 sensor kunci — [indeks abstrak](https://ouci.dntb.gov.ua/works/4E6mAgBl) (403 saat dibuka)
- [SNIPPET] Framework ML + big data real-time pada blowdown dan flaring system di lapangan minyak yang beroperasi: uji pertama mengidentifikasi dan menyarankan aksi untuk 35% flaring event yang lebih berbahaya — [JPT/SPE](https://jpt.spe.org/integrated-machine-learning-and-big-data-analytics-helps-prevent-events-that-could-lead-to-flaring)
- [TERVERIFIKASI] JPT (2018): pendekatan ML anomaly untuk memprediksi compressor trip dan probable root cause "with sufficient warning to allow for intervention"; lead time dan false alarm tidak dilaporkan di teks terbuka — [JPT](https://jpt.spe.org/predictive-maintenance-approach-uses-machine-learning-increase-efficiency)
- [TERVERIFIKASI] Katalog SLB memuat kategori Flaring Reduction: Routine Flare Avoidance, Nonroutine Flare Avoidance, Flare Combustion Efficiency; dan Methane Emissions Management: Methane Lidar Camera, Methane Digital Platform, Aerial OGI, Continuous emissions monitoring, Drone Survey, LDAR surveys, OGMP 2.0 consulting, Gas-to-Value Consulting — [SLB](https://www.slb.com/products-and-services/decarbonizing-industry/methane-emissions-management). SLB juga punya solusi "Compressor health and reliability" — [SLB Innovation Factori](https://www.slb.com/products-and-services/delivering-digital-at-scale/artificial-intelligence-solutions/innovation-factori/tailored-solutions/compressor-health-and-reliability) [SNIPPET]

### Inferences
- "Predict flaring events from operational parameters" (kalimat case) paling dekat dengan compressor trip/shutdown prediction: literatur menunjukkan baseline non-adaptif hanya ~70% recall dengan banyak false alarm, jadi ruang perbaikan nyata ada pada concept drift/adaptasi dan pengendalian false alarm.
- Karena non-routine flaring dipicu upset berdurasi jam, nilai prediksi bergantung pada lead time yang cukup untuk intervensi; metrik yang tepat adalah recall pada false-alarm rate tetap plus lead time, bukan accuracy.
- VIIRS cocok untuk agregat negara/lapangan besar tetapi lemah untuk flare kecil dan intermittent; Permen ESDM 17/2021 membatasi rata-rata harian 6 bulan (2 MMSCFD), sehingga agregasi multi-bulan justru cocok dengan kekuatan VIIRS.
- Selisih 98% vs 91.1% DE berarti inventory flaring yang memakai DE default meremehkan metana; fitur "lit/unlit/smoking" adalah target computer vision yang bernilai tetapi dataset publiknya belum ditemukan.

### Gaps
- Tidak ditemukan (kuota search habis) paper terverifikasi untuk: estimasi volume flare dari radiance satelit dengan ML, flare gas recovery optimization, monitoring flare dari video (smoke, flame-out), dan soft sensor komposisi/net heating value flare gas. Report writer sebaiknya tidak mengklaim angka untuk sub-topik ini.
- [BELUM DIVERIFIKASI] Elvidge et al. (2016, Energies 9(1):14, DOI 10.3390/en9010014) sebagai referensi metode VIIRS Nightfire dan uncertainty kalibrasi (ingatan penulis: sekitar ±9.5%); halaman MDPI 403. Halaman produk VNF `eogdata.mines.edu` tidak bisa diakses saat riset.
- Peringkat dan volume flaring Indonesia 2024/2025 di tracker World Bank tidak berhasil diambil (PDF >10 MB). File yang memuatnya: "Flare-volume-and-intensity-estimates-2012-2025.xlsx" dan "Flare-Volume-Estimates-by-individual-Flare-Location-2012-2025.xlsx" di [halaman data World Bank](https://www.worldbank.org/en/programs/gasflaringreduction/global-flaring-data).
- Flaring intensity global (m³/bbl) 2025 tidak tertulis di halaman yang terbuka.
- Angka venting (terpisah dari flaring) tidak ditemukan untuk Indonesia.

---

## 3. Carbon intensity: definisi, metodologi, driver, dan ML

### Takeaway
Carbon intensity upstream dihitung dengan model engineering LCA (OPGEE) atau inventory berbasis emission factor; benchmark global Masnadi et al. (2018) adalah 10.3 g CO2e/MJ dengan flaring sebagai driver terbesar dan Indonesia disebut relatif tinggi karena steam-based recovery. Pekerjaan ML yang terverifikasi di area ini sangat sedikit (yang ditemukan hanya reformulasi Bayesian-network OPGEE yang 1e+5 kali lebih cepat), sehingga surrogate/forecasting CI adalah ruang kosong yang bisa diisi tetapi sulit divalidasi tanpa data lapangan.

### Cited Findings
- [TERVERIFIKASI] OPGEE (Stanford): tool LCA berbasis engineering untuk emisi GHG produksi, pemrosesan, dan transport crude; system boundary "from initial exploration to the refinery entrance gate"; versi v3.0b (14 Mei 2022) di Excel; repo pengembang di GitHub — [Stanford EAO, OPGEE](https://eao.stanford.edu/research-project/opgee-oil-production-greenhouse-gas-emissions-estimator)
- [SNIPPET] OPGEE v4 berbasis Python dan "Pattern-Based Modelling" untuk memprediksi emisi sepanjang umur lapangan dijelaskan di disertasi Stanford — [Stanford Digital Repository](https://purl.stanford.edu/qt694nn1439)
- [TERVERIFIKASI] Masnadi et al. (2018, Science 361(6405):851–853, DOI 10.1126/science.aar6859): estimasi emisi 2015 dari 8,966 lapangan on-stream di 90 negara (~98% produksi crude dan condensate global) dengan OPGEE — [Stanford EAO](https://eao.stanford.edu/publications/journal-articles/global-carbon-intensity-crude-oil-production-new-data-enable-targeted); [DOI](https://doi.org/10.1126/science.aar6859)
- [SNIPPET] Masnadi 2018: rata-rata 10.3 g emisi per MJ crude; negara paling carbon-intensive hampir dua kali lipat; routine flaring adalah pendorong terbesar (contoh Aljazair); steam-based enhanced recovery pada sumur tua menambah CI "in places like Indonesia, Oman and California" — [Stanford News, 2018](https://news.stanford.edu/stories/2018/08/measuring-crude-oils-carbon-footprint) (403 saat dibuka)
- [TERVERIFIKASI] Produksi, transport, dan refining crude menyumbang ~15–40% emisi GHG well-to-wheels bahan bakar transport — [OSTI record Masnadi 2018](https://www.osti.gov/biblio/1471482)
- [TERVERIFIKASI] OPGM (Fraces Gasmi & Long, arXiv 2401.10170, Jan 2024): model LCA Bayesian network yang mempertahankan fungsi OPGEE v3.0c, "1e+5 times faster than the Excel-based OPGEE", node bisa deterministik atau probabilistik untuk sensitivity/uncertainty; error validasi vs OPGEE tidak dilaporkan di abstrak — [arXiv](https://arxiv.org/abs/2401.10170)
- [TERVERIFIKASI] OGMP 2.0 (UNEP): "the only comprehensive, measurement-based international reporting framework for the sector"; 163 perusahaan di 90 negara, mencakup 43% produksi oil and gas global (2026 report) — [OGMP 2.0](https://www.ogmpartnership.org/)
- [TERVERIFIKASI] Level 5 (measurement-based) OGMP 2.0 mencakup 16% produksi pada 2025 dan diproyeksikan ~30% pada 2030 — [IEA GMT 2026, Strategies to speed action](https://www.iea.org/reports/global-methane-tracker-2026/strategies-to-speed-action)
- [TERVERIFIKASI] OGDC: net-zero Scope 1 dan 2 paling lambat 2050; near-zero upstream methane 2030 didefinisikan <0.2% methane intensity; zero routine flaring 2030; 55+ perusahaan, sekitar 1/3 produksi minyak global; logo Pertamina tampil di daftar signatory — [OGDC](https://www.ogdc.org/)
- [TERVERIFIKASI] Methane intensity upstream global rata-rata sekitar 1% pada 2025, turun ~10% sejak 2019; performer terbaik >100x lebih baik dari terburuk; intensitas upstream oil and gas Asia Tenggara kira-kira di rata-rata global — [IEA GMT 2026 Key findings](https://www.iea.org/reports/global-methane-tracker-2026/key-findings); [IEA GMT 2026 Regional insights](https://www.iea.org/reports/global-methane-tracker-2026/regional-insights)
- [SNIPPET] PHE (Pertamina Hulu Energi) 2024: program pemanfaatan flare mengurangi emisi 294 kTonCO2e; 38 titik routine flare punya rencana kajian teknis dan 17 punya program reduksi — [PHE Integrated Report 2024, hal. 205](https://phe.pertamina.com/uploads/SR/2024%20IR%20SD%20ID/files/basic-html/page205.html)
- [SNIPPET] PHE menargetkan penurunan emisi GRK hingga 10% sampai 2030 — [detikFinance](https://finance.detik.com/energi/d-7818659/jurus-phe-kurangi-emisi-gas-rumah-kaca-hingga-10-hingga-2030)
- [TERVERIFIKASI] CCS/CCUS Indonesia: proyek Vorwata (Tangguh) EGR/CCUS direncanakan menginjeksi 25 juta ton CO2 sampai 2035 dan 33 juta ton sampai 2045, dengan tambahan produksi gas ~300 BCF (2035) dan 520 BCF (2045) — [WahanaNews, 8 Des 2021](https://wahananews.co/ekuin/kejar-nze-skk-migas-luncurkan-berbagai-inisiatif/0)

### Inferences
- Driver CI yang disebut sumber (flaring, steam/thermal EOR, sumur tua) semuanya relevan Indonesia (lapangan mature, water cut tinggi, steamflood). Ini memberi dasar engineering untuk fitur model: flaring-to-oil ratio, water-oil ratio, steam-oil ratio, gas-oil ratio, kedalaman, umur lapangan, jenis artificial lift.
- Karena OPGEE open-source, tim bisa membangkitkan dataset sintetis (sweep parameter) lalu melatih surrogate; kontribusinya bukan "akurasi" (surrogate hanya meniru model) melainkan kecepatan, uncertainty propagation, dan what-if/forecast CI ketika water cut naik. Ini harus dinyatakan jujur di abstrak.
- Perpres 110/2025 memasukkan sub-sektor oil and gas ke sistem GRK nasional (lihat bagian 4), sehingga MRV CI per lapangan berpotensi menjadi kewajiban, bukan sekadar ESG.

### Gaps
- [BELUM DIVERIFIKASI] Angka CI spesifik Indonesia dari Masnadi 2018 (ingatan penulis: sekitar 15 g CO2e/MJ, di atas rata-rata global) tidak bisa dikonfirmasi; cek Supplementary/Fig. 1 di [DOI](https://doi.org/10.1126/science.aar6859).
- Tidak ditemukan (belum dicari karena kuota habis): rentang upstream CI per negara dari Rystad dan RMI OCI+ ([ociplus.rmi.org](https://ociplus.rmi.org/)); angka agregat OGCI (halaman 403; ingatan penulis: target upstream carbon intensity 17 kg CO2e/boe dan methane intensity jauh di bawah 0.20% pada 2025); indikator IOGP; definisi rinci OGMP 2.0 Level 1–5 dan Gold Standard; PRELIM; GHG Protocol; ISO 14064.
- Tidak ditemukan paper ML terverifikasi untuk: forecasting CI level lapangan, optimasi energi artificial lift/compression berbasis emisi, emissions-aware production optimization, MRV anomaly detection, maupun ML untuk CCS (plume monitoring, leakage detection, injectivity). Pointer dari ingatan: U-FNO (Wen et al., 2022, arXiv 2109.03697) untuk surrogate CO2 plume. Semua perlu riset lanjutan.
- Regulasi CCS Indonesia (Permen ESDM 2/2023, Perpres 14/2024, Permen ESDM 16/2024) tidak sempat diverifikasi dari sumber primer; lihat bagian 4 Gaps.

---

## 4. Regulatory dan market drivers (global dan Indonesia)

### Takeaway
Tekanan regulasi global sedang tidak seragam: AS melonggarkan (WEC dibatalkan/ditunda ke 2034, proposal mencabut Super Emitter Program), EU menunda import standard (kesepakatan provisional penundaan dua tahun, 19 November 2026), sementara pelaporan berbasis pengukuran (OGMP 2.0) dan sistem alert satelit (MARS) terus meluas. Indonesia punya batas flaring yang enforceable (Permen ESDM 17/2021: 2 MMSCFD lapangan minyak, 2% feed gas lapangan gas) dan target Zero Routine Flaring 2030, tetapi belum punya instrumen khusus metana dan belum punya pelaporan online, sehingga kebutuhan MRV digital sangat nyata.

### Cited Findings

**Global**
- [TERVERIFIKASI] Global Methane Pledge: komitmen kolektif menurunkan emisi metana global 30% pada 2030 (dari level 2020); 159 negara + EU; mencakup hampir 3/4 produksi oil and gas global; kebijakan oil and gas saat ini hanya akan memangkas ~20% pada 2030 — [IEA GMT 2026 Key findings](https://www.iea.org/reports/global-methane-tracker-2026/key-findings); [IEA GMT 2026 Policy trends](https://www.iea.org/reports/global-methane-tracker-2026/policy-trends)
- [TERVERIFIKASI] EU Methane Regulation (EU) 2024/1787, jadwal asli importir: 1 Januari 2027 (MRV equivalence untuk kontrak sejak 4 Agustus 2024), 5 Agustus 2028 (pelaporan methane intensity), 5 Agustus 2030 (batas maksimum methane intensity). Proposal Komisi 14 Oktober 2026 menunda; Parlemen (22 Okt 2026) mendukung tunda 3 tahun; Council (6 Nov 2026) 1 tahun; **19 November 2026 Council dan Parlemen mencapai provisional agreement menunda beberapa persyaratan dua tahun** (tanggal baru belum tertulis di sumber) — [Linklaters](https://sustainablefutures.linklaters.com/post/102o5fh/european-commission-proposes-delaying-key-eu-methane-regulation-import-and-report)
- [TERVERIFIKASI] Posisi Council 6 Nov 2026 (sebelum trilogue): MRV impor mulai 1 Januari 2028, pelaporan intensity 5 Agustus 2029, batas maksimum 5 Agustus 2031, review Komisi sebelum 30 September 2027 — [EUobserver](https://euobserver.com/247446/eu-states-back-one-year-methane-delay-but-leave-door-open-for-more/)
- [TERVERIFIKASI] US Waste Emissions Charge: Joint Resolution of Disapproval (CRA) ditandatangani 14 Maret 2025; "This regulation no longer has any force of law"; EPA menghapus regulasi WEC dari CFR 12 Mei 2025 — [EPA](https://www.epa.gov/inflation-reduction-act/waste-emissions-charge). Kongres menunda WEC sampai 2034 dan deadline kepatuhan aturan metana diperpanjang ke Januari 2027 — [IEA GMT 2026 Policy trends](https://www.iea.org/reports/global-methane-tracker-2026/policy-trends)
- [TERVERIFIKASI] US OOOOb/c: EPA memfinalkan reconsideration (temporary flaring, net heating value monitoring) 9 April 2026; proposal kedua (ditandatangani 27 Okt, terbit 29 Okt 2026) mengganti kewajiban route-to-sales associated gas dengan control device ≥95% reduction dan mengusulkan mencabut Super Emitter Program; komentar sampai 16 Desember 2026; EPA memproyeksikan penghematan $45 miliar — [Greenberg Traurig](https://www.gtlaw.com/ar/insights/2026/10/epas-second-oooobc-proposal-associated-gas-flaring-super-emitter-program)
- [TERVERIFIKASI] Zero Routine Flaring by 2030 (World Bank, diluncurkan 2015): pemerintah dan perusahaan berkomitmen mengakhiri routine flaring paling lambat 2030; endorser mencakup >60% routine flaring global; **Pertamina adalah perusahaan ke-57 yang endorse** — [World Bank ZRF](https://www.worldbank.org/en/programs/zero-routine-flaring-by-2030)
- [TERVERIFIKASI] UNEP IMEO MARS: satelit mendeteksi >5 Mt metana dari event sangat besar oil and gas pada 2025; hanya ~12% notifikasi MARS mendapat respons pada 2025; negara dengan focal point ~1/3 sumber dijawab, tanpa focal point 2%; 24 negara punya focal point per awal 2026 — [IEA GMT 2026 Policy trends](https://www.iea.org/reports/global-methane-tracker-2026/policy-trends). Bila semua negara mengikuti timeline respons MARS pada 2025, emisi oil and gas global turun ~6 Mt — [IEA GMT 2026 Key findings](https://www.iea.org/reports/global-methane-tracker-2026/key-findings)
- [TERVERIFIKASI] Sebagian besar langkah abatement metana oil and gas cost-effective pada harga karbon ~USD 20/tCO2-eq — [IEA GMT 2026 Strategies](https://www.iea.org/reports/global-methane-tracker-2026/strategies-to-speed-action)

**Indonesia**
- [TERVERIFIKASI] Target NZE 2060 disebut eksplisit di case IPFEST 2027 — booklet lokal `00_lomba_dan_case/sumber_asli/booklet_preliminary_case.txt`
- [TERVERIFIKASI] Permen ESDM 17/2021 tentang Pengelolaan Gas Suar: routine flaring lapangan minyak "maksimal 2 MMSCFD", lapangan gas "maksimal 2 persen dari feed gas", routine flaring dilarang di hilir; Ditjen Migas sedang memfinalkan revisinya; MRV methodology untuk "flaring for own use" sudah disetujui KLH — [Ditjen Migas, 11 Juni 2026](https://migas.esdm.go.id/post/Pemerintah-Inventarisasi-Pengelolaan-Emisi-Metana-di-Industri-Migas-Siapkan-Langkah-Strategis-dan-Regulasi). Batas lapangan minyak adalah rata-rata harian 6 bulan [SNIPPET] — [LAKIN/halaman Ditjen Migas via ringkasan pencarian](https://migas.esdm.go.id/post/Tekan-Emisi-Metana-Ditjen-Migas-Dorong-Kolaborasi-Global-Dengan-IEA)
- [TERVERIFIKASI] IEA mengutip MEMR Regulation No. 17/2021 sebagai contoh regulasi flaring yang enforceable — [IEA GMT 2026 Policy trends](https://www.iea.org/reports/global-methane-tracker-2026/policy-trends)
- [TERVERIFIKASI] Indonesia bagian dari Global Methane Pledge sejak 2022; target Zero Routine Flaring 2030; "belum ada instrumen kebijakan khusus yang membatasi emisi metana dari kegiatan usaha migas"; Ditjen Migas membangun sistem pelaporan dan monitoring GRK; IEA: "75 persen emisi secara teknis dapat dikurangi di Indonesia" dan hampir dua pertiganya tanpa net cost; Pertamina bergabung OGMP 2.0 dan OGDC; Medco E&P bergabung OGMP 2.0 — [Ditjen Migas, 22 Januari 2026](https://migas.esdm.go.id/post/Tekan-Emisi-Metana-Ditjen-Migas-Dorong-Kolaborasi-Global-Dengan-IEA)
- [TERVERIFIKASI] Pasal 20 Permen ESDM 17/2021 mengamanatkan apresiasi tahunan pengelolaan gas suar; 2026: 11 KKKS hulu dan 5 BU pengolahan ikut; finalis hulu: PC Ketapang II (Bukit Tua), Pertamina Hulu Mahakam, Pertamina EP Tarakan, Pertamina EP Cepu Zona 11, Medco E&P Malaka — [Ditjen Migas, 23 Juli 2026](https://www.migas.esdm.go.id/post/Dorong-Komitmen-Zero-Routine-Flaring-2030-Ditjen-Migas-Gelar-Seleksi-Apresiasi-Pengelolaan-Gas-Suar-2026)
- [SNIPPET] Pertamina: bergabung OGMP 2.0 Mei 2024; komitmen zero routine flaring 2030 dan target reduksi metana 40% dari baseline 2021 — [Pertamina news release, Nov 2024](https://pertamina.com/en/news-room/news-release/Pertamina-Encourages-National-and-International-Collaboration-to-Reduce-Methane-Emissions-in-Indonesia) (404 saat dibuka); target COP28 berbeda (metana −7.6%, karbon −5.5%, flare −16.7%, timeframe tidak jelas) — [S&P Global, 4 Des 2023](https://www.spglobal.com/energy/en/news-research/latest-news/energy-transition/120423-cop28-indonesias-pertamina-sets-targets-for-co2-methane-and-flaring-cuts) (403)
- [TERVERIFIKASI] PETRONAS, Pertamina, dan PTTEP memimpin ASEAN Energy Sector Methane Leadership Programme; NDC Indonesia yang diperbarui menghitung pengurangan upstream flaring dan venting sebagai mitigasi sektor energi — [IEA GMT 2026 Regional insights](https://www.iea.org/reports/global-methane-tracker-2026/regional-insights)
- [SNIPPET] Second NDC disampaikan Oktober 2025; target 2030 sebesar 1.35–1.49 GtCO2e, sekitar 8–17.5% di bawah target 2030 NDC sebelumnya; dikritik bertumpu pada FOLU — [Mongabay, Nov 2025](https://news.mongabay.com/2025/11/indonesia-pledges-energy-transition-but-the-countrys-new-ndc-says-otherwise/)
- [TERVERIFIKASI] Perpres 110/2025 (mengganti Perpres 98/2021; 103 pasal): mengatur emissions trading dan offset, dasar hukum carbon levy/pajak (tanpa menetapkan tarif), registry baru SRUK, perdagangan internasional tanpa menunggu target NDC tercapai, dan **menambah sub-sektor oil and gas** sehingga emisi upstream dan midstream masuk sistem GRK nasional; membuka jalur pengakuan proyek methane reduction, flare gas capture, dan CCS — [Ashurst, 23 Des 2025](https://www.ashurstperkinscoie.com/en/insights/major-overhaul-of-indonesias-carbon-regulatory-framework/). Tanggal Perpres 10 Oktober 2025 [SNIPPET] — [Rajah & Tann Asia](https://www.rajahtannasia.com/viewpoints/indonesia-sets-new-carbon-framework-under-presidential-regulation-110-2025/)
- [TERVERIFIKASI] Carbon pricing: ETS Indonesia (2023) intensity-based dan hanya sektor power; "no allowances were issued and no trading operations took place as of January 2026"; implementasi carbon tax ditunda; IDXCarbon diluncurkan September 2023 di bawah OJK, 2025: >130 entitas, transaksi ~0.6 MtCO2e; harga minimum secondary market IDR 200 — [ICAP](https://icapcarbonaction.com/en/ets/indonesian-economic-value-carbon-nilai-ekonomi-karbon-trading-scheme)
- [TERVERIFIKASI] Rencana perluasan mekanisme pengendalian emisi ke sembilan sub-sektor industri mulai 2027 — [Columbia CGEP](https://www.energypolicy.columbia.edu/publications/indonesia/)

### Inferences
- Narasi "driver" untuk abstrak sebaiknya bertumpu pada Indonesia (Permen 17/2021 + revisinya, ZRF 2030, GMP sejak 2022, Perpres 110/2025 yang memasukkan oil and gas, ketiadaan pelaporan online, OGMP 2.0 Pertamina/Medco), bukan pada regulasi AS/EU yang sedang dilonggarkan/ditunda. Menulis "EU import standard berlaku 2027" sudah tidak akurat per November 2026.
- Kalau penundaan dua tahun EU diterapkan pada jadwal asli, tanggalnya kira-kira 2029 (MRV), 2030 (pelaporan intensity), 2032 (batas maksimum); ini perhitungan saya, belum dikonfirmasi teks final.
- Batas 2 MMSCFD rata-rata 6 bulan adalah target regresi/klasifikasi yang konkret: "probabilitas sebuah lapangan melampaui batas Permen 17/2021 dalam jendela 6 bulan ke depan".
- OGMP 2.0 Level 5 menuntut rekonsiliasi source-level dengan site-level measurement; ini kebutuhan fungsional yang cocok untuk produk ML (reconciliation + anomaly detection) dan selaras dengan layanan "OGMP 2.0 consulting" di katalog SLB.

### Gaps
- [BELUM DIVERIFIKASI] Regulasi CCS/CCUS: Permen ESDM 2/2023 (CCS/CCUS di kegiatan hulu migas), Perpres 14/2024 (penyelenggaraan CCS, termasuk porsi kapasitas untuk CO2 impor), Permen ESDM 16/2024. Tidak ada sumber primer yang dibuka; cek di JDIH ESDM/BPK.
- [BELUM DIVERIFIKASI] Tarif carbon tax UU HPP (ingatan penulis: Rp30/kg CO2e) dan kronologi penundaannya; ICAP hanya menyebut "postponed".
- Angka agregat penurunan emisi SKK Migas (ton CO2e per tahun) tidak ditemukan; yang ada hanya program 2021 (penanaman 6.9 juta pohon, proyeksi serap 87.1 ribu ton CO2/tahun) — [WahanaNews 2021](https://wahananews.co/ekuin/kejar-nze-skk-migas-luncurkan-berbagai-inisiatif/0). LAKIN Ditjen Migas 2025 (PDF) belum dibaca: [LAKIN 2025](https://migas.esdm.go.id/cms/uploads/informasi-publik/Laporan-Kinerja/LAKIN-2025.pdf).
- Status Enhanced NDC (2022) dan detail target sektor energi Second NDC belum diverifikasi dari dokumen UNFCCC.
- Apakah pemerintah Indonesia (bukan hanya Pertamina) tercatat sebagai endorser ZRF: sumber World Bank regulasi menyebut endorse 2017 tetapi halamannya 403 saat dibuka — [World Bank flaring regulations, Indonesia](https://flaringventingregulations.worldbank.org/indonesia) [SNIPPET].

---

## 5. Quantified impact dengan sumber primer

### Takeaway
Angka paling kuat untuk abstrak: 124 Mt metana fosil/tahun dengan >35 Mt bisa dihindari tanpa net cost (IEA 2026); 167 bcm flaring senilai US$54 miliar dan 429 Mt CO2e (World Bank 2026); untuk Indonesia, flaring ~1.7 bcm (2022), >3 Mt metana fosil (peringkat 8 dunia, mayoritas batu bara), dan 75% emisi metana secara teknis bisa dikurangi dengan hampir dua pertiga tanpa net cost.

### Cited Findings
- [TERVERIFIKASI] "Around 70% of methane emissions from fossil fuels – nearly 85 Mt – can be abated with existing technology"; ">35 Mt could be avoided at no net cost" (harga energi 2025); upstream oil and gas: >50 Mt bisa di-abate, hampir 30 Mt tanpa net cost — [IEA GMT 2026 Key findings](https://www.iea.org/reports/global-methane-tracker-2026/key-findings)
- [TERVERIFIKASI] Hampir 100 bcm gas/tahun bisa tersedia dari pemangkasan metana, plus 100 bcm dari eliminasi non-emergency flaring — [IEA GMT 2026 Key findings](https://www.iea.org/reports/global-methane-tracker-2026/key-findings)
- [TERVERIFIKASI] Biaya: pemangkasan 75% metana fosil butuh ~USD 28 miliar/tahun sampai 2035 (USD 22 miliar untuk oil and gas), "less than 2% of the industry's annual net income" — [IEA GMT 2026 Strategies](https://www.iea.org/reports/global-methane-tracker-2026/strategies-to-speed-action)
- [TERVERIFIKASI] 10 emitter terbesar menyumbang >85 Mt (~70%) metana fosil 2025 — [IEA GMT 2026 Key findings](https://www.iea.org/reports/global-methane-tracker-2026/key-findings)
- [TERVERIFIKASI] Flaring 2025: 167 bcm; US$54 miliar; 429 Mt CO2e termasuk ~50 Mt CO2e metana tak terbakar — [World Bank 2026 report page](https://www.worldbank.org/en/programs/gasflaringreduction/publication/2026-global-gas-flaring-tracker-report); [Down To Earth](https://www.downtoearth.org.in/energy/nine-countries-responsible-for-83-of-global-gas-flaring-in-2025-says-world-bank-report)
- [TERVERIFIKASI] Deret flaring global (halaman data World Bank): 144 bcm (2021), 139 (2022), 148 (2023), 151 (2024, sebelum revisi), 167 (2025) — [World Bank global flaring data](https://www.worldbank.org/en/programs/gasflaringreduction/global-flaring-data)
- [SNIPPET] Indonesia: volume gas flared turun dari ~3.5 bcm (2012) ke ~1.7 bcm (2022) — [World Bank Global Flaring and Venting Regulations, Indonesia](https://flaringventingregulations.worldbank.org/indonesia) (403 saat dibuka)
- [TERVERIFIKASI] Indonesia historis: 2007 berada di urutan ke-13 dunia (World Bank); 2008 volume gas flare ~113 MMSCFD (109 dari hulu); kerugian >US$400 juta/tahun dan ~12 juta ton CO2/tahun; target lama "zero flare 2025" — [Ditjen Migas, 14 Januari 2010](https://migas.esdm.go.id/post/Zero-Flare-Ditargetkan-Tercapai-Tahun-2025)
- [TERVERIFIKASI] Indonesia: emisi metana fosil >3 juta ton (2025), terbesar kedua di Asia Selatan dan Tenggara setelah India (~4 juta ton), peringkat 8 dunia; mayoritas dari batu bara, sisanya oil and gas; intensitas oil and gas di kisaran rata-rata global — [Katadata, Mei 2026](https://katadata.co.id/ekonomi-hijau/investasi-hijau/69faa071cb2ab/emisi-metana-ri-dari-sektor-energi-fosil-terbesar-kedua-di-asia-tenggara-selatan); [Petromindo](https://www.petromindo.com/news/article/indonesia-ranks-2nd-in-fossil-fuel-methane-emissions-in-south-and-se-asia-iea-says)
- [TERVERIFIKASI] Asia Selatan dan Tenggara: ~13 Mt metana (2025), >60% dari tambang batu bara; teknologi saat ini bisa memangkas >50%, dengan 60% reduksi tanpa net cost — [IEA GMT 2026 Regional insights](https://www.iea.org/reports/global-methane-tracker-2026/regional-insights)
- [TERVERIFIKASI] ASEAN: ~500 juta m³ gas alam lolos dari operasi oil and gas tiap tahun, setara ~$90 juta pendapatan/tahun dan listrik 1.5 juta rumah tangga; >80% emisi metana oil and gas ASEAN bisa dikurangi pada zero net cost — [World Bank feature, 2 Juni 2026](https://www.worldbank.org/en/news/feature/2026/06/02/where-the-gas-went-fixing-leaks-to-boost-savings-and-energy-security-in-indonesia)
- [TERVERIFIKASI] Super-emitter share: 0.05–1.66% well site = 50–79% emisi (Sherwin 2024); super-emitter >100 kg/h ≈ 50% (37–73%) emisi regional (Cusworth 2026); ultra-emitter TROPOMI = 8–12% emisi produksi oil and gas global (Lauvaux) — [Stanford EAO](https://eao.stanford.edu/publications/journal-articles/us-oil-and-gas-system-emissions-nearly-one-million-aerial-site); [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936207); [arXiv](https://arxiv.org/abs/2105.06387)
- [TERVERIFIKASI] Jika semua NOC menyamai Saudi Aramco, flaring turun ~60 bcm (~90%); NOC memproduksi separuh oil and gas global pada 2025 — [IEA GMT 2026 Strategies](https://www.iea.org/reports/global-methane-tracker-2026/strategies-to-speed-action)

### Inferences
- Konversi kasar (perhitungan saya, bukan angka sumber): 1.7 bcm/tahun ≈ 4.66 juta m³/hari ≈ 164 MMSCFD (1 m³ = 35.31 scf). Dengan rasio global World Bank 2025 (429 Mt CO2e / 167 bcm ≈ 2.57 Mt CO2e per bcm), 1.7 bcm ≈ 4.4 Mt CO2e/tahun; dengan nilai rata-rata global (US$54 miliar / 167 bcm ≈ US$0.32/m³), nilainya ≈ US$0.55 miliar/tahun. Harus diberi label "estimasi orde besaran" bila dipakai.
- Porsi oil and gas dalam >3 Mt metana fosil Indonesia tidak dipublikasikan di artikel yang terbuka; dari data batu bara 2024 (2.4 Mt, Kompas mengutip IEA) sisanya untuk oil and gas kemungkinan beberapa ratus kt, tetapi ini dugaan dan tidak boleh ditulis sebagai fakta.
- Untuk "expected impact" di abstrak, angka lokal paling defensible adalah kasus Badak NGL (145–200 t CH4/tahun dari satu fasilitas, payback 4 bulan, $9/tCO2e) dan potensi 4,000 t CH4/tahun di aset Pertamina.

### Gaps
- Angka metana oil and gas Indonesia (kt) dari IEA Methane Tracker Database tidak berhasil diambil (data tool dinamis): [IEA Methane Tracker database](https://www.iea.org/data-and-statistics/data-product/methane-tracker-database-and-methane-abatement-model).
- Peringkat dan volume flaring Indonesia 2024/2025 serta flaring intensity (m³/bbl) belum diperoleh (lihat bagian 2 Gaps).
- CI upstream per negara dan Indonesia (Masnadi supplementary, Rystad, OCI+) belum terverifikasi.
- Konflik angka yang perlu diperhatikan report writer: flaring 2024 = 151 bcm (laporan 2025) vs 157 bcm (revisi laporan 2026); split metana IEA 45/43/36 Mt (Key findings) vs ~44/~39/~34 Mt (Understanding).

---

## 6. Cross-cutting: label, wind/background, physics-informed inversion, UQ, awan tropis, offshore, biaya false positive

### Takeaway
Tantangan terbesar untuk konteks Indonesia adalah observabilitas: tropis basah punya observasi satelit jauh lebih jarang (awan + permukaan gelap) dan offshore butuh geometri sun-glint dengan threshold orde beberapa t/h; ditambah wind error yang membatasi presisi kuantifikasi ~30% dan false positive yang memaksa validasi manusia berlapis.

### Cited Findings
- [TERVERIFIKASI] "Observations are much sparser in the wet tropics because of extensive cloudiness and dark surfaces"; retrieval full-physics TROPOMI 2.3 µm hanya punya ~3% global success rate di atas darat — [Jacob et al. 2022, ACP](https://acp.copernicus.org/articles/22/9617/2022/)
- [SNIPPET] Studi cakupan TROPOMI atas sumber oil and gas onshore menemukan hampir tidak ada observasi valid di wilayah tropis ekuatorial sepanjang tahun — [Gao et al., PMC10555993](https://pmc.ncbi.nlm.nih.gov/articles/PMC10555993/) (koneksi gagal saat dibuka)
- [TERVERIFIKASI] IEA: satelit "struggle to gather useful data" di wilayah berawan (contoh Venezuela) dan bersalju/es (Russia) — [IEA GMT 2026 Understanding](https://www.iea.org/reports/global-methane-tracker-2026/understanding-methane-emissions)
- [TERVERIFIKASI] Offshore: "Observation of offshore plumes… is more difficult because of the low reflectance of water in the SWIR"; mode sun-glint membantu tetapi butuh agile pointing atau wide field of view — [Jacob et al. 2022](https://acp.copernicus.org/articles/22/9617/2022/)
- [TERVERIFIKASI] Roger, Guanter, Gorroño (2025, AMT 18, 5545–5567, DOI 10.5194/amt-18-5545-2025): POD offshore EnMAP vs EMIT dari plume simulasi; pada POD ≈ 50% EMIT lebih baik untuk Q > 7 t/h dan EnMAP untuk Q < 7 t/h; area deteksi minimum 36,000 m² (EMIT) vs 9,000 m² (EnMAP); **Gulf of Thailand: plume platform 23 t/h (Sentinel-2) dan 5 t/h (PRISMA), Valverde et al. 2023**; GHGSat offshore serendah 0.18 t/h (MacLean et al. 2024); ~11% sumber >1 t/h menyumbang 50% emisi di survei Gulf of Mexico (Ayasse et al. 2022) — [AMT](https://amt.copernicus.org/articles/18/5545/2025/)
- [TERVERIFIKASI] Wind: error wind speed "can dominate the error budget in inferring source rates from the CSF and IME methods", membatasi presisi ~30%; angin lemah membantu deteksi tetapi menaikkan error kuantifikasi; rentang terbaik 2–5 m/s — [Jacob et al. 2022](https://acp.copernicus.org/articles/22/9617/2022/)
- [TERVERIFIKASI] Background/surface: presisi Sentinel-2 49% di savanna dan >200% di urban/farmland; metode multi-pass butuh scene referensi bebas plume — [Varon et al. 2021](https://amt.copernicus.org/articles/14/2771/2021/)
- [TERVERIFIKASI] False positive: mag1c memberi FPR per tile 75.43 (urban, atap, air, panel surya, jalan); CH4Net precision hanya 0.30 pada recall 0.84; MARS-S2L FPR 8% dan tetap butuh validasi manusia — [STARCOP](https://pmc.ncbi.nlm.nih.gov/articles/PMC10656523/); [CH4Net](https://amt.copernicus.org/articles/17/2583/2024/); [MARS-S2L](https://arxiv.org/abs/2511.21777)
- [TERVERIFIKASI] Label: CH4Net dilabeli satu annotator dengan pelabelan berbasis MBMP yang subjektif; set evaluasi EMIT STARCOP kecil (11 lokasi berplume, 9 tanpa) dengan varians tinggi — [CH4Net](https://amt.copernicus.org/articles/17/2583/2024/); [STARCOP](https://pmc.ncbi.nlm.nih.gov/articles/PMC10656523/)
- [TERVERIFIKASI] Awan: interferensi awan signifikan pada uji satelit; 41 false negative (30%) — [Sherwin et al. 2024, AMT](https://amt.copernicus.org/articles/17/765/2024/)
- [TERVERIFIKASI] Intermittency: event super-emitter umumnya ≥~2 jam, median event pendek ~2.4 jam, sebagian berhari-minggu; snapshot tunggal bisa salah menilai emisi tahunan — [Cusworth et al. 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936207)
- [TERVERIFIKASI] UQ pada LCA: OPGM memungkinkan node probabilistik untuk sensitivity/uncertainty — [arXiv 2401.10170](https://arxiv.org/abs/2401.10170)
- [TERVERIFIKASI] Simulasi sebagai sumber label: POD offshore dibangun dari plume simulasi lalu dibandingkan deteksi nyata — [Roger et al. 2025](https://amt.copernicus.org/articles/18/5545/2025/)

### Inferences
- Untuk Indonesia, solusi berbasis satelit optik saja tidak cukup; arsitektur yang realistis adalah multi-tier: (i) VIIRS thermal untuk flaring (malam hari, tidak butuh sinar matahari, tetapi tetap terhalang awan tebal), (ii) hyperspectral/Sentinel-2 oportunistik saat clear-sky dan glint, (iii) sensor/OGI di fasilitas. Abstrak yang mengakui batas ini akan terlihat "technically sound" sesuai kriteria case.
- Karena biaya false positive = dispatch kru ke lapangan (offshore sangat mahal), metrik yang relevan adalah precision pada recall tertentu dan "alerts per site-month", bukan F1 saja; praktik MARS (dua analis) menunjukkan human-in-the-loop masih standar.
- Physics-informed (Gaussian plume/IME sebagai fitur atau constraint) plus UQ (conformal/quantile) adalah cara realistis bagi tim mahasiswa untuk menambah novelty tanpa data besar.

### Gaps
- Tidak ditemukan statistik kuantitatif clear-sky/revisit efektif per sensor khusus di atas wilayah migas Indonesia (Sumatra, Kalimantan Timur, Natuna, Jawa Timur offshore). Ini bisa dihitung sendiri oleh tim sebagai kontribusi preliminary.
- Sumber terverifikasi tentang WRF-LES/Gaussian plume untuk membangkitkan data latih (mis. pendekatan MethaNet) belum dibuka.
- Tidak ada angka biaya false positive (USD per dispatch) yang ditemukan.

---

## 7. Emerging 2024–2026

### Takeaway
Tren yang terverifikasi: sistem deteksi global berbasis ML yang sudah menghasilkan mitigasi nyata (MARS-S2L), deteksi onboard satelit yang ringan (Mag1c-SAS + LinkNet), transformer hyperspectral (MethaneMapper), dan konsolidasi data publik; di sisi lain kapasitas observasi publik melemah (MethaneSAT hilang Juni 2025) dan respons terhadap alert masih rendah (12%).

### Cited Findings
- [TERVERIFIKASI] MARS-S2L (v3 April 2026): dari continuous monitoring ke verified mitigation; 2,776 notifikasi, 25 negara, 6 persistent emitter termitigasi — [arXiv 2511.21777](https://arxiv.org/abs/2511.21777)
- [SNIPPET] Versi awal "AI for operational methane emitter monitoring" (2024): 6 bulan operasi, 457 deteksi dan 62 notifikasi formal di 22 negara — [arXiv 2408.04745](https://arxiv.org/html/2408.04745v1)
- [SNIPPET] Paket Python `marss2l` dan dataset MARS-S2L tersedia publik (PyPI, Hugging Face) — [PyPI](https://pypi.org/project/marss2l/); [Hugging Face](https://huggingface.co/datasets/UNEP-IMEO/MARS-S2L/blob/main/README.md)
- [SNIPPET] MethaneSET-S2: dataset global Sentinel-2 untuk deteksi emisi metana — [Source Cooperative](https://source.coop/csaybar/methaneset/s2)
- [TERVERIFIKASI] Deteksi onboard: Mag1c-SAS ~80x lebih cepat; LinkNet; dataset EMIT-MSeg baru; library PyPI `onboard-methane-detection` — [arXiv 2606.03675](https://arxiv.org/abs/2606.03675)
- [TERVERIFIKASI] Transformer hyperspectral MethaneMapper (CVPR 2023 Highlight) — [arXiv 2304.02767](https://arxiv.org/abs/2304.02767)
- [TERVERIFIKASI] Rendahnya respons alert: ~12% notifikasi MARS direspons (2025) — [IEA GMT 2026 Policy trends](https://www.iea.org/reports/global-methane-tracker-2026/policy-trends)
- [TERVERIFIKASI] MethaneSAT hilang (Juni 2025) — [MethaneSAT](https://methanesat.org/project-updates/methanesat-loses-contact-satellite)
- [TERVERIFIKASI] IEA menyebut machine learning, konstelasi satelit, high-resolution remote sensing, dan survei airborne sebagai teknologi yang memperbaiki data metana, tetapi "uncertainty remains high" — [IEA GMT 2026 Understanding](https://www.iea.org/reports/global-methane-tracker-2026/understanding-methane-emissions)
- [TERVERIFIKASI] SLB memasarkan Methane Digital Platform, Methane Lidar Camera, continuous monitoring, dan OGMP 2.0 consulting (indikasi arah produk partner case) — [SLB](https://www.slb.com/products-and-services/decarbonizing-industry/methane-emissions-management)

### Inferences
- Bottleneck bergeser dari "bisa mendeteksi?" ke "apakah alert ditindaklanjuti?" (respons 12%). Produk yang menghubungkan deteksi ke prioritas perbaikan, estimasi nilai gas yang hilang, dan pelaporan otomatis (Permen 17/2021, OGMP 2.0) lebih bernilai daripada model deteksi baru.
- Indonesia belum punya measured data menurut IEA dan pelaporan masih manual; "first measurement-informed baseline untuk Indonesia" adalah klaim novelty yang masuk akal bila dibatasi pada flaring (VIIRS) dan pada metana hanya sebagai screening.

### Gaps
- Tidak ditemukan sumber terverifikasi (belum dicari) tentang: methane foundation model, Kayrros Methane Watch, multi-sensor fusion (TROPOMI tip-and-cue ke Sentinel-2/GHGSat), dan LLM assistant untuk emissions reporting. Jangan diklaim tanpa riset lanjutan.
- Status dan jumlah satelit Tanager per akhir 2026 tidak terverifikasi.

---

## 8. Kandidat problem framing (11 kandidat, diurutkan dari paling feasible untuk mahasiswa S1 dalam ~6 minggu dengan data publik)

### Takeaway
Tiga kandidat paling feasible dan paling "Indonesia-specific" adalah: (1) nowcasting/forecasting dan compliance-risk flaring per lokasi flare Indonesia dari VIIRS, (2) surrogate + forecaster carbon intensity berbasis OPGEE dengan uncertainty, dan (3) early warning compressor trip sebagai prekursor non-routine flaring; kandidat citra metana (Sentinel-2/hyperspectral) punya dataset dan baseline publik yang kuat tetapi transferabilitas ke Indonesia lemah.

### Cited Findings
Setiap kandidat memuat: problem statement, baseline konvensional, pendekatan ML, data, metrik, angka dampak bersumber, dan risiko utama. Nama dataset disebut seperlunya; ketersediaan/lisensi rinci menjadi tugas peneliti dataset.

**Kandidat 1 (feasibility tertinggi): Flare Watch Indonesia, forecasting volume flare dan risiko pelampauan batas Permen ESDM 17/2021 per lokasi flare**
- Problem: volume flaring dilaporkan manual oleh operator dan diverifikasi episodik; regulator belum punya pelaporan online — [Ditjen Migas 2026](https://migas.esdm.go.id/post/Pemerintah-Inventarisasi-Pengelolaan-Emisi-Metana-di-Industri-Migas-Siapkan-Langkah-Strategis-dan-Regulasi)
- Baseline konvensional: metering/engineering estimate + laporan periodik; estimasi tahunan VIIRS World Bank; forecast persistence.
- ML: time-series per flare (gradient boosting/temporal model) pada radiant heat VIIRS bulanan + fitur produksi/musim awan; anomaly detection untuk non-routine event; klasifikasi probabilitas rata-rata 6 bulan > 2 MMSCFD; interval prediksi.
- Data: "Flare-Volume-Estimates-by-individual-Flare-Location-2012-2025.xlsx" dan "Flare-volume-and-intensity-estimates-2012-2025.xlsx" — [World Bank](https://www.worldbank.org/en/programs/gasflaringreduction/global-flaring-data); VIIRS Nightfire harian (akses perlu dicek).
- Metrik: MAE/MAPE vs persistence; PR-AUC pelampauan batas; coverage interval.
- Dampak: flaring global 167 bcm, US$54 miliar, 429 Mt CO2e (2025) — [World Bank 2026](https://www.worldbank.org/en/news/press-release/2026/06/23/global-gas-flaring-rises-energy-security); Indonesia ~1.7 bcm (2022) [SNIPPET] — [World Bank regulasi](https://flaringventingregulations.worldbank.org/indonesia); batas 2 MMSCFD — [Ditjen Migas](https://migas.esdm.go.id/post/Pemerintah-Inventarisasi-Pengelolaan-Emisi-Metana-di-Industri-Migas-Siapkan-Langkah-Strategis-dan-Regulasi)
- Risiko utama: tidak ada ground truth per site; VIIRS bias kuat untuk flare kecil (median ratio 0.06 pada kelas <10^6 m³/tahun) — [Brandt 2020](https://iopscience.iop.org/article/10.1088/2515-7620/ab8e17); awan tropis; "operational parameters" tidak tersedia publik sehingga hanya memprediksi dari histori.

**Kandidat 2: Surrogate dan forecaster carbon intensity lapangan (OPGEE-based) dengan uncertainty dan driver attribution**
- Problem: CI per barrel dihitung dengan model spreadsheet yang butuh banyak input dan lambat untuk portofolio/what-if; pelaporan Indonesia masih manual.
- Baseline: run OPGEE per lapangan; inventory emission factor.
- ML: bangkitkan dataset sintetis dengan sweep parameter OPGEE (water-oil ratio, GOR, flaring ratio, steam-oil ratio, kedalaman, umur), latih GBM/NN surrogate, SHAP untuk driver, quantile/conformal untuk UQ, lalu forecast CI sepanjang decline curve.
- Data: OPGEE open-source — [Stanford EAO](https://eao.stanford.edu/research-project/opgee-oil-production-greenhouse-gas-emissions-estimator); parameter lapangan publik (terbatas untuk Indonesia).
- Metrik: R²/MAPE vs OPGEE pada hold-out; kalibrasi interval; speed-up.
- Dampak: benchmark 10.3 g CO2e/MJ dan flaring sebagai driver utama [SNIPPET] — [Stanford News 2018](https://news.stanford.edu/stories/2018/08/measuring-crude-oils-carbon-footprint); preseden speed-up 1e+5 — [OPGM](https://arxiv.org/abs/2401.10170); oil and gas masuk sistem GRK nasional — [Ashurst](https://www.ashurstperkinscoie.com/en/insights/major-overhaul-of-indonesias-carbon-regulatory-framework/)
- Risiko utama: surrogate hanya meniru model (novelty lemah bila tidak ada UQ/forecast/optimasi); tidak ada data ukur untuk validasi; input lapangan Indonesia langka.

**Kandidat 3: Early warning compressor trip/shutdown sebagai prekursor non-routine flaring**
- Problem: trip compressor memicu flaring 1–10 jam per kejadian — [JPT/SPE](https://jpt.spe.org/integrated-machine-learning-and-big-data-analytics-helps-prevent-events-that-could-lead-to-flaring) [SNIPPET]
- Baseline: alarm threshold DCS; model PCA non-adaptif (~70% event, banyak false alarm) [SNIPPET] — [SPE 210008](https://ouci.dntb.gov.ua/works/4E6mAgBl)
- ML: anomaly detection multivariat adaptif (autoencoder/isolation forest + drift handling), prediksi time-to-trip, root-cause via contribution/SHAP, konversi trip terhindar menjadi volume flare dan CO2e.
- Data: dataset sensor publik rotating equipment/proses (peneliti dataset menentukan); tidak ada dataset publik berlabel flaring yang ditemukan.
- Metrik: recall pada false-alarm rate tetap; lead time; avoided flare hours (simulasi).
- Dampak: 35% flaring event berbahaya tertangani pada uji pertama framework industri [SNIPPET] — [JPT/SPE](https://jpt.spe.org/integrated-machine-learning-and-big-data-analytics-helps-prevent-events-that-could-lead-to-flaring); sejalan dengan "Nonroutine Flare Avoidance" SLB — [SLB](https://www.slb.com/products-and-services/decarbonizing-industry/methane-emissions-management)
- Risiko utama: kaitan trip ke volume flare harus diasumsikan; overlap dengan Chamber 2 (asset integrity) sehingga framing emisi harus eksplisit.

**Kandidat 4: Prediksi flaring/venting dari parameter operasi level sumur/lease dengan data regulator publik**
- Problem: memenuhi kalimat case "predict flaring and venting events from operational parameters".
- Baseline: engineering estimate (GOR x produksi dikurangi kapasitas takeaway); persistence.
- ML: klasifikasi/regresi well-month (produksi oil/gas/water, umur sumur, konektivitas pipa, operator) + interpretasi.
- Data: laporan produksi dan flaring bulanan regulator (mis. negara bagian AS; ditentukan peneliti dataset); VIIRS sebagai cross-check.
- Metrik: PR-AUC event flaring; MAE volume; kalibrasi.
- Dampak: keterbatasan infrastruktur gas sebagai penyebab (Permian) — [Payne Institute](https://payneinstitute.mines.edu/the-world-bank-2026-global-gas-flaring-tracker-report-shows-a-rise-in-flaring-for-the-third-year-in-a-row/); eliminasi non-emergency flaring membuka ~100 bcm — [IEA](https://www.iea.org/reports/global-methane-tracker-2026/key-findings)
- Risiko utama: data bukan Indonesia; granularitas bulanan (bukan event jam-an); transfer ke konteks PSC Indonesia harus diargumentasikan.

**Kandidat 5: Super-emitter risk scoring untuk prioritisasi LDAR**
- Problem: survei LDAR seragam memeriksa semua komponen (21,000 komponen di Badak) padahal emisi sangat terkonsentrasi.
- Baseline: jadwal OGI periodik seragam.
- ML: model ranking/klasifikasi probabilitas site menjadi super-emitter dari atribut (umur, produksi, jenis equipment, operator, histori deteksi), evaluasi sebagai kebijakan inspeksi.
- Data: katalog plume publik (Carbon Mapper/MARS) digabung data infrastruktur publik; ditentukan peneliti dataset.
- Metrik: recall@k, lift, "emisi ditemukan per kunjungan" vs acak.
- Dampak: 0.05–1.66% site = 50–79% emisi — [Sherwin 2024](https://eao.stanford.edu/publications/journal-articles/us-oil-and-gas-system-emissions-nearly-one-million-aerial-site); Badak: payback 4 bulan, $9/tCO2e — [World Bank](https://www.worldbank.org/en/news/feature/2026/06/02/where-the-gas-went-fixing-leaks-to-boost-savings-and-energy-security-in-indonesia)
- Risiko utama: join spasial plume ke infrastruktur; label bias oleh cakupan survei; intermittency (median ~2.4 jam) — [Cusworth 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936207)

**Kandidat 6: Deteksi super-emitter metana pada Sentinel-2 dengan penurunan false positive**
- Problem: produk band-ratio (MBMP) penuh false positive dan butuh analis.
- Baseline: MBMP (precision 0.11, recall 0.24) — [CH4Net](https://amt.copernicus.org/articles/17/2583/2024/)
- ML: U-Net/segmentation atau fine-tune model terbuka; uncertainty; human-in-the-loop triage.
- Data: dataset CH4Net/MARS-S2L/MethaneSET-S2 (lisensi MARS-S2L non-commercial) — [Hugging Face](https://huggingface.co/datasets/UNEP-IMEO/MARS-S2L/blob/main/README.md)
- Metrik: precision/recall/FPR scene-level; IoU; bandingkan dengan CH4Net (precision 0.30, recall 0.84, IoU 0.57) dan MARS-S2L (78% deteksi pada FPR 8%).
- Dampak: respons penuh pada alert MARS akan memangkas ~6 Mt — [IEA](https://www.iea.org/reports/global-methane-tracker-2026/key-findings)
- Risiko utama: limit deteksi 1–3 t/h dan hanya permukaan arid homogen — [Varon 2021](https://amt.copernicus.org/articles/14/2771/2021/); relevansi Indonesia rendah (awan, vegetasi); sulit mengalahkan MARS-S2L.

**Kandidat 7: Segmentasi plume metana hyperspectral (STARCOP) dan uji zero-shot ke EMIT di Asia Tenggara**
- Problem: matched filter (mag1c) punya FPR tinggi sehingga butuh inspeksi manual.
- Baseline: mag1c + morfologi (F1 67.45 kuat / 39.95 lemah; FPR per tile 75.43) — [STARCOP](https://pmc.ncbi.nlm.nih.gov/articles/PMC10656523/)
- ML: U-Net/LinkNet ringan pada mag1c + RGB; evaluasi domain shift; opsi Mag1c-SAS — [arXiv 2606.03675](https://arxiv.org/abs/2606.03675)
- Data: STARCOP (60 GB) — [Zenodo](https://zenodo.org/records/7863343); EMIT-MSeg.
- Metrik: F1 kuat/lemah, AUPRC, FPR per tile; target melampaui 81.96/43.42.
- Dampak: super-emitter ≈ 50% emisi regional — [Cusworth 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936207)
- Risiko utama: compute dan ukuran data; hampir tidak ada plume terkonfirmasi di Indonesia untuk demo; offshore butuh glint dan threshold orde t/h — [Roger 2025](https://amt.copernicus.org/articles/18/5545/2025/)

**Kandidat 8: Klasifikasi video OGI (leak/no-leak dan kelas ukuran leak)**
- Problem: OGI bergantung operator dan tidak memberi ukuran leak.
- Baseline: penilaian visual operator; GasNet/VideoGasNet sebagai pembanding.
- ML: 3D CNN/video transformer dengan temporal features; estimasi kelas laju leak.
- Data: GasVid (akses perlu dicek peneliti dataset).
- Metrik: akurasi per jarak dan ukuran; target melampaui 78.2% (3 kelas) dan 39.1% (8 kelas) — [VideoGasNet](https://eao.stanford.edu/publications/journal-articles/videogasnet-deep-learning-natural-gas-methane-leak-classification)
- Dampak: LDAR Badak, 247 leak, 145–200 t CH4/tahun — [World Bank](https://www.worldbank.org/en/news/feature/2026/06/02/where-the-gas-went-fixing-leaks-to-boost-savings-and-energy-security-in-indonesia)
- Risiko utama: data terkontrol (jarak 4.6–15.6 m, latar bersih); performa jatuh pada jarak 13–16 m — [GasNet](https://arxiv.org/abs/1904.08500); akses/ukuran dataset; overlap dengan Chamber 2 (computer vision leak).

**Kandidat 9: Inversi sensor continuous monitoring (deteksi, lokalisasi, kuantifikasi) physics-informed**
- Problem: solusi CM komersial underestimate −41 sampai −82% dan time-to-detection 5.5–21.2 jam — [METEC](https://metec.colostate.edu/continuous-monitoring-solutions/)
- Baseline: inversi Gaussian plume least-squares.
- ML: fitur fisika (Gaussian plume forward model, wind rose) + ML/Bayesian inversion dengan UQ; simulasi untuk augmentasi.
- Data: data controlled-release METEC/ADED publik (ketersediaan dicek peneliti dataset); data sintetis.
- Metrik: POD vs laju, akurasi lokalisasi equipment-level, error kuantifikasi (fraksi dalam factor of 3; pembanding 7–71%).
- Dampak: 90% detection limit solusi saat ini 0.5–6.8 kg/h [SNIPPET] — [ChemRxiv](https://chemrxiv.org/engage/chemrxiv/article-details/673f839a5a82cea2fa46b483)
- Risiko utama: akses data; kompleksitas fisika; sulit didemokan tanpa sensor nyata.

**Kandidat 10: Rekonsiliasi MRV, laporan vs observasi (anomaly detection ala OGMP 2.0 Level 5)**
- Problem: gap inventory vs measurement (3x di AS) dan pelaporan manual Indonesia.
- Baseline: audit manual; emission factor default (DE 98%).
- ML: model ekspektasi emisi/flaring dari aktivitas, lalu deteksi anomali antara laporan dan observasi satelit; koreksi DE berbasis bukti.
- Data: flaring VIIRS per lokasi (World Bank) + volume laporan publik (terbatas).
- Metrik: deteksi discrepancy tersimulasi; MAE rekonsiliasi.
- Dampak: loss rate 2.95% vs ~1% inventory — [Sherwin 2024](https://eao.stanford.edu/publications/journal-articles/us-oil-and-gas-system-emissions-nearly-one-million-aerial-site); DE 91.1% vs 98% — [Plant 2022](https://eao.stanford.edu/publications/journal-articles/inefficient-and-unlit-natural-gas-flares-both-emit-large-quantities); Level 5 baru 16% produksi — [IEA](https://www.iea.org/reports/global-methane-tracker-2026/strategies-to-speed-action)
- Risiko utama: tidak ada data laporan per site Indonesia; berisiko jadi konsep tanpa evaluasi kuantitatif.

**Kandidat 11 (feasibility terendah): Klasifikasi status flare (lit/unlit/smoking) dari citra atau video**
- Problem: unlit flare dan pembakaran tidak efisien membuat DE efektif 91.1% bukan 98%.
- Baseline: cek visual operator/pilot flame sensor; asumsi DE 98%.
- ML: klasifikasi citra/video; estimasi proxy combustion efficiency.
- Data: tidak ditemukan dataset publik terverifikasi pada sesi ini.
- Metrik: F1 per kelas; false alarm per hari.
- Dampak: unlit ~3–5% waktu [SNIPPET] — [Univ. Michigan](https://news.engin.umich.edu/2022/09/flaring-allows-more-methane-into-the-atmosphere-than-we-thought/); ~5x metana flaring — [Plant 2022](https://eao.stanford.edu/publications/journal-articles/inefficient-and-unlit-natural-gas-flares-both-emit-large-quantities)
- Risiko utama: ketiadaan data berlabel; harus mengumpulkan/menyintesis sendiri.

### Inferences
- Kombinasi yang paling kuat untuk abstrak (menurut saya): Kandidat 1 sebagai inti (data nyata Indonesia, target regulasi konkret, preliminary finding bisa dihasilkan dalam hitungan hari) ditambah lapisan Kandidat 2 (mengubah volume flare menjadi kontribusi CI per barrel) atau Kandidat 10 (rekonsiliasi). Ini menutup dua dari tiga contoh di case ("predict flaring" dan "monitor and forecast carbon intensity") dengan satu pipeline dan cocok dengan lini SLB (Flaring Reduction, Methane Digital Platform).
- Kandidat 3 adalah pilihan terbaik bila tim ingin "operational parameters" yang sesungguhnya, tetapi harus menjaga framing emisi agar tidak dinilai salah chamber.
- Kandidat berbasis citra metana (6, 7) paling "wah" tetapi paling rapuh saat ditanya "apakah bekerja di Indonesia?"; bila dipilih, posisikan sebagai screening super-emitter clear-sky dan sertakan analisis observabilitas tropis sebagai temuan awal.
- Urutan feasibility ini adalah penilaian saya berdasarkan ketersediaan data publik, kebutuhan compute, dan kemudahan evaluasi; belum memperhitungkan keahlian spesifik tim.

### Gaps
- Ketersediaan, ukuran, dan lisensi tiap dataset belum diverifikasi di sini (tugas peneliti dataset): akses nightly VIIRS Nightfire, GasVid, data METEC/ADED, data regulator AS, katalog plume Carbon Mapper.
- Belum ada preliminary finding numerik untuk Indonesia; file per-lokasi World Bank perlu diunduh dan dianalisis oleh tim (riset ini dilarang mengunduh file).
- Tidak ada angka dampak terverifikasi untuk sub-topik flare gas recovery, soft sensor, dan optimasi energi artificial lift, sehingga tidak dijadikan kandidat.
