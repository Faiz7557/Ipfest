# Sambungkan laporan OSHA SIR (NAICS 213111/213112) ke data pelanggaran OSHA dari arsip DataLumos 100441-V2.zip.
# Zip dibaca secara streaming (24 GB jika diekstrak); hanya baris dengan activity_nr = nomor Inspection SIR yang disimpan.
# Pemakaian: python -I k1_06_join_pelanggaran.py <100441-V2.zip> <sir_213111_213112.csv> <out_dir>
import csv
import io
import os
import sys
import zipfile

zpath, sir, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(10**7)
ids = {r["Inspection"].strip() for r in csv.DictReader(open(sir, encoding="utf-8", newline="")) if r["Inspection"].strip()}
print("nomor inspeksi SIR:", len(ids))
z = zipfile.ZipFile(zpath)


def stream(name, keep, label):
    n = hit = 0
    max_iss = max_load = ""
    out = open(os.path.join(outdir, keep), "w", encoding="utf-8", newline="")
    with z.open(name) as f:
        rd = csv.DictReader(io.TextIOWrapper(f, encoding="latin-1", newline=""))
        w = csv.DictWriter(out, fieldnames=rd.fieldnames)
        w.writeheader()
        for r in rd:
            n += 1
            max_load = max(max_load, r.get("load_dt") or "")
            max_iss = max(max_iss, r.get("issuance_date") or "")
            if r["activity_nr"].strip() in ids:
                hit += 1
                w.writerow(r)
    out.close()
    print(f"{label}: {n:,} baris dibaca | {hit:,} cocok | issuance terbaru {max_iss or '-'} | load_dt terbaru {max_load[:10]}")


stream("osha_violation.csv", "pelanggaran_sir.csv", "osha_violation")
stream("osha_violation_gen_duty_std.csv", "general_duty_sir.csv", "osha_violation_gen_duty_std")
