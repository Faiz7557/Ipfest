# Analisis OSHA Severe Injury Reports untuk entitas SLB dan pembanding NAICS 213111/213112.
# Pemakaian: python -I sir_slb.py <csv> <out_dir>
import csv, sys, re, collections, os
path, out = sys.argv[1], sys.argv[2]
sys.stdout.reconfigure(encoding="utf-8")
PAT = re.compile(r"schlumberger|\bslb\b|smith international|\bm-i\b|m-i swaco|m i swaco|\bmi swaco|cameron (international|solutions)|\bsensia\b|championx|onesubsea|weatherford", re.I)
EXCL = re.compile(r"weatherford", re.I)  # weatherford bukan SLB; hanya untuk mencegah salah tangkap pola lain
rows = list(csv.DictReader(open(path, encoding="latin-1", newline="")))
slb = [r for r in rows if PAT.search(r["Employer"]) and not EXCL.search(r["Employer"])]
# buang yang jelas bukan SLB (mis. 'SLB' di nama lain) -> tampilkan nama unik untuk dicek manual
names = collections.Counter(r["Employer"].strip().upper() for r in slb)
print("== nama employer cocok:", len(names))
for n, c in names.most_common(): print(f"{c:4d}  {n}")
def year(r): return r["EventDate"].split("/")[-1][:4]
def summarize(rs, label):
    print(f"\n######## {label}: n={len(rs)}")
    print("per tahun:", sorted(collections.Counter(year(r) for r in rs).items()))
    print("amputasi:", sum(float(r['Amputation'] or 0) > 0 for r in rs), "rawat inap:", sum(float(r['Hospitalized'] or 0) > 0 for r in rs))
    ev2 = collections.Counter(r["Event"][:2] for r in rs)
    print("Event OIICS 2-digit:", ev2.most_common(12))
    for k in ["EventTitle", "NatureTitle", "Part of Body Title", "SourceTitle"]:
        print(f"-- {k}:")
        for v, c in collections.Counter(r[k] for r in rs).most_common(10): print(f"   {c:4d} ({100*c/len(rs):4.1f}%)  {v}")
    print("-- per NAICS:", collections.Counter(r["Primary NAICS"] for r in rs).most_common(8))
    print("-- per state:", collections.Counter(r["State"] for r in rs).most_common(8))
summarize(slb, "SLB (semua entitas)")
bench = [r for r in rows if r["Primary NAICS"].startswith(("213111", "213112"))]
summarize(bench, "Pembanding NAICS 213111+213112 (semua employer)")
with open(os.path.join(out, "sir_slb_rows.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(slb)
