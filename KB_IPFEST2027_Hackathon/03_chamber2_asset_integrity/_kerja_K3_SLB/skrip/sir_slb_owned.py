# Subset SIR SLB yang dimiliki SLB pada tanggal kejadian (Cameron sejak 1 Apr 2016, ChampionX sejak 16 Jul 2025).
# Pemakaian: python -I sir_slb_owned.py <sir_slb_rows.csv> <csv_SIR_penuh>
import csv, sys, collections, datetime as dt
sys.stdout.reconfigure(encoding="utf-8")
def d(s): m, dd, y = s.split("/"); return dt.date(int(y), int(m), int(dd))
def owned(r):
    e = r["Employer"].lower(); t = d(r["EventDate"])
    if "cameron" in e and "schlumberger" not in e: return t >= dt.date(2016, 4, 1)
    if "championx" in e: return t >= dt.date(2025, 7, 16)
    return True
rs = [r for r in csv.DictReader(open(sys.argv[1], encoding="utf-8", newline="")) if owned(r)]
assert len(rs) > 0
G = {"64": "caught in/compressed", "62": "struck by object", "60": "contact unspecified", "65": "caught/entangled (2023+ code)",
     "43": "fall to lower level", "41": "fall to lower level (2023+)", "42": "fall same level", "53": "exposure temperature",
     "55": "exposure harmful substance", "51": "exposure electricity", "31": "fire", "32": "explosion", "71": "overexertion"}
def grp(r): return r["Event"].strip()[:2]
print("n owned =", len(rs), "amputasi =", sum(float(r["Amputation"] or 0) > 0 for r in rs))
print("per tahun", sorted(collections.Counter(r["EventDate"][-4:] for r in rs).items()))
for k, c in collections.Counter(grp(r) for r in rs).most_common(): print(f"  {k} {G.get(k,'?'):30s} {c:3d} {100*c/len(rs):5.1f}%")
full = [r for r in csv.DictReader(open(sys.argv[2], encoding="latin-1", newline="")) if r["Primary NAICS"].startswith(("213111", "213112"))]
print("benchmark n =", len(full), "amputasi% =", round(100 * sum(float(r["Amputation"] or 0) > 0 for r in full) / len(full), 1))
bc = collections.Counter(grp(r) for r in full)
for k, c in bc.most_common(14): print(f"  {k} {G.get(k,'?'):30s} {c:4d} {100*c/len(full):5.1f}%")
print("benchmark fire+explosion (31,32):", bc["31"] + bc["32"], "transport (2x):", sum(v for k, v in bc.items() if k.startswith("2")))
