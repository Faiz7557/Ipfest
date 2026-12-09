# Modul rekomendasi barrier untuk "SIF Triage" (K1), diuji dengan verifier objektif.
#  A. Retrieval: narasi SIR -> 1.171 sitasi General Duty Clause (GDC) sektor migas. Verifier: sitasi milik
#     inspeksi kejadian yang sama harus berperingkat tinggi. Varian "bahaya saja" membuang klausa lokasi/nama
#     dan angka, untuk menguji apakah kecocokan datang dari isi bahaya, bukan identitas tempat.
#  B. Rekomendasi keluarga barrier (top-3) untuk SIR yang tersambung ke pelanggaran, dibanding baseline prior sektor.
#  C. Pustaka abatement: pecah teks GDC menjadi bahaya / kejadian / abatement + tag kelas bahaya.
# Pemakaian: python -I k1_10_rekomendasi.py <data_dir> <out_dir>
import collections
import csv
import os
import re
import sys

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics.pairwise import cosine_similarity

data, outdir = sys.argv[1], sys.argv[2]
sys.stdout.reconfigure(encoding="utf-8")
rng = np.random.default_rng(42)
here = os.path.dirname(os.path.abspath(__file__))
# Ambil tabel FAM + fungsi family() dari k1_08 tanpa menjalankan bagian analisisnya.
src8 = open(os.path.join(here, "k1_08_barrier.py"), encoding="utf-8").read().split("insp = {r")[0]
ns = {}
exec(src8.replace("insp_p, viol_p, sir_p, outdir = sys.argv[1:5]", ""), ns)
family = ns["family"]

rd = lambda n: list(csv.DictReader(open(os.path.join(data, n), encoding="utf-8", newline="")))
sir = {r["ID"]: r for r in rd("sir_213111_213112.csv")}
link = rd("sir_x_pelanggaran.csv")
gdc = rd("gdc_migas.csv")

# ---------- C. Parsing GDC ----------
BOIL = re.compile(r"^.*?in that\s+", re.I | re.S)
ABAT = re.compile(r"(ABATEMENT NOTE|feasible (and acceptable )?(means|method)|among other methods|abatement method)", re.I)
INST = re.compile(r"(?:\s|^)(?:a\)|\(a\)|a\.)\s", re.I)


def split_gdc(t):
    body = BOIL.sub("", t, count=1)
    m = ABAT.search(body)
    abat = body[m.start():] if m else ""
    pre_ = body[:m.start()] if m else body
    i = INST.search(pre_)
    hazard, inst = (pre_[:i.start()], pre_[i.start():]) if i else (pre_, "")
    return hazard.strip(" :;"), inst.strip(), abat.strip()


HZ = [("struck-by / tertimpa", r"struck|falling object|dropped|swing|whip"),
      ("terjepit / caught", r"caught|pinch|crush|rotating|entangle|cathead|winch|drum"),
      ("jatuh", r"\bfall|derrick|monkey board|fall protection"),
      ("kebakaran / ledakan", r"fire|explos|ignit|flash|flammable"),
      ("H2S / gas beracun", r"h2s|hydrogen sulfide|toxic|atmospher"),
      ("tekanan / pelepasan energi", r"pressur|psi|line failure|hose|blow|release"),
      ("kendaraan / alat angkut", r"vehicle|truck|forklift|crane|load")]
lib = []
for r in gdc:
    hz, inst, ab = split_gdc(r["teks"])
    tags = [k for k, p in HZ if re.search(p, hz + " " + inst, re.I)]
    lib.append({**r, "bahaya": hz, "kejadian": inst, "abatement": ab, "kelas_bahaya": "; ".join(tags),
                "rujuk_api_rp54": bool(re.search(r"RP\s*54", r["teks"], re.I))})
with open(os.path.join(outdir, "pustaka_abatement.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["activity_nr", "citation_id", "open_date", "insp_type", "kelas_bahaya",
                                       "rujuk_api_rp54", "bahaya", "abatement"])
    w.writeheader()
    for x in lib:
        w.writerow({k: x[k] for k in w.fieldnames})
ab_n = sum(bool(x["abatement"]) for x in lib)
print(f"[C] pustaka: {len(lib)} sitasi | punya bagian abatement {ab_n} ({ab_n/len(lib):.0%}) | rujuk API RP 54 "
      f"{sum(x['rujuk_api_rp54'] for x in lib)} | tanpa tag kelas bahaya {sum(not x['kelas_bahaya'] for x in lib)}")
