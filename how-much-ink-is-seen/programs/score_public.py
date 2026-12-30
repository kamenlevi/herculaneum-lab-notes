"""The scorer behind the numbers for letter-sized pieces of ink (ink_yardstick.py is the same measure in readable form).

truth.npy (0-255), pap.npy (papyrus) and the map. LEG70 = share of the pieces that count as seen; a piece is no real letter.
Per window: p = map (0-1) shifted into the truth frame by the model's FROZEN global shift (DY, DX; q[y,x] = p[y+DY, x+DX]),
Gaussian-smoothed sigma 1.5. Mask M = papyrus & 72-px inner margin & finite (& optional supervision mask sup.npy).
ink = truth >= 128 & M; blank = truth <= 64 & >= 8 px from truth >= 64 & M; tau = 95th percentile of p on blank (5 % FPR per window).
Metrics: area = P(p > tau | ink); AUC(ink vs blank); strokes = share of ink components (closing 3, >= 40 px) with >= 50 % of pixels > tau;
LEG70 = share of LETTER UNITS (letter-sized pieces of ink) whose STROKE pixels are >= 70 % detected:
  letter units = ink components (closing 3) cut by a 192-px grid (1.8 mm, ~ one Greek letter cell at 9.36 um), keeping units with >= 150 ink px and >= 20 stroke px;
  stroke pixels = the medial ridge of the unit's ink (pixels whose distance-to-background is a 3x3 local maximum);
  a stroke pixel is detected if p > tau within 2 px (5x5 max filter of the detection mask). Also LEG50 and LEG70_chance (detection mask rolled by (397, 211) px).
Optional secondary truth (if t24.npy exists): the same metrics against a 2.4 um teacher (t24 >= 128) inside the same mask -> key 'T24'."""
import sys, os, json, glob
import numpy as np, cv2
from scipy import ndimage as ndi
from multiprocessing import Pool
MAPF, DY, DX, OUTP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
ROOT = sys.argv[5] if len(sys.argv) > 5 else '.'
C, GRID = int(os.environ.get('MARGIN', 72)), 192   # MARGIN 40 only for 512^2 validation windows
def shift(p, dy, dx):
    q = np.full_like(p, np.nan); H, W = p.shape
    ys, yd = (slice(dy, H), slice(0, H - dy)) if dy >= 0 else (slice(0, H + dy), slice(-dy, H))
    xs, xd = (slice(dx, W), slice(0, W - dx)) if dx >= 0 else (slice(0, W + dx), slice(-dx, W))
    q[yd, xd] = p[ys, xs]; return q
def auc(a, b):
    a = a[np.isfinite(a)]; b = b[np.isfinite(b)]
    if len(a) < 50 or len(b) < 50: return None
    rs = np.random.default_rng(0); a = rs.choice(a, min(len(a), 200000), replace=False); b = rs.choice(b, min(len(b), 200000), replace=False)
    from scipy.stats import rankdata; r = rankdata(np.r_[a, b]); return float((r[:len(a)].sum() - len(a) * (len(a) + 1) / 2) / (len(a) * len(b)))
