# Ambil cuaca harian (Open-Meteo historical archive, ERA5) untuk jendela tanggal insiden +-6 hari.
# Jendela 13 hari dihitung 1 panggilan oleh Open-Meteo (>14 hari dihitung lebih), supaya muat di batas 5.000/jam.
# Bisa dilanjutkan: baris yang sudah ada di cache dilewati.
# Pemakaian: python -I k1_02_ambil_cuaca.py <sir_213111_213112.csv> <cache.jsonl>
import csv
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed

src, cache = sys.argv[1], sys.argv[2]
URL = ("https://archive-api.open-meteo.com/v1/archive?latitude={lat}&longitude={lon}"
       "&start_date={a}&end_date={b}&timezone=auto"
       "&daily=temperature_2m_max,temperature_2m_min,apparent_temperature_max,precipitation_sum")
done = set()
if os.path.exists(cache):
    done = {json.loads(line)["ID"] for line in open(cache, encoding="utf-8")}
rows = [r for r in csv.DictReader(open(src, encoding="utf-8", newline="")) if r["Latitude"].strip()]
todo = [r for r in rows if r["ID"] not in done]
print(f"total {len(rows)}, sudah {len(done)}, sisa {len(todo)}", flush=True)

def fetch(r):
    m, d, y = r["EventDate"].split("/")
    t = dt.date(int(y), int(m), int(d))
    url = URL.format(lat=r["Latitude"], lon=r["Longitude"],
                     a=t - dt.timedelta(days=6), b=t + dt.timedelta(days=6))
    for attempt in range(6):
        try:
            with urllib.request.urlopen(url, timeout=60) as resp:
                data = json.load(resp)
            if "daily" in data:
                return {"ID": r["ID"], "event_date": t.isoformat(), "daily": data["daily"]}
            return None
        except urllib.error.HTTPError as e:
            if e.code == 429:  # batas laju: tunggu lalu coba lagi
                time.sleep(60)
                continue
            print("HTTP", e.code, r["ID"], flush=True)
            return None
        except (urllib.error.URLError, TimeoutError):
            time.sleep(10)
    return None


# ponytail: 6 worker paralel, jauh di bawah batas 600 panggilan/menit Open-Meteo gratis.
with open(cache, "a", encoding="utf-8") as out, ThreadPoolExecutor(max_workers=6) as pool:
    for i, fut in enumerate(as_completed([pool.submit(fetch, r) for r in todo]), 1):
        rec = fut.result()
        if rec:
            out.write(json.dumps(rec) + "\n")
            out.flush()
        if i % 200 == 0:
            print(f"{i}/{len(todo)}", flush=True)
print("selesai", flush=True)
