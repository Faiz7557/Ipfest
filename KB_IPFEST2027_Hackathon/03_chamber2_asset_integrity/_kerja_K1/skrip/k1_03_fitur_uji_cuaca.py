# Bangun fitur cuaca per insiden dan uji apakah join tanggal+koordinat bermakna.
# Uji utama: kasus heat stress (OIICS 53) harus jatuh pada hari yang lebih panas dari hari sekitarnya
# (+-6 hari) di lokasi yang sama (anomali > 0). Placebo: hari -6 dipakai sebagai "hari kejadian"; sinyal harus melemah.
# Cache bisa berisi jendela 29 hari (versi awal) atau 13 hari; keduanya dipotong ke +-6 hari di sekitar kejadian.
# Pemakaian: python -I k1_03_fitur_uji_cuaca.py <sir_213111_213112.csv> <cuaca.jsonl> <out_fitur.csv>
import csv
import json
import statistics as st
import sys

from scipy.stats import mannwhitneyu, wilcoxon

src, cache, out = sys.argv[1], sys.argv[2], sys.argv[3]
sys.stdout.reconfigure(encoding="utf-8")
rows = {r["ID"]: r for r in csv.DictReader(open(src, encoding="utf-8", newline=""))}


def feats(daily, k):
    """Fitur untuk 'hari kejadian' di indeks k jendela 13 hari."""
    tx, ax = daily["temperature_2m_max"], daily["apparent_temperature_max"]
    tn, pr = daily["temperature_2m_min"], daily["precipitation_sum"]
    if tx[k] is None or ax[k] is None:
        return None
    others = [v for i, v in enumerate(tx) if i != k and v is not None]
    return {"tmax": tx[k], "tmin": tn[k], "atmax": ax[k], "precip": pr[k] or 0.0,
            "tmax_anom": tx[k] - st.mean(others)}


F, P = [], []  # fitur hari kejadian, fitur placebo (hari ke-0 jendela = kejadian - 6 hari)
for line in open(cache, encoding="utf-8"):
    c = json.loads(line)
    r = rows[c["ID"]]
    k0 = c["daily"]["time"].index(c["event_date"])
    daily = {key: v[k0 - 6:k0 + 7] for key, v in c["daily"].items()}
    assert len(daily["time"]) == 13 and daily["time"][6] == c["event_date"]
    base = {"ID": c["ID"], "heat": r["Event"].strip().startswith("53"), "state": r["State"],
            "month": int(c["event_date"][5:7])}
    f, p = feats(daily, 6), feats(daily, 0)
    if f:
        F.append({**base, **f})
    if p:
        P.append({**base, **p})
print(f"insiden dengan cuaca: {len(F)} dari {len(rows)}")


def test(data, label):
    h = [d["tmax_anom"] for d in data if d["heat"]]
    o = [d["tmax_anom"] for d in data if not d["heat"]]
    u = mannwhitneyu(h, o, alternative="greater")
    w = wilcoxon(h, alternative="greater")
    print(f"[{label}] anomali Tmax heat (n={len(h)}): median {st.median(h):+.2f} C | "
          f"non-heat (n={len(o)}): median {st.median(o):+.2f} C | "
          f"Mann-Whitney p={u.pvalue:.2g} | Wilcoxon heat>0 p={w.pvalue:.2g}")


test(F, "hari kejadian")
test(P, "placebo hari -6")

# Pembanding musim: Tmax absolut heat vs non-heat, hanya Juni-September dan negara bagian yang sama.
hs = {d["state"] for d in F if d["heat"]}
sub = [d for d in F if 6 <= d["month"] <= 9 and d["state"] in hs]
h = [d["tmax"] for d in sub if d["heat"]]
o = [d["tmax"] for d in sub if not d["heat"]]
print(f"[Jun-Sep, negara bagian sama] Tmax heat median {st.median(h):.1f} C (n={len(h)}) vs "
      f"non-heat {st.median(o):.1f} C (n={len(o)}) | Mann-Whitney p={mannwhitneyu(h, o, alternative='greater').pvalue:.2g}")

with open(out, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["ID", "tmax", "tmin", "atmax", "precip", "tmax_anom"])
    w.writeheader()
    for d in F:
        w.writerow({k: d[k] for k in w.fieldnames})
print("fitur ditulis:", out)
