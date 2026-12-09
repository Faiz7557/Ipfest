# Daftar n-gram dengan bobot terbesar untuk amputasi pada narasi "potong_akibat" (data latih 2015-2022).
# Tujuan: memastikan model memakai uraian situasi, bukan sisa kata akibat.
# Pemakaian: python -I k1_05_fitur_teratas.py <sir_213111_213112.csv>
import csv, re, sys
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
sys.stdout.reconfigure(encoding="utf-8")
src = sys.argv[1]
MASK = re.compile(r"\b(amputat\w*|sever(ed|ing)?|fractur\w*|broke|broken|lacerat\w*|hospitali[sz]\w*|admitted|"
                  r"surger\w*|stitch\w*|dislocat\w*|burn(s|ed)?|heat (exhaustion|stroke|illness|cramps|rash)|"
                  r"dehydrat\w*|kidney|crush(ed|ing)?|degloved?|fingertips?|tip of)\b", re.I)
CUT = re.compile(r"\b(result(s|ed|ing)? in|caus(e|ed|ing)|sustain\w*|suffer\w*|injur\w*|was (hospitali[sz]ed|transported|taken|admitted|treated)|"
                 r"(which|that) (led|resulted)|amputat\w*|fractur\w*|lacerat\w*)\b", re.I)
rows = [r for r in csv.DictReader(open(src, encoding="utf-8", newline="")) if int(r["EventDate"].split("/")[-1]) <= 2022]
def pre(t):
    m = CUT.search(t)
    return MASK.sub(" [MASK] ", t[:m.start()] if m else t)
X = [pre(r["Final Narrative"]) for r in rows]
y = np.array([float(r["Amputation"] or 0) > 0 for r in rows]).astype(int)
v = TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)
m = LogisticRegression(max_iter=3000, class_weight="balanced").fit(v.fit_transform(X), y)
names = np.array(v.get_feature_names_out()); w = m.coef_[0]
print("amputasi +:", ", ".join(names[np.argsort(-w)[:25]]))
print("amputasi -:", ", ".join(names[np.argsort(w)[:15]]))
