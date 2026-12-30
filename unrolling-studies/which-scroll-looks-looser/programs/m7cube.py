"""Label-free sheet-continuity / bridging metric from the organisers' public m7 surface prediction (L0, th 0.2, blosc 192^3 chunks).
For a cube already sampled by pilot.py (same z0,y0,x0, 128x384x384): fetch m7, binarise (>0), 3-D connected components (26-conn).
- comp_span: share of surface voxels in components that touch two opposite faces of the cube in y or x (long continuous sheets)
- bridge share: on the ridge points of the CT metric (cube *_P.npy: z,y,x,ny,nx,...), walk along the normal +-40 vox; take consecutive m7 crossings;
  a pair of consecutive crossings that belong to the SAME 3-D component = bridged (the two sheets are fused in m7 within the cube, or a fold).
- m7_vs_ct: m7 crossings per mm along the normal vs CT counter peaks per mm (does m7 see as many sheets as the CT ridges?)
"""
import sys, os, json, numpy as np, urllib.request, time
from numcodecs import Blosc
from scipy import ndimage as ndi
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__)); import zf
B = zf.B; CH = 192; codec = Blosc()
M7 = {}
def m7path(scroll, vol_long):
    vid = vol_long.split('/')[-1].split('-')[0]
    return f"{scroll}/representations/predictions/surfaces/{vid}-surface-PLACE-surface-m7-L0-th0.2.zarr"
def block(path, z0, z1, y0, y1, x0, x1):
    out = np.zeros((z1 - z0, y1 - y0, x1 - x0), np.uint8)
    keys = [(a, b, c) for a in range(z0 // CH, (z1 - 1) // CH + 1) for b in range(y0 // CH, (y1 - 1) // CH + 1) for c in range(x0 // CH, (x1 - 1) // CH + 1)]
    def job(k):
        a, b, c = k; d = zf._get(f'{B}/{path}/0/{a}/{b}/{c}')
        if d is None: return 0
        A = np.frombuffer(Blosc().decode(d), np.uint8).reshape(CH, CH, CH)
        za, zb = max(z0, a*CH), min(z1, a*CH+CH); ya, yb = max(y0, b*CH), min(y1, b*CH+CH); xa, xb = max(x0, c*CH), min(x1, c*CH+CH)
        out[za-z0:zb-z0, ya-y0:yb-y0, xa-x0:xb-x0] = A[za-a*CH:zb-a*CH, ya-b*CH:yb-b*CH, xa-c*CH:xb-c*CH]; return len(d)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(6) as ex: n = sum(ex.map(job, keys))
    zf._log(n); return out
V = dict(json.load(open('DATA/vols.json')), **json.load(open('DATA/vols_ref.json')), **json.load(open('DATA/vols_cal.json')), **json.load(open('DATA/vols_cal2.json')))
def run(r):
    s = r['scroll']; base = f"DISK/scout/cubes/{s}_z{r['z0']}_y{r['y0']}_x{r['x0']}"
    fn = base + '_m7.npy'
    if os.path.exists(fn): m = np.load(fn)
    else: m = block(m7path(s, V[s]), r['z0'], r['z0'] + 128, r['y0'], r['y0'] + 384, r['x0'], r['x0'] + 384); np.save(fn, m)
    out = dict(scroll=s, zf=r['zf'], depth=r['depth'], z0=r['z0'], y0=r['y0'], x0=r['x0'], m7_frac=float((m > 0).mean()))
    if not os.path.exists(base + '_P.npy') or (m > 0).mean() < 1e-4: out['skip'] = 'no P or empty m7'; return out
    mb = m > 0; lab, n = ndi.label(mb, structure=np.ones((3, 3, 3))); sz = np.bincount(lab.ravel())
    spans = set()
    for ax in (1, 2):
        lo = np.unique(np.take(lab, 0, axis=ax)); hi = np.unique(np.take(lab, -1, axis=ax)); spans |= (set(lo) & set(hi)) - {0}
    out.update(n_comp=int(n), comp_span=float(sz[list(spans)].sum() / max(sz[1:].sum(), 1)) if spans else 0.0,
               largest_comp=float(sz[1:].max() / max(sz[1:].sum(), 1)) if n else 0.0)
    P = np.load(base + '_P.npy'); rng = np.random.default_rng(0); P = P[rng.permutation(len(P))[:3000]]
    ss = np.arange(-40, 40.5, 0.5); br = []; nm = []; nc = []; lbr = []
    for p in P:
        z, y, x, ny, nx = int(p[0]), p[1], p[2], p[3], p[4]
        Y = np.clip(np.round(y + ss * ny).astype(int), 0, 383); X = np.clip(np.round(x + ss * nx).astype(int), 0, 383)
        L = lab[z, Y, X]; on = L > 0
        # crossings = runs of on
        starts = np.where(on & ~np.r_[False, on[:-1]])[0]
        labs = [np.bincount(L[s0:s0 + 6][L[s0:s0 + 6] > 0]).argmax() for s0 in starts]
        nm.append(len(starts) / (80 * r['px'] / 1000)); nc.append(p[11] * 1000 / r['px'])
        for a, b in zip(labs[:-1], labs[1:]): br.append(a == b)
        # LOCAL bridge: are two consecutive crossings connected inside a box around them (+-12 px, this z-slice only, 8-conn)?
        pts = [(Y[s0 + 2] if s0 + 2 < len(Y) else Y[s0], X[s0 + 2] if s0 + 2 < len(X) else X[s0]) for s0 in starts]
        for (y1, x1), (y2, x2) in zip(pts[:-1], pts[1:]):
            ya, yb = max(min(y1, y2) - 12, 0), min(max(y1, y2) + 13, 384); xa, xb = max(min(x1, x2) - 12, 0), min(max(x1, x2) + 13, 384)
            ll, _ = ndi.label(mb[z, ya:yb, xa:xb], structure=np.ones((3, 3)))
            l1, l2 = ll[y1 - ya, x1 - xa], ll[y2 - ya, x2 - xa]
            if l1 and l2: lbr.append(l1 == l2)
    out.update(local_bridge=float(np.mean(lbr)) if lbr else None, n_lpairs=len(lbr), bridge_share=float(np.mean(br)) if br else None, n_pairs=len(br), m7_per_mm=float(np.median(nm)), ct_peaks_per_mm=float(np.median(nc)))
    return out
if __name__ == '__main__':
    R = [json.loads(l) for l in open(sys.argv[1])]; R = [r for r in R if 'n_ridge' in r]
    done = set()
    if os.path.exists(sys.argv[2]): done = {(j['scroll'], j['z0'], j['y0'], j['x0']) for j in map(json.loads, open(sys.argv[2]))}
    R = [r for r in R if (r['scroll'], r['z0'], r['y0'], r['x0']) not in done]
    with Pool(int(sys.argv[3])) as pool, open(sys.argv[2], 'a') as f:
        for o in pool.imap_unordered(run, R):
            f.write(json.dumps(o) + '\n'); f.flush(); print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in o.items()}), flush=True)
