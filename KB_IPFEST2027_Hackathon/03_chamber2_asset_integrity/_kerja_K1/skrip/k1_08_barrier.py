# Analisis data pelanggaran OSHA sektor jasa migas (hasil k1_07) untuk K1:
#  (1) join fuzzy laporan SIR ke inspeksi (ZIP sama + tanggal buka 0-120 hari setelah kejadian + kemiripan nama),
#      karena nomor Inspection SIR (7 digit) tidak sama dengan activity_nr di arsip (9 digit);
#  (2) profil pelanggaran sektor per keluarga barrier (dipetakan ke IOGP Life-Saving Rules bila ada padanannya);
#  (3) tabel silang kategori kejadian SIR x keluarga barrier untuk laporan yang tersambung.
# Pemakaian: python -I k1_08_barrier.py <inspeksi_migas.csv> <pelanggaran_migas.csv> <sir_213111_213112.csv> <out_dir>
import collections
import csv
import datetime as dt
import difflib
import os
import re
import sys

insp_p, viol_p, sir_p, outdir = sys.argv[1:5]
sys.stdout.reconfigure(encoding="utf-8")

# Keluarga barrier dari nomor standar (part 4 digit + section 4 digit, mis. 19100212 = 1910.212).
FAM = [  # (nama, LSR IOGP padanan, part, section_min, section_max)
    ("Isolasi energi (LOTO)", "Energy Isolation", 1910, 147, 147),
    ("Pelindung mesin / titik jepit", "Line of Fire", 1910, 211, 219),
    ("Pelindung mesin / titik jepit", "Line of Fire", 1910, 241, 244),
    ("Galian / gangguan tanah", "-", 1926, 650, 652),
    ("Bahan kimia, H2S, pernapasan, PSM", "-", 1910, 101, 111),
    ("Bahan kimia, H2S, pernapasan, PSM", "-", 1910, 120, 120),
    ("Pengangkatan & alat angkut", "Safe Mechanical Lifting", 1910, 176, 184),
    ("Pengangkatan & alat angkut", "Safe Mechanical Lifting", 1926, 250, 251),
    ("Pengangkatan & alat angkut", "Safe Mechanical Lifting", 1926, 1400, 1442),
    ("Bekerja di ketinggian / permukaan kerja", "Working at Height", 1910, 21, 30),
    ("Bekerja di ketinggian / permukaan kerja", "Working at Height", 1926, 450, 503),
    ("Bekerja di ketinggian / permukaan kerja", "Working at Height", 1926, 1050, 1060),
    ("Ruang terbatas", "Confined Space", 1910, 146, 146),
    ("Ruang terbatas", "Confined Space", 1926, 1200, 1213),
    ("Pekerjaan panas / las", "Hot Work", 1910, 251, 255),
    ("Kelistrikan", "Energy Isolation", 1910, 301, 399),
    ("Kelistrikan", "Energy Isolation", 1926, 400, 449),
    ("Kebakaran & cairan mudah terbakar", "-", 1910, 106, 106),
    ("Kebakaran & cairan mudah terbakar", "-", 1910, 155, 165),
    ("Kebakaran & cairan mudah terbakar", "-", 1910, 33, 39),
    ("Kebakaran & cairan mudah terbakar", "-", 1926, 150, 155),
    ("Bahan kimia, H2S, pernapasan, PSM", "-", 1910, 119, 119),
    ("Bahan kimia, H2S, pernapasan, PSM", "-", 1910, 134, 134),
    ("Bahan kimia, H2S, pernapasan, PSM", "-", 1910, 1000, 1200),
    ("APD", "-", 1910, 132, 138),
    ("APD", "-", 1926, 95, 107),
    ("Pencatatan & pelaporan", "-", 1904, 0, 9999),
    ("P3K, sanitasi, kebisingan", "-", 1910, 95, 95),
    ("P3K, sanitasi, kebisingan", "-", 1910, 141, 151),
]


def family(std):
    s = std.strip().upper()
    if s.startswith("5A"):
        return ("General Duty Clause 5(a)(1)", "-")
    m = re.match(r"(\d{4})(\d{4})", s)
    if not m:
        # Kode huruf (mis. OD040005) atau format lain = standar negara bagian state-plan, tidak dipetakan ke CFR.
        return ("Standar state-plan (tak dipetakan)", "-")
    part, sec = int(m.group(1)), int(m.group(2))
    for name, lsr, p, a, b in FAM:
        if part == p and a <= sec <= b:
            return (name, lsr)
    return ("Lainnya", "-")


insp = {r["activity_nr"]: r for r in csv.DictReader(open(insp_p, encoding="utf-8", newline=""))}
viol = [r for r in csv.DictReader(open(viol_p, encoding="utf-8", newline="")) if r["delete_flag"].strip() != "X"]
vby = collections.defaultdict(list)
for r in viol:
    vby[r["activity_nr"]].append(r)
yrs = collections.Counter(r["open_date"][:4] for r in insp.values())
print(f"inspeksi sektor: {len(insp):,} | dengan >=1 pelanggaran aktif: {len(vby):,} | pelanggaran aktif: {len(viol):,}")
print("inspeksi per dekade:", sorted(collections.Counter((y[:3] + '0s') for y in yrs.elements() if y).items()))
print("jenis inspeksi:", collections.Counter(r["insp_type"] for r in insp.values()).most_common())

