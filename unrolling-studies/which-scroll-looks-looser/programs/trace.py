"""Tiny surface-trace pilot on the public m7 surface prediction (label-free).
In each cube (CT *.npy + m7 *_m7.npy), on 3 z-slices, seed 150 random m7 points; walk along the sheet tangent (normal from the CT structure tensor) in
1-px steps both ways, re-centring on the m7 run that contains the current point (normal-direction run, +-12 px).
Stop when: CONTACT = the run is > 1.8 x the seed run width + 2 px (the sheet fuses with a neighbour), GAP = no m7 within +-2 px of the centre
(hole / fold apex / prediction gap), EDGE = 8 px from the cube edge (censored).
Hazard per mm of traced sheet: contacts/mm and gaps/mm; mean free path = 1 / (contacts+gaps per mm).
"""
import sys, os, json, numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from multiprocessing import Pool
def run(r):
    base = f"DISK/scout/cubes/{r['scroll']}_z{r['z0']}_y{r['y0']}_x{r['x0']}"
    if not os.path.exists(base + '_m7.npy'): return dict(scroll=r['scroll'], skip='no m7')
    C = np.load(base + '.npy'); M = np.load(base + '_m7.npy') > 0; px = r['px']; rng = np.random.default_rng(r['z0'] + r['y0'] + r['x0'])
    stops = dict(contact=0, gap=0, edge=0); L = 0.0; paths = []
    for z in (32, 64, 96):
        sl = C[z - 1:z + 2].astype(np.float32).mean(0); m = M[z]
        gy = gaussian_filter(sl, 1.5, order=(1, 0)); gx = gaussian_filter(sl, 1.5, order=(0, 1))
        Jxx = gaussian_filter(gx * gx, 4); Jyy = gaussian_filter(gy * gy, 4); Jxy = gaussian_filter(gx * gy, 4); ang = 0.5 * np.arctan2(2 * Jxy, Jxx - Jyy)
        ys, xs = np.nonzero(m[20:-20, 20:-20])
        if len(ys) < 50: continue
        sel = rng.permutation(len(ys))[:150]
        s = np.arange(-12, 13)
        def run_at(y, x):
            a = ang[int(round(y)), int(round(x))]; ny, nx = np.sin(a), np.cos(a)
            v = map_coordinates(m.astype(np.uint8), [y + s * ny, x + s * nx], order=0, mode='constant') > 0
            if not v[12]:
                near = np.where(v[10:15])[0]
                if len(near) == 0: return None
                c = 10 + near[np.argmin(np.abs(near - 2))]
            else: c = 12
            a0 = c
            while a0 > 0 and v[a0 - 1]: a0 -= 1
            b0 = c
            while b0 < 24 and v[b0 + 1]: b0 += 1
            w = b0 - a0 + 1; mid = 0.5 * (a0 + b0) - 12
            return y + mid * ny, x + mid * nx, w, ny, nx, (a0 == 0 or b0 == 24)
        for i in sel:
            y0, x0 = ys[i] + 20.0, xs[i] + 20.0; st = run_at(y0, x0)
            if st is None: continue
            y0, x0, w0, ny0, nx0, _ = st; tot = 0.0
            for sg in (-1, 1):
                y, x, ny, nx = y0, x0, ny0, nx0; ty, tx = nx * sg, -ny * sg; n = 0; why = 'edge'
                while True:
                    y2, x2 = y + ty, x + tx
                    if not (8 <= y2 < m.shape[0] - 8 and 8 <= x2 < m.shape[1] - 8): why = 'edge'; break
                    st = run_at(y2, x2)
                    if st is None: why = 'gap'; break
                    y3, x3, w, ny2, nx2, clipped = st
                    if w > 1.8 * w0 + 2 or clipped: why = 'contact'; break
                    # keep tangent direction consistent
                    t2y, t2x = nx2, -ny2
                    if t2y * ty + t2x * tx < 0: t2y, t2x = -t2y, -t2x
                    y, x, ty, tx = y3, x3, t2y, t2x; n += 1
                    if n > 2000: break
                stops[why] += 1; tot += n
            L += tot; paths.append(tot)
    Lmm = L * px / 1000
    return dict(scroll=r['scroll'], zf=r['zf'], depth=r['depth'], z0=r['z0'], y0=r['y0'], x0=r['x0'], traced_mm=Lmm, n_seeds=len(paths), **stops,
                contacts_per_mm=stops['contact'] / max(Lmm, 1e-6), gaps_per_mm=stops['gap'] / max(Lmm, 1e-6),
                mfp_mm=Lmm / max(stops['contact'] + stops['gap'], 1), path_med_mm=float(np.median(paths)) * px / 1000 if paths else None)
if __name__ == '__main__':
    R = [json.loads(l) for l in open(sys.argv[1])]; R = [r for r in R if 'n_ridge' in r]
    with Pool(int(sys.argv[3])) as p, open(sys.argv[2], 'a') as f:
        for o in p.imap_unordered(run, R):
            f.write(json.dumps(o) + '\n'); f.flush(); print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in o.items()}), flush=True)