tagc = collections.Counter(t for x in lib for t in x["kelas_bahaya"].split("; ") if t)
print("    kelas bahaya:", tagc.most_common())

# ---------- A. Retrieval ----------
DIG = re.compile(r"\d+")
by_act = collections.defaultdict(list)
for i, x in enumerate(lib):
    by_act[x["activity_nr"]].append(i)
qs = [(l, sir[l["sir_id"]]) for l in link if l["activity_nr"] in by_act]


def ranks(doc_texts, q_texts):
    v = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True, stop_words="english")
    S = cosine_similarity(v.fit(doc_texts).transform(q_texts), v.transform(doc_texts))
    out = []
    for (l, _), s in zip(qs, S):
        pos = {int(j): k + 1 for k, j in enumerate(np.argsort(-s))}
        out.append(min(pos[j] for j in by_act[l["activity_nr"]]))
    return np.array(out)


N = len(lib)
k_per = np.array([len(by_act[l["activity_nr"]]) for l, _ in qs])
for name, docs, qtxt in [
        ("teks penuh", [x["teks"] for x in lib], [s["Final Narrative"] for _, s in qs]),
        ("bahaya + abatement saja (tanpa lokasi/angka)", [DIG.sub(" ", x["bahaya"] + " " + x["abatement"]) for x in lib],
         [DIG.sub(" ", s["Final Narrative"]) for _, s in qs])]:
    rk = ranks(docs, qtxt)
    print(f"[A] {name}: n={len(rk)} | peringkat {sorted(rk.tolist())} | median {int(np.median(rk))} dari {N} | "
          f"MRR {np.mean(1/rk):.3f} | hit@10 {np.mean(rk<=10):.2f} | hit@50 {np.mean(rk<=50):.2f}")
print(f"    acak: hit@10 ~{np.mean(10*k_per/N):.3f} | hit@50 ~{np.mean(50*k_per/N):.3f} | median ~{N//2}")

# ---------- B. Rekomendasi keluarga barrier ----------
NONCAUSAL = {"Pencatatan & pelaporan", "Standar state-plan (tak dipetakan)", "Lainnya", "P3K, sanitasi, kebisingan"}
lab, Y = [], []
for l in link:
    y = {f for f in l["keluarga_barrier"].split("; ") if f and f not in NONCAUSAL}
    if y:
        lab.append(l)
        Y.append(y)
prof = rd("profil_barrier_sektor.csv")
prior = [p["keluarga_barrier"] for p in sorted(prof, key=lambda p: -int(p["n_serius_kecelakaan_2007_2016"]))
         if p["keluarga_barrier"] not in NONCAUSAL][:3]
RULE = {"contact": ["Pelindung mesin / titik jepit", "Pengangkatan & alat angkut", "Isolasi energi (LOTO)"],
        "fall": ["Bekerja di ketinggian / permukaan kerja", "APD", "General Duty Clause 5(a)(1)"],
        "fire_explosion": ["Pekerjaan panas / las", "Kebakaran & cairan mudah terbakar", "Bahan kimia, H2S, pernapasan, PSM"],
        "exposure": ["Bahan kimia, H2S, pernapasan, PSM", "APD", "Kelistrikan"],
        "transport": ["Pengangkatan & alat angkut", "General Duty Clause 5(a)(1)", "APD"],
        "overexertion": ["Pengangkatan & alat angkut", "APD", "General Duty Clause 5(a)(1)"],
        "other": prior}  # aturan ditetapkan dari makna standar, sebelum melihat hasil evaluasi

# Sama dengan k1_04 (varian potong_akibat): buang klausa akibat lalu masking kata hasil.
MASK = re.compile(r"\b(amputat\w*|sever(ed|ing)?|fractur\w*|broke|broken|lacerat\w*|hospitali[sz]\w*|admitted|"
                  r"surger\w*|stitch\w*|dislocat\w*|burn(s|ed)?|heat (exhaustion|stroke|illness|cramps|rash)|"
                  r"dehydrat\w*|kidney|crush(ed|ing)?|degloved?|fingertips?|tip of)\b", re.I)
CUT = re.compile(r"\b(result(s|ed|ing)? in|caus(e|ed|ing)|sustain\w*|suffer\w*|injur\w*|was (hospitali[sz]ed|transported|taken|admitted|treated)|"
                 r"(which|that) (led|resulted)|amputat\w*|fractur\w*|lacerat\w*)\b", re.I)


