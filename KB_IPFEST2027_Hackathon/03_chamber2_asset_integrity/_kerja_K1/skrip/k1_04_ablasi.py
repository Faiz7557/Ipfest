# Ablasi K1: narasi saja vs narasi + bulan vs narasi + bulan + cuaca, split waktu (latih 2015-2022, uji 2023-2025).
# Tugas A: amputasi (proksi SIF). Tugas B: kategori kejadian OIICS digit pertama.
# Hiperparameter tetap (tidak di-tuning) supaya data uji tidak bocor ke pemilihan model.
# Pemakaian: python -I k1_04_ablasi.py <sir_213111_213112.csv> <fitur_cuaca.csv> <out_hasil.json>
import csv
import json
import re
import sys

import numpy as np
from scipy.sparse import csr_matrix, hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, f1_score, roc_auc_score
from sklearn.preprocessing import OneHotEncoder, StandardScaler

src, fitur, out = sys.argv[1], sys.argv[2], sys.argv[3]
sys.stdout.reconfigure(encoding="utf-8")
rng = np.random.default_rng(42)

wx = {r["ID"]: r for r in csv.DictReader(open(fitur, encoding="utf-8", newline=""))}
rows = [r for r in csv.DictReader(open(src, encoding="utf-8", newline="")) if r["ID"] in wx]
year = np.array([int(r["EventDate"].split("/")[-1]) for r in rows])
month = np.array([[int(r["EventDate"].split("/")[0])] for r in rows])
WCOLS = ["tmax", "tmin", "atmax", "precip", "tmax_anom"]
W = np.array([[float(wx[r["ID"]][c]) for c in WCOLS] for r in rows])
y_amp = np.array([float(r["Amputation"] or 0) > 0 for r in rows]).astype(int)
CAT = {"2": "transport", "3": "fire_explosion", "4": "fall", "5": "exposure", "6": "contact", "7": "overexertion"}
y_cat = np.array([CAT.get(r["Event"].strip()[:1], "other") for r in rows])

# Kata hasil/nature cedera dimasking: model harus menilai situasi, bukan membaca akibatnya.
MASK = re.compile(r"\b(amputat\w*|sever(ed|ing)?|fractur\w*|broke|broken|lacerat\w*|hospitali[sz]\w*|admitted|"
                  r"surger\w*|stitch\w*|dislocat\w*|burn(s|ed)?|heat (exhaustion|stroke|illness|cramps|rash)|"
                  r"dehydrat\w*|kidney|crush(ed|ing)?|degloved?|fingertips?|tip of)\b", re.I)
raw = [r["Final Narrative"] for r in rows]
masked = [MASK.sub(" [MASK] ", t) for t in raw]
# Uji paling ketat: buang klausa akibat (mulai dari isyarat hasil pertama), lalu masking.
# Yang tersisa hanya uraian situasi sebelum cedera.
CUT = re.compile(r"\b(result(s|ed|ing)? in|caus(e|ed|ing)|sustain\w*|suffer\w*|injur\w*|was (hospitali[sz]ed|transported|taken|admitted|treated)|"
                 r"(which|that) (led|resulted)|amputat\w*|fractur\w*|lacerat\w*)\b", re.I)
pre = []
for t in raw:
    m = CUT.search(t)
    pre.append(MASK.sub(" [MASK] ", t[:m.start()] if m else t))
keep = np.array([len(a.split()) / max(1, len(b.split())) for a, b in zip(pre, raw)])
print(f"potong_akibat: median porsi kata tersisa {np.median(keep):.0%}; narasi tanpa isyarat akibat "
      f"{sum(CUT.search(t) is None for t in raw)}")

tr, te = year <= 2022, year >= 2023
print(f"n={len(rows)} | latih {tr.sum()} (2015-2022) | uji {te.sum()} (2023-2025) | "
      f"amputasi latih {y_amp[tr].mean():.1%}, uji {y_amp[te].mean():.1%}")
print("kategori uji:", {k: int((y_cat[te] == k).sum()) for k in sorted(set(y_cat))})


def design(texts, use_month, use_weather):
    vec = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
    Xtr = [vec.fit_transform([t for t, m in zip(texts, tr) if m])]
    Xte = [vec.transform([t for t, m in zip(texts, te) if m])]
    if use_month:
        oh = OneHotEncoder(handle_unknown="ignore").fit(month[tr])
        Xtr.append(oh.transform(month[tr]))
        Xte.append(oh.transform(month[te]))
    if use_weather:
        sc = StandardScaler().fit(W[tr])
        Xtr.append(csr_matrix(sc.transform(W[tr])))
        Xte.append(csr_matrix(sc.transform(W[te])))
    return hstack(Xtr).tocsr(), hstack(Xte).tocsr()


def ctx_only():
    oh = OneHotEncoder(handle_unknown="ignore").fit(month[tr])
    sc = StandardScaler().fit(W[tr])
    return (hstack([oh.transform(month[tr]), csr_matrix(sc.transform(W[tr]))]).tocsr(),
            hstack([oh.transform(month[te]), csr_matrix(sc.transform(W[te]))]).tocsr())


def recall_at(y, s, frac=0.10):
    k = max(1, int(round(frac * len(y))))
    return y[np.argsort(-s)[:k]].sum() / max(1, y.sum())


