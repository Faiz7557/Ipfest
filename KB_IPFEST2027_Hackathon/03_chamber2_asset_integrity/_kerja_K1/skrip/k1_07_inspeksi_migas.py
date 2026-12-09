# Ekstrak inspeksi OSHA sektor jasa migas (NAICS 213111/213112 atau SIC 1381/1389) dan pelanggarannya
# dari arsip DataLumos 100441-V2.zip (snapshot OSHA enforcement, load terakhir 29 Jan 2017).
# XML inspeksi (5,7 GB) dan CSV pelanggaran (1,4 GB) dibaca streaming, dari zip atau dari folder hasil ekstraksinya.
# Pemakaian: python -I k1_07_inspeksi_migas.py <100441-V2.zip | folder 100441-V2> <out_dir>
import csv
import io
import os
import sys
import xml.etree.ElementTree as ET
import zipfile

zpath, outdir = sys.argv[1], sys.argv[2]
sys.stdout.reconfigure(encoding="utf-8")
z = None if os.path.isdir(zpath) else zipfile.ZipFile(zpath)


def src(name):
    return open(os.path.join(zpath, name), "rb") if z is None else z.open(name)

KEEP = ["activity_nr", "estab_name", "site_address", "site_city", "site_state", "site_zip", "naics_code", "sic_code",
        "insp_type", "insp_scope", "safety_hlth", "nr_in_estab", "open_date", "close_case_date"]

n = 0
ids = set()
with src("osha_inspection.xml") as f, open(os.path.join(outdir, "inspeksi_migas.csv"), "w", encoding="utf-8", newline="") as out:
    w = csv.DictWriter(out, fieldnames=KEEP)
    w.writeheader()
    for _, el in ET.iterparse(f, events=("end",)):
        if el.tag != "row":
            continue
        n += 1
        naics, sic = (el.findtext("naics_code") or "").strip(), (el.findtext("sic_code") or "").strip()
        if naics in ("213111", "213112") or (not naics and sic in ("1381", "1389")):
            rec = {k: (el.findtext(k) or "").strip() for k in KEEP}
            ids.add(rec["activity_nr"])
            w.writerow(rec)
        el.clear()
        if n % 1_000_000 == 0:
            print(f"{n:,} inspeksi dibaca, {len(ids):,} migas", flush=True)
print(f"inspeksi total {n:,} | sektor migas {len(ids):,}", flush=True)

VKEEP = ["activity_nr", "citation_id", "delete_flag", "standard", "viol_type", "issuance_date", "current_penalty",
         "initial_penalty", "nr_instances", "nr_exposed", "gravity", "hazcat"]
hit = 0
with src("osha_violation.csv") as f, open(os.path.join(outdir, "pelanggaran_migas.csv"), "w", encoding="utf-8", newline="") as out:
    w = csv.DictWriter(out, fieldnames=VKEEP)
    w.writeheader()
    for r in csv.DictReader(io.TextIOWrapper(f, encoding="latin-1", newline="")):
        if r["activity_nr"].strip() in ids:
            hit += 1
            w.writerow({k: r[k] for k in VKEEP})
print(f"pelanggaran sektor migas: {hit:,}", flush=True)