def pre(t):
    m = CUT.search(t)
    return MASK.sub(" [MASK] ", t[:m.start()] if m else t)


# Kategori prediksi K1, dilatih pada SIR yang TIDAK termasuk laporan tersambung.
CAT = {"2": "transport", "3": "fire_explosion", "4": "fall", "5": "exposure", "6": "contact", "7": "overexertion"}
ids_link = {l["sir_id"] for l in link}
train = [s for k, s in sir.items() if k not in ids_link]
vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
clf = LogisticRegression(max_iter=3000, class_weight="balanced").fit(
    vec.fit_transform([pre(s["Final Narrative"]) for s in train]), [CAT.get(s["Event"].strip()[:1], "other") for s in train])
pred_cat = clf.predict(vec.transform([pre(sir[l["sir_id"]]["Final Narrative"]) for l in lab]))
true_cat = [l["kategori"] for l in lab]
print(f"[B] n={len(lab)} SIR dengan keluarga barrier relevan | akurasi kategori K1 pada mereka "
      f"{np.mean(pred_cat == np.array(true_cat)):.2f} | prior sektor top-3: {prior}")

# kNN leave-one-out antar narasi tersambung.
X = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True, stop_words="english").fit_transform(
    [pre(sir[l["sir_id"]]["Final Narrative"]) for l in lab])
Sim = cosine_similarity(X)
np.fill_diagonal(Sim, -1)


def knn_top3(i, k=5):
    sc = collections.Counter()
    for j in np.argsort(-Sim[i])[:k]:
        for f in Y[j]:
            sc[f] += Sim[i, j]
    return list(dict.fromkeys([f for f, _ in sc.most_common()] + prior))[:3]


preds = {"prior sektor": [prior] * len(lab),
         "aturan x kategori benar (batas atas)": [RULE[c] for c in true_cat],
         "aturan x kategori prediksi K1": [RULE[c] for c in pred_cat],
         "kNN narasi (LOO, k=5)": [knn_top3(i) for i in range(len(lab))]}
base_h = np.array([float(bool(set(p) & y)) for p, y in zip(preds["prior sektor"], Y)])
for name, P in preds.items():
    h = np.array([float(bool(set(p) & y)) for p, y in zip(P, Y)])
    rc = np.array([len(set(p) & y) / len(y) for p, y in zip(P, Y)])
    d = [np.mean(h[s] - base_h[s]) for s in (rng.choice(len(h), len(h)) for _ in range(2000))]
    print(f"    {name:38s} hit@3 {h.mean():.2f} | recall@3 {rc.mean():.2f} | selisih hit@3 vs prior "
          f"{h.mean()-base_h.mean():+.2f} [IK95 {np.percentile(d, 2.5):+.2f}; {np.percentile(d, 97.5):+.2f}]")
print("    keluarga barrier pada label:", collections.Counter(f for y in Y for f in y).most_common())
print("    kategori benar:", collections.Counter(true_cat).most_common())

# ---------- Contoh keluaran produk (laporan 2024-2025, di luar evaluasi) ----------
V2 = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True, stop_words="english")
D2 = V2.fit_transform([DIG.sub(" ", x["bahaya"] + " " + x["abatement"]) for x in lib])
demo = [s for s in sir.values() if s["EventDate"].endswith(("2024", "2025")) and s["Event"].strip()[:2] in ("62", "64", "31", "32")][:3]
with open(os.path.join(outdir, "contoh_rekomendasi.txt"), "w", encoding="utf-8") as fh:
    for s in demo:
        c = clf.predict(vec.transform([pre(s["Final Narrative"])]))[0]
        sims = cosine_similarity(V2.transform([DIG.sub(" ", pre(s["Final Narrative"]))]), D2)[0]
        fh.write(f"=== SIR {s['ID']} ({s['EventDate']}), narasi dipotong: {pre(s['Final Narrative'])[:300]}\n")
        fh.write(f"Kategori prediksi: {c} | barrier prioritas (aturan): {RULE[c]}\n")
        for j in np.argsort(-sims)[:3]:
            x = lib[j]
            fh.write(f"  - [{sims[j]:.2f}] {x['open_date']} | bahaya: {x['bahaya'][:200]} | abatement: {x['abatement'][:260]}\n")
        fh.write("\n")
print("ditulis: pustaka_abatement.csv, contoh_rekomendasi.txt")