# Baseline kata kunci, daftar ditetapkan sebelum melihat data uji.
KW_AMP = re.compile(r"\b(finger\w*|hand\w*|pinch\w*|caught|between|chain\w*|rotat\w*|gear\w*|tongs?|pulley|sheave|door|"
                    r"spinning|cathead|kelly)\b", re.I)
KW_CAT = [("transport", r"\b(truck|vehicle|drove|driving|rollover|rolled over|collision|forklift)\b"),
          ("fire_explosion", r"\b(fire|flash\w*|explo\w*|ignit\w*|flame\w*)\b"),
          ("fall", r"\b(fell|fall\w*|slipped|tripped|ladder|stairs)\b"),
          ("exposure", r"\b(heat|chemical|h2s|exposed|electric\w*|shock|hot)\b"),
          ("overexertion", r"\b(lift(ed|ing)?|strain\w*|pull(ed|ing)? a muscle)\b"),
          ("contact", r"\b(caught|struck|pinch\w*|hit|between)\b")]


def kw_cat(t):
    for lab, pat in KW_CAT:
        if re.search(pat, t, re.I):
            return lab
    return "contact"


def boot(metric, y, a, b, n=1000):
    """Selisih metrik (b - a) dengan bootstrap berpasangan pada data uji, IK 95%."""
    idx = np.arange(len(y))
    d = []
    for _ in range(n):
        s = rng.choice(idx, len(idx), replace=True)
        try:
            d.append(metric(y[s], b[s]) - metric(y[s], a[s]))
        except ValueError:
            continue
    return float(np.mean(d)), float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))


macro = lambda y, p: f1_score(y, p, average="macro")
res = {"n": len(rows), "n_train": int(tr.sum()), "n_test": int(te.sum())}
yA, yC = y_amp[te], y_cat[te]

for tag, texts in [("tanpa_masking", raw), ("masking", masked), ("potong_akibat", pre)]:
    print(f"\n===== Narasi {tag} =====")
    sA, pC = {}, {}
    sA["kata_kunci"] = np.array([len(KW_AMP.findall(t)) for t, m in zip(texts, te) if m], float)
    pC["kata_kunci"] = np.array([kw_cat(t) for t, m in zip(texts, te) if m])
    for name, um, uw in [("teks", 0, 0), ("teks+bulan", 1, 0), ("teks+bulan+cuaca", 1, 1)]:
        Xtr, Xte = design(texts, um, uw)
        a = LogisticRegression(max_iter=3000, class_weight="balanced", C=1.0).fit(Xtr, y_amp[tr])
        sA[name] = a.predict_proba(Xte)[:, 1]
        c = LogisticRegression(max_iter=3000, class_weight="balanced", C=1.0).fit(Xtr, y_cat[tr])
        pC[name] = c.predict(Xte)
    if tag == "potong_akibat":
        Xtr, Xte = ctx_only()
        a = LogisticRegression(max_iter=3000, class_weight="balanced").fit(Xtr, y_amp[tr])
        sA["bulan+cuaca saja"] = a.predict_proba(Xte)[:, 1]
        c = LogisticRegression(max_iter=3000, class_weight="balanced").fit(Xtr, y_cat[tr])
        pC["bulan+cuaca saja"] = c.predict(Xte)
    r = res[tag] = {"amputasi": {}, "kategori": {}}
    print(f"{'model':20s} | PR-AUC amp | ROC-AUC | recall@10% | macro-F1 kat | F1 exposure")
    for k in sA:
        r["amputasi"][k] = {"pr_auc": average_precision_score(yA, sA[k]), "roc_auc": roc_auc_score(yA, sA[k]),
                            "recall_top10": recall_at(yA, sA[k])}
        fexp = f1_score(yC == "exposure", pC[k] == "exposure")
        r["kategori"][k] = {"macro_f1": macro(yC, pC[k]), "f1_exposure": fexp}
        print(f"{k:20s} | {r['amputasi'][k]['pr_auc']:.3f}      | {r['amputasi'][k]['roc_auc']:.3f}   | "
              f"{r['amputasi'][k]['recall_top10']:.3f}      | {r['kategori'][k]['macro_f1']:.3f}        | {fexp:.3f}")
    comps = [("teks", "kata_kunci"), ("teks+bulan+cuaca", "teks"), ("teks+bulan+cuaca", "teks+bulan")]
    r["bootstrap"] = {}
    for b_, a_ in comps:
        da = boot(average_precision_score, yA, sA[a_], sA[b_])
        dc = boot(macro, yC, pC[a_], pC[b_])
        de = boot(lambda y, p: f1_score(y == "exposure", p == "exposure"), yC, pC[a_], pC[b_])
        r["bootstrap"][f"{b_} - {a_}"] = {"pr_auc_amp": da, "macro_f1": dc, "f1_exposure": de}
        print(f"  {b_} - {a_}: dPR-AUC {da[0]:+.3f} [{da[1]:+.3f}, {da[2]:+.3f}] | "
              f"dMacroF1 {dc[0]:+.3f} [{dc[1]:+.3f}, {dc[2]:+.3f}] | dF1exp {de[0]:+.3f} [{de[1]:+.3f}, {de[2]:+.3f}]")

json.dump(res, open(out, "w", encoding="utf-8"), indent=1)
print("\nhasil ditulis:", out)
