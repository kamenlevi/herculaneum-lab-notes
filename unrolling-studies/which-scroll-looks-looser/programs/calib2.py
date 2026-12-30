"""Site-level calibration on PHerc0814: is a coarse (9.362 um, 1.2 m) neighbour pair physically separated in the registered fine scan (2.399 um, 0.22 m; level 1 = 4.8 um)?
For ridge points in the central sub-box of each PCAL cube: coarse profile along the normal (+-14 vox) -> central peak and its neighbours; per neighbour pair the
coarse modulation m_c (as cubem: contact if m_c < 0.35). Fine check: sample the fine block along the segment between the two coarse peak positions (mapped by the
catalogue matrix, level 1), light gaussian (sigma 0.7 fine vox); FINE GAP = a run of >= 2 fine samples (>= 4.8 um) below the fine block's Otsu air threshold.
TRUE TOUCH = pair without a fine gap. Per cube: true-touch share, P(gap | coarse contact), P(gap | coarse non-contact).
"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); import cubem
from scipy.ndimage import gaussian_filter, gaussian_filter1d, map_coordinates
CAL = {'PHerc0814': ([[-3.8815049727214816, 0.2587919836756546, 0.049545471807488764, 22452.650773039368], [-0.26040907436995175, -3.88101050911149, -0.03947295041285019, 25579.441803464913], [0.047694625345966975, -0.04411188102944216, 3.8894775439206053, -814.6531411979252]], 'PHerc0814/volumes/PLACE-2.399um-0.2m-78keV-masked.zarr'),
       'PHerc0139': ([[-3.88593859874616, 0.14832881048986396, 0.04279398177959469, 24939.393510734033], [-0.1485513210134236, -3.8861163551916977, -0.01958910564391243, 27008.72217926478], [0.04201506780973989, -0.02120830057839629, 3.8887191331062585, -2558.9583022794795]], 'PHerc0139/volumes/PLACE-2.399um-0.2m-78keV-masked.zarr')}
import os as _os
_S = _os.environ.get('CALSCROLL', 'PHerc0814'); M = np.array(CAL[_S][0]); FINE = CAL[_S][1]
R = [json.loads(l) for l in open(sys.argv[1])]; R = [r for r in R if 'n_ridge' in r]
M7 = {(j['z0'], j['y0'], j['x0']): j for j in map(json.loads, open(sys.argv[2]))}; TR = {(j['z0'], j['y0'], j['x0']): j for j in map(json.loads, open(sys.argv[3]))}
out = []; rng = np.random.default_rng(1212)
for r in R:
    base = f"DISK/scout/cubes/{r['scroll']}_z{r['z0']}_y{r['y0']}_x{r['x0']}"
    if not os.path.exists(base + '_fineL1.npy'): continue
    C = np.load(base + '.npy').astype(np.float32); Fb = np.load(base + '_fineL1.npy').astype(np.float32); P = np.load(base + '_P.npy')
    z0, y0, x0 = r['z0'] + 32, r['y0'] + 96, r['x0'] + 96
    corners = np.array([[x, y, z, 1.0] for z in (z0, z0 + 64) for y in (y0, y0 + 192) for x in (x0, x0 + 192)]); lo = np.floor((corners @ M.T / 2.0).min(0)).astype(int)
    fm = Fb > 0; fth = cubem.otsu(Fb[fm]) if fm.mean() > 0.3 else None
    cm = C > 0; cair = float(np.percentile(C[cm], 5))
    if fth is None: continue
    Fs = gaussian_filter(Fb, 0.7)
    sel = P[(P[:, 0] >= 40) & (P[:, 0] < 88) & (P[:, 1] >= 112) & (P[:, 1] < 272) & (P[:, 2] >= 112) & (P[:, 2] < 272)]
    sel = sel[rng.permutation(len(sel))[:600]]
    rows = []; slc = {}
    for p in sel:
        z, y, x, ny, nx = int(p[0]), p[1], p[2], p[3], p[4]
        if z not in slc: slc[z] = C[z - 1:z + 2].mean(0)
        s = np.arange(-14, 14.01, 0.5); ty, tx = nx, -ny
        pr = sum(map_coordinates(slc[z], [y + s * ny + a * ty, x + s * nx + a * tx], order=1, mode='nearest') for a in (-1, 0, 1)) / 3
        sm = gaussian_filter1d(pr.astype(np.float64), 1.5); kk = cubem.counter(sm)
        if len(kk) < 2: continue
        j = np.argmin(np.abs(s[kk]))
        if abs(s[kk[j]]) > 3: continue
        for jj in (j - 1, j + 1):
            if not (0 <= jj < len(kk)): continue
            a, b = sorted((kk[j], kk[jj])); lowpk = min(sm[a], sm[b]); mc = (lowpk - sm[a:b + 1].min()) / max(lowpk - cair, 1e-3)
            # segment endpoints in absolute coarse (x, y, z), then fine level-1 index (z, y, x) relative to the block
            pa = np.array([x0 - 96 + x + s[a] * nx, y0 - 96 + y + s[a] * ny, r['z0'] + z, 1.0]); pb = np.array([x0 - 96 + x + s[b] * nx, y0 - 96 + y + s[b] * ny, r['z0'] + z, 1.0])
            fa = pa @ M.T / 2.0 - lo; fb = pb @ M.T / 2.0 - lo; L = np.linalg.norm(fb - fa); n = max(int(L * 2), 4); t = np.linspace(0, 1, n)
            q = fa[None] + t[:, None] * (fb - fa)[None]
            if (q < 1).any() or (q[:, 0] > Fb.shape[2] - 2).any() or (q[:, 1] > Fb.shape[1] - 2).any() or (q[:, 2] > Fb.shape[0] - 2).any(): continue
            v = map_coordinates(Fs, [q[:, 2], q[:, 1], q[:, 0]], order=1)
            dark = v < fth; run = 0; best = 0
            for d in dark:
                run = run + 1 if d else 0; best = max(best, run)
            gap = best >= 4  # 4 samples at 0.5 fine-vox step = 2 fine vox = 9.6 um? (step = L/n ~ 0.5 vox)
            rows.append((mc, gap, s[b] - s[a]))
    if not rows: continue
    A = np.array(rows, float); con = A[:, 0] < 0.35
    k = (r['z0'], r['y0'], r['x0']); m7 = M7.get(k, {}); tr = TR.get(k, {})
    o = dict(z0=r['z0'], y0=r['y0'], x0=r['x0'], depth=r['depth'], zf=r['zf'], n_pairs=len(A), coarse_contact=float(con.mean()), true_touch=float(1 - A[:, 1].mean()),
             p_gap_given_contact=float(A[con, 1].mean()) if con.any() else None, p_gap_given_noncontact=float(A[~con, 1].mean()) if (~con).any() else None,
             m7_bridge=m7.get('local_bridge'), m7_mfp=(tr['traced_mm'] / max(tr['contact'] + tr['gap'], 1)) if tr else None, air=r['air_frac'], fine_otsu=float(fth))
    out.append(o); print(json.dumps({kk_: (round(vv, 3) if isinstance(vv, float) else vv) for kk_, vv in o.items()}), flush=True)
def sp(a, b):
    a = np.array(a, float); b = np.array(b, float); ok = ~(np.isnan(a) | np.isnan(b)); a, b = a[ok], b[ok]
    ra = np.argsort(np.argsort(a)); rb = np.argsort(np.argsort(b)); return float(np.corrcoef(ra, rb)[0, 1]), int(ok.sum())
T = [o['true_touch'] for o in out]
summ = dict(n_cubes=len(out), pooled_p_gap_given_contact=float(np.nanmean([o['p_gap_given_contact'] for o in out if o['p_gap_given_contact'] is not None])),
            pooled_p_gap_given_noncontact=float(np.nanmean([o['p_gap_given_noncontact'] for o in out if o['p_gap_given_noncontact'] is not None])),
            spearman_true_touch_vs=dict(coarse_contact=sp(T, [o['coarse_contact'] for o in out]), m7_bridge=sp(T, [o['m7_bridge'] if o['m7_bridge'] is not None else np.nan for o in out]),
                                        m7_mfp=sp(T, [o['m7_mfp'] if o['m7_mfp'] is not None else np.nan for o in out]), air=sp(T, [o['air'] for o in out])))
print(json.dumps(summ, indent=1)); json.dump(dict(cubes=out, summary=summ), open(sys.argv[4], 'w'), indent=1)
