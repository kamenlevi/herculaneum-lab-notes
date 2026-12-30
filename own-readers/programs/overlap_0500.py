"""BIGCTX: physical-overlap groups of 0500P2 segments from their public 2.215um tifxyz meshes (x/y/z tif). Two segments are linked if >= 2 % of either's
valid mesh points lie within 20 vox (2.215 um vox = 44 um) of the other's points. Union-find -> groups (bootstrap units; DEV/TEST split by group).
Out: enum/GROUPS_0500P2.json."""
import json, os, io, urllib.request, urllib.parse, concurrent.futures as cf
import numpy as np, tifffile
from scipy.spatial import cKDTree
H = "https://vesuvius-challenge-open-data.s3.us-east-1.amazonaws.com/"; D = "DISK/bigctx/mesh0500"
M = json.load(open("enum/META_0500P2.json"))
def pts(s):
    base = M[s]["key"].rsplit("/", 1)[0]; arr = []
    for c in "xyz":
        p = f"{D}/{s}_{c}.tif"
        if not os.path.exists(p): open(p + ".part", "wb").write(urllib.request.urlopen(H + urllib.parse.quote(f"{base}/{c}.tif"), timeout=120).read()); os.replace(p + ".part", p)
        arr.append(tifffile.imread(p).astype(np.float32))
    x, y, z = arr; v = (z > 0) & (x > 0) & np.isfinite(z)
    P = np.stack([x[v], y[v], z[v]], 1)
    if len(P) > 40000: P = P[np.random.default_rng(1).choice(len(P), 40000, replace=False)]
    return s, P
with cf.ThreadPoolExecutor(8) as ex: P = dict(ex.map(pts, list(M)))
segs = sorted(P); T = {s: cKDTree(P[s]) for s in segs}; link = []
for i, a in enumerate(segs):
    for b in segs[i + 1:]:
        fa = float((T[b].query(P[a], distance_upper_bound=20)[0] < 20).mean()); fb = float((T[a].query(P[b], distance_upper_bound=20)[0] < 20).mean())
        if max(fa, fb) >= 0.02: link.append((a, b, round(fa, 3), round(fb, 3)))
par = {s: s for s in segs}
def f(s):
    while par[s] != s: par[s] = par[par[s]]; s = par[s]
    return s
for a, b, *_ in link: par[f(a)] = f(b)
G = {}
for s in segs: G.setdefault(f(s), []).append(s)
groups = sorted((sorted(v) for v in G.values()), key=lambda v: v[0])
json.dump(dict(rule="link if >= 2 % of either segment's points within 20 vox (2.215 um) of the other", n_points={s: len(P[s]) for s in segs}, links=link, groups=groups), open("enum/GROUPS_0500P2.json", "w"), indent=1)
print(len(segs), "segs;", len(link), "links;", len(groups), "groups; sizes", sorted((len(g) for g in groups), reverse=True))
