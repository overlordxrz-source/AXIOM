"""Point 1: is `year` the first submission or the last update? arXiv numbers carry the first month (0905.0034, math/0309136). Also: categories that arXiv opened late but whose old papers carry them."""
import sqlite3, sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "SAMEWAY")); from ways import DB, group
c = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True); d = collections.Counter(); early = collections.defaultdict(collections.Counter); xo = collections.Counter(); xy = collections.Counter(); bad=0
for i, cats, y in c.execute("select id, cats, year from papers"):
    k = re.search(r"(?:^|/)(\d\d)\d\d", i)
    if not k: bad += 1; continue
    k = int(k[1]); k += 1900 if k > 80 else 2000
    d[y - k] += 1; early[cats.split()[0]][y] += 1
    if y <= 2015 < k: xo["year<=2015, number later"] += 1
    if k <= 2015 < y: xo["year>2015, number up to 2015"] += 1
    if y <= 2015: xy["early"] += 1; xy["early with a cross-listing in a category opened after 2015 (eess, econ.EM/GN/TH)"] += any(x.startswith("eess") or x in ("econ.EM","econ.GN","econ.TH") for x in cats.split())
print("no number", bad, "year minus number year:", d.most_common(12)); print(dict(xo), dict(xy))
for s, v in sorted(early.items()):
    e = sum(n for y, n in v.items() if y <= 2015); l = sum(v.values()) - e
    if s.startswith(("eess", "econ")) or (e >= 500 and l < 500) or (e < 500 and l >= 500 and group(s)): print(s, "early", e, "later", l)
