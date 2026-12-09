# Rakit teks sitasi General Duty Clause 5(a)(1) untuk inspeksi sektor jasa migas.
# Teks ini menguraikan bahaya dan cara pengendalian yang layak ("feasible means of abatement"),
# karena bahaya wellsite banyak yang tidak punya standar OSHA spesifik.
# Pemakaian: python -I k1_09_teks_gdc.py <folder 100441-V2> <inspeksi_migas.csv> <out_gdc_migas.csv>
import collections
import csv
import os
import sys

folder, insp_p, out = sys.argv[1:4]
sys.stdout.reconfigure(encoding="utf-8")
insp = {r["activity_nr"]: r for r in csv.DictReader(open(insp_p, encoding="utf-8", newline=""))}
lines = collections.defaultdict(list)
with open(os.path.join(folder, "osha_violation_gen_duty_std.csv"), encoding="latin-1", newline="") as f:
    for r in csv.DictReader(f):
        a = r["activity_nr"].strip()
        if a in insp:
            lines[(a, r["citation_id"].strip())].append((int(r["line_nr"] or 0), r["line_text"]))
with open(out, "w", encoding="utf-8", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["activity_nr", "citation_id", "open_date", "insp_type", "estab_name", "teks"])
    for (a, c), ls in sorted(lines.items()):
        text = " ".join(t.strip() for _, t in sorted(ls))
        w.writerow([a, c, insp[a]["open_date"], insp[a]["insp_type"], insp[a]["estab_name"], " ".join(text.split())])
print(f"sitasi GDC sektor migas: {len(lines):,} dari {len({a for a, _ in lines}):,} inspeksi")