# (2) Profil sektor per keluarga barrier, semua tahun dan 2007-2016, dan hanya pelanggaran Serious/Willful/Repeat.
def profile(rows, label):
    c = collections.Counter(family(r["standard"])[0] for r in rows)
    tot = sum(c.values())
    print(f"\n[{label}] n={tot:,}")
    for k, v in c.most_common():
        print(f"  {v:6,} ({100*v/tot:4.1f}%)  {k}")
    return c


recent = [r for r in viol if "2007-01-01" <= (insp.get(r["activity_nr"], {}).get("open_date") or "") < "2017-01-01"]
serious = [r for r in recent if r["viol_type"] in ("S", "W", "R")]
acc = [r for r in serious if insp[r["activity_nr"]]["insp_type"] in ("A", "M")]
p_all = profile(recent, "pelanggaran sektor 2007-2016")
p_ser = profile(serious, "Serious/Willful/Repeat 2007-2016")
p_acc = profile(acc, "S/W/R dari inspeksi akibat kecelakaan (insp_type A/M) 2007-2016")
std_top = collections.Counter(r["standard"].strip()[:8] for r in serious).most_common(15)
print("\nstandar S/W/R teratas 2007-2016:", std_top)

with open(os.path.join(outdir, "profil_barrier_sektor.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["keluarga_barrier", "lsr_iogp", "n_semua_2007_2016", "n_serius_2007_2016", "n_serius_kecelakaan_2007_2016"])
    lsr = {family(r["standard"])[0]: family(r["standard"])[1] for r in viol}
    for k in sorted(p_all, key=lambda x: -p_all[x]):
        w.writerow([k, lsr.get(k, "-"), p_all[k], p_ser.get(k, 0), p_acc.get(k, 0)])

# (1) Join fuzzy SIR -> inspeksi.
STOP = re.compile(r"\b(INC|LLC|L\.?L\.?C|LP|LTD|CORP|CORPORATION|COMPANY|CO|SERVICES?|THE|OF|AND|OILFIELD|OIL|GAS|WELL|ENERGY)\b|[^A-Z0-9 ]")


def norm(s):
    return " ".join(STOP.sub(" ", s.upper()).split())


byzip = collections.defaultdict(list)
for r in insp.values():
    byzip[r["site_zip"][:5]].append(r)
sir = list(csv.DictReader(open(sir_p, encoding="utf-8", newline="")))
match, eligible = [], 0
for s in sir:
    m, d, y = s["EventDate"].split("/")
    ev = dt.date(int(y), int(m), int(d))
    if ev >= dt.date(2016, 10, 1):  # snapshot berhenti Jan 2017; beri ruang buka inspeksi
        continue
    eligible += 1
    best = None
    for r in byzip.get(s["Zip"][:5], []):
        if not r["open_date"]:
            continue
        gap = (dt.date.fromisoformat(r["open_date"]) - ev).days
        if 0 <= gap <= 120:
            sim = difflib.SequenceMatcher(None, norm(s["Employer"]), norm(r["estab_name"])).ratio()
            if best is None or sim > best[0]:
                best = (sim, gap, r)
    if best and best[0] >= 0.6:
        match.append((s, best))
print(f"\nSIR yang bisa dicocokkan (kejadian < Okt 2016): {eligible} | tersambung (sim>=0,6): {len(match)} | "
      f"punya pelanggaran aktif: {sum(b[2]['activity_nr'] in vby for _, b in match)}")
for s, (sim, gap, r) in match[:12]:
    print(f"  sim {sim:.2f} | +{gap:3d} hari | {s['Employer'][:32]:32s} ~ {r['estab_name'][:32]:32s} | jenis {r['insp_type']}")

# (3) Kategori kejadian SIR x keluarga barrier yang dikutip.
CAT = {"2": "transport", "3": "fire_explosion", "4": "fall", "5": "exposure", "6": "contact", "7": "overexertion"}
xt = collections.defaultdict(collections.Counter)
rows_out = []
for s, (sim, gap, r) in match:
    cat = CAT.get(s["Event"].strip()[:1], "other")
    fams = sorted({family(v["standard"])[0] for v in vby.get(r["activity_nr"], [])})
    for f_ in fams:
        xt[cat][f_] += 1
    rows_out.append({"sir_id": s["ID"], "event_date": s["EventDate"], "kategori": cat, "activity_nr": r["activity_nr"],
                     "similarity": round(sim, 2), "hari_ke_inspeksi": gap, "insp_type": r["insp_type"],
                     "keluarga_barrier": "; ".join(fams), "standar": "; ".join(sorted({v["standard"].strip() for v in vby.get(r["activity_nr"], [])}))})
print("\nkategori SIR x keluarga barrier (jumlah inspeksi):")
for cat, c in sorted(xt.items(), key=lambda x: -sum(x[1].values())):
    print(f"  {cat:15s} {dict(c.most_common(5))}")
with open(os.path.join(outdir, "sir_x_pelanggaran.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows_out[0].keys()) if rows_out else ["sir_id"])
    w.writeheader()
    w.writerows(rows_out)
print("ditulis: profil_barrier_sektor.csv, sir_x_pelanggaran.csv")