def metrics(A, t, M):
    ink = (t >= 128) & M; near = ndi.distance_transform_edt(~(t >= 64)) < 8; blank = (t <= 64) & ~near & M
    o = dict(n_ink=int(ink.sum()), n_blank=int(blank.sum()))
    if ink.sum() < 500 or blank.sum() < 5000: o['err'] = 'few'; return o
    tau = float(np.nanpercentile(A[blank], 95)); det = np.nan_to_num(A, nan=-1) > tau
    o.update(tau=tau, auc=auc(A[ink], A[blank]), area=float(det[ink].mean()), fpr=float(det[blank].mean()))
    lab, n = ndi.label(ndi.binary_closing(ink, iterations=3) & ink); sl = ndi.find_objects(lab); d = []
    for i, s in enumerate(sl, 1):
        m = lab[s] == i
        if m.sum() >= 40: d.append(float(det[s][m].mean() >= 0.5))
    o['strokes'] = float(np.mean(d)) if d else None; o['strokes_n'] = len(d)
    edt = ndi.distance_transform_edt(ink); ridge = ink & (edt >= ndi.maximum_filter(edt, 3)) & (edt >= 1)
    detd = ndi.maximum_filter(det, 5); detc = np.roll(detd, (397, 211), (0, 1))
    H, W = t.shape; cell = (np.arange(H)[:, None] // GRID) * 1000 + (np.arange(W)[None, :] // GRID)
    unit = np.where(lab > 0, lab.astype(np.int64) * 1000000 + cell, 0)
    u_ink = ndi.sum_labels(np.ones_like(unit), unit, None) if False else None
    ids, inv = np.unique(unit[ink], return_inverse=True); nink = np.bincount(inv)
    rid = unit[ridge]; rd = detd[ridge]; rc = detc[ridge]
    pos = np.searchsorted(ids, rid); ok = (pos < len(ids)) & (ids[np.clip(pos, 0, len(ids) - 1)] == rid); pos = pos[ok]
    nr = np.bincount(pos, minlength=len(ids)); nd = np.bincount(pos, weights=rd[ok].astype(float), minlength=len(ids)); ncc = np.bincount(pos, weights=rc[ok].astype(float), minlength=len(ids))
    keep = (ids > 0) & (nink >= 150) & (nr >= 20)
    if keep.sum():
        fr = nd[keep] / nr[keep]; fc = ncc[keep] / nr[keep]
        o.update(units=int(keep.sum()), LEG70=float((fr >= 0.7).mean()), LEG50=float((fr >= 0.5).mean()), LEG70_chance=float((fc >= 0.7).mean()), stroke_px_det=float(nd[keep].sum() / nr[keep].sum()))
    return o
def work(wd):
    o = dict(win=os.path.basename(wd)); j = json.load(open(f'{wd}/win.json')); o.update(sample=j['sample'], seg=j['seg'])
    try:
        mp = f'{wd}/{MAPF}'
        if not os.path.exists(mp): o['err'] = 'nomap'; return o
        p = cv2.imread(mp, cv2.IMREAD_UNCHANGED) if not mp.endswith('.npy') else np.load(mp)
        p = p.astype(np.float32); p = p[..., 0] if p.ndim == 3 else p; p /= 255.0 if p.max() > 1.5 else 1.0
        t = np.load(f'{wd}/truth.npy').astype(np.float32); pap = np.load(f'{wd}/pap.npy'); H, W = t.shape
        inner = np.zeros((H, W), bool); inner[C:H - C, C:W - C] = True
        A = shift(cv2.GaussianBlur(p, (0, 0), 1.5), DY, DX); M = pap & inner & np.isfinite(A)
        if os.path.exists(f'{wd}/sup.npy'): M &= np.load(f'{wd}/sup.npy')
        o.update(metrics(A, t, M))
        if os.path.exists(f'{wd}/t24.npy'): o['T24'] = metrics(A, np.load(f'{wd}/t24.npy').astype(np.float32), M)
        if os.path.exists(f'{wd}/lab.npy'): o['LAB'] = metrics(A, np.load(f'{wd}/lab.npy').astype(np.float32), M & np.load(f'{wd}/labsup.npy'))   # optional secondary truth (label maps)
    except Exception as e:
        import traceback; o['err'] = repr(e)[:300]; o['tb'] = traceback.format_exc()[-600:]
    return o
if __name__ == '__main__':
    W = sorted(d for d in glob.glob(f'{ROOT}/a8_*') if os.path.exists(f'{d}/win.json'))
    with Pool(int(os.environ.get('NP', 6))) as pl: R = pl.map(work, W, chunksize=1)
    json.dump(dict(map=MAPF, dy=DY, dx=DX, rows=R), open(OUTP, 'w'), indent=0); print('scored', len(R), 'err', sum('err' in r for r in R))
