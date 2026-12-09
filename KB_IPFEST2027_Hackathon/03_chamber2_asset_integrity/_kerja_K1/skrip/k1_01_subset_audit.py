# Ambil subset OSHA SIR untuk NAICS 213111/213112 dan audit kunci join (tanggal, koordinat, alamat).
# Pemakaian: python -I k1_01_subset_audit.py <January2015toDecember2025.csv> <out_subset.csv>
import collections
import csv
import random
import re
import sys

src, out = sys.argv[1], sys.argv[2]
sys.stdout.reconfigure(encoding="utf-8")
rows = [r for r in csv.DictReader(open(src, encoding="latin-1", newline=""))
        if r["Primary NAICS"].startswith(("213111", "213112"))]
assert len(rows) == 2579, len(rows)  # angka di 03_K3_SLB_mekanisme_realisasi_masalah.md


def has(r, k):
    return bool(r[k].strip())


print("n =", len(rows))
for k in ["EventDate", "Latitude", "Longitude", "Zip", "Address1", "Inspection"]:
    print(f"{k:12s} terisi {sum(has(r, k) for r in rows):5d}")

coords = collections.Counter((r["Latitude"], r["Longitude"]) for r in rows if has(r, "Latitude"))
print("koordinat unik:", len(coords), "| koordinat dipakai >=5 laporan:", sum(c >= 5 for c in coords.values()))
print("5 koordinat terbanyak:", coords.most_common(5))

# Heuristik alamat: jalan pedesaan/lease (kemungkinan lokasi kerja) vs alamat kantor/yard.
FIELD = re.compile(r"\b(CR|FM|RR|HWY|HIGHWAY|COUNTY ROAD|RANCH|LEASE|PAD|WELL|SEC(TION)?|MILE|SH|US|STATE (HWY|HIGHWAY|ROAD))\b", re.I)
OFFICE = re.compile(r"\b(SUITE|STE|BLVD|PKWY|PARKWAY|PLAZA|INDUSTRIAL|PARK)\b", re.I)
f = sum(bool(FIELD.search(r["Address1"])) for r in rows)
o = sum(bool(OFFICE.search(r["Address1"])) for r in rows)
print(f"alamat pola lapangan: {f} ({100*f/len(rows):.1f}%) | pola kantor/industri: {o} ({100*o/len(rows):.1f}%)")

random.seed(7)
print("\nSampel 20 (Address1 | City, State | lat, lon | potongan narasi):")
for r in random.sample(rows, 20):
    print(f"- {r['Address1'][:40]:40s} | {r['City']}, {r['State']} | {r['Latitude']}, {r['Longitude']} | {r['Final Narrative'][:70]}")

with open(out, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=rows[0].keys())
    w.writeheader()
    w.writerows(rows)
print("\nsubset ditulis:", out)
