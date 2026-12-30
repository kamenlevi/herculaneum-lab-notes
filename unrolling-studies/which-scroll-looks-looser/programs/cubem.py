"""Label-free cube metrics on one scan (no labels, no human reads). Adapted from an earlier program of ours (counter / width / split tracking).
metrics(cube uint8 (z,y,x), px_um) -> dict + per-point arrays.
- ridge points: grid every 6 px on 9 z-slices; profile along structure-tensor normal (+-40 vox, 0.5 vox step, 3x3 tangent/z average)
- W = full width at half prominence (um); pitch = median spacing of counter peaks on the profile (um)
- modulation of each adjacent peak pair: (min peak - valley) / (min peak - air level); a CONTACT = modulation < 0.35 (valley keeps >= 65 % of the peak)
- thick = W >= 1.5 x cube median W; MER = thick point whose ridge splits into two strong peaks for >= 3 lateral steps (12 vox) within +-40 vox (an earlier rule of ours);
  TCON = thick, no split; CON = 0.8-1.2 x median width
- air fraction inside the masked scroll (Otsu threshold), noise (MAD of x-y Laplacian-ish residual in air) and sheet contrast SNR"""
import numpy as np
from scipy.ndimage import gaussian_filter, gaussian_filter1d, map_coordinates
def counter(s, mad=None):
    if mad is None: med = np.median(s); mad = np.median(np.abs(s - med)) + 1e-6
    i = np.where((s[1:-1] > s[:-2]) & (s[1:-1] >= s[2:]))[0] + 1; keep = []
    for k in i:
        lo = s[max(0, k - 6):k].min(); hi = s[k + 1:k + 7].min() if k + 1 < len(s) else s[k]
        if s[k] - max(lo, hi) >= 0.5 * mad:
            if keep and k - keep[-1] < 4:
                if s[k] > s[keep[-1]]: keep[-1] = k
            else: keep.append(k)
    return np.array(keep, int)
def width(s, sm, k, kk):
    pk = sm[k]; i = int(np.searchsorted(kk, k)); a0 = kk[i - 1] if i > 0 else 0; b0 = kk[i + 1] if i + 1 < len(kk) else len(sm) - 1
    lo = sm[a0:k + 1].min(); hi = sm[k:b0 + 1].min(); prom = pk - max(lo, hi); h = pk - prom / 2; a = k
    while a > a0 and sm[a] > h: a -= 1
    b = k
    while b < b0 and sm[b] > h: b += 1
    return s[b] - s[a], prom
def otsu(v):
    h, e = np.histogram(v, 256, (0, 256)); c = (e[:-1] + e[1:]) / 2
    w0 = np.cumsum(h); w1 = w0[-1] - w0; m0 = np.cumsum(h * c) / np.maximum(w0, 1); m1 = (np.sum(h * c) - np.cumsum(h * c)) / np.maximum(w1, 1)
    return c[np.argmax(w0 * w1 * (m0 - m1) ** 2)]
def metrics(cube, px, zsl=None, step=6, half=40, maxtrack=600, seed=0):
    cube = cube.astype(np.float32); Z = cube.shape[0]
    if zsl is None: zsl = list(range(8, Z - 8, max(1, (Z - 16) // 8)))[:9]
    msk = cube > 0; out = dict(px=px, mask_frac=float(msk.mean()))
    if msk.mean() < 0.3: out['skip'] = 'mostly outside scroll mask'; return out, None
    th = otsu(cube[msk]); air = cube[msk & (cube <= th)]; pap = cube[msk & (cube > th)]
    out.update(otsu=float(th), air_frac=float((cube[msk] <= th).mean()), air_level=float(np.percentile(cube[msk], 5)), pap_med=float(np.median(pap)), air_med=float(np.median(air)) if air.size else None)
    res = cube - gaussian_filter(cube, 1.0); ra = res[msk & (cube <= th)]
    noise = float(1.4826 * np.median(np.abs(ra - np.median(ra)))) if ra.size > 1000 else float(1.4826 * np.median(np.abs(res[msk] - np.median(res[msk]))))
    out.update(noise=noise, contrast_snr=float((np.median(pap) - (np.median(air) if air.size else th)) / max(noise, 1e-3)))
    rng = np.random.default_rng(seed); P = []
    ss = np.arange(-half, half + 1e-9, 0.5); offs = (-1, 0, 1)
    for z in zsl:
        sl = cube[max(0, z - 1):z + 2].mean(0); m2 = msk[z]
        gy = gaussian_filter(sl, 1.5, order=(1, 0)); gx = gaussian_filter(sl, 1.5, order=(0, 1))
        Jxx = gaussian_filter(gx * gx, 4); Jyy = gaussian_filter(gy * gy, 4); Jxy = gaussian_filter(gx * gy, 4); ang = 0.5 * np.arctan2(2 * Jxy, Jxx - Jyy)
        coh = np.sqrt((Jxx - Jyy) ** 2 + 4 * Jxy ** 2) / (Jxx + Jyy + 1e-6)
        H, W_ = sl.shape; ys, xs = np.mgrid[half:H - half:step, half:W_ - half:step]; ys = ys.ravel(); xs = xs.ravel()
        ok = m2[ys, xs] & msk[z][np.clip(ys - half, 0, H - 1), xs] & msk[z][np.clip(ys + half, 0, H - 1), xs]; ys, xs = ys[ok], xs[ok]
        if len(ys) == 0: continue
        th_ = ang[ys, xs]; ny, nx = np.sin(th_), np.cos(th_); ty, tx = nx, -ny
        acc = 0
        for a in offs:
            Y = ys[:, None] + ss[None] * ny[:, None] + a * ty[:, None]; X = xs[:, None] + ss[None] * nx[:, None] + a * tx[:, None]
            acc = acc + map_coordinates(sl, [Y.ravel(), X.ravel()], order=1, mode='nearest').reshape(Y.shape)
        prof = acc / 3
        for i in range(len(ys)):
            sm = gaussian_filter1d(prof[i].astype(np.float64), 1.5); kk = counter(sm)
            if len(kk) < 3: continue
            j = np.argmin(np.abs(ss[kk]))
            if abs(ss[kk[j]]) > 3: continue
            pitch = float(np.median(np.diff(ss[kk]))); Wd, prom = width(ss, sm, kk[j], kk)
            # modulation to both neighbours
            mods = []
            for jj in (j - 1, j + 1):
                if 0 <= jj < len(kk):
                    a, b = sorted((kk[j], kk[jj])); lowpk = min(sm[a], sm[b]); val = sm[a:b + 1].min()
                    mods.append((lowpk - val) / max(lowpk - out['air_level'], 1e-3))
            P.append((z, ys[i] + ss[kk[j]] * ny[i], xs[i] + ss[kk[j]] * nx[i], ny[i], nx[i], Wd, prom, pitch, min(mods) if mods else np.nan, float(np.mean(mods)) if mods else np.nan, coh[ys[i], xs[i]], len(kk) / (2 * half)))
    if not P: out['skip'] = 'no ridge points'; return out, None
    P = np.array(P, np.float64)
    # dedupe on 3 px grid per slice
    key = np.stack([P[:, 0], np.round(P[:, 1] / 3), np.round(P[:, 2] / 3)], 1); _, u = np.unique(key, axis=0, return_index=True); P = P[np.sort(u)]
    Wv, pit, mmin = P[:, 5], P[:, 7], P[:, 8]; Wmed = float(np.median(Wv))
    out.update(n_ridge=int(len(P)), W_med_um=Wmed * px, W_p90_um=float(np.percentile(Wv, 90)) * px, pitch_med_um=float(np.median(pit)) * px,
               pitch_p10_um=float(np.percentile(pit, 10)) * px, pitch_cv=float(np.std(pit) / np.mean(pit)), peaks_per_mm=float(np.median(P[:, 11])) / px * 1000,
               mod_med=float(np.nanmedian(mmin)), contact_frac=float(np.nanmean(mmin < 0.35)), contact_frac_20=float(np.nanmean(mmin < 0.20)),
               thick_frac=float(np.mean(Wv >= 1.5 * Wmed)), coh_med=float(np.median(P[:, 10])))
    # Split tracking on a random subset of thick + control points
    thick = np.where(Wv >= 1.5 * Wmed)[0]; ctl = np.where((Wv >= 0.8 * Wmed) & (Wv <= 1.2 * Wmed))[0]
    thick = rng.permutation(thick)[:maxtrack]; ctl = rng.permutation(ctl)[:maxtrack // 2]
    sl_cache = {}
    def slc(z):
        if z not in sl_cache: sl_cache[z] = cube[max(0, z - 1):z + 2].mean(0)
        return sl_cache[z]
    def prof1(z, cy, cx, ny, nx, hh):
        s = np.arange(-hh, hh + 1e-9, 0.5); ty, tx = nx, -ny; acc = 0
        for a in offs: acc = acc + map_coordinates(slc(z), [cy + s * ny + a * ty, cx + s * nx + a * tx], order=1, mode='nearest')
        sm = gaussian_filter1d(acc / 3, 1.5); return s, sm
    def track(r):
        z, cy0, cx0, ny, nx, W, P0, p = int(r[0]), r[1], r[2], r[3], r[4], r[5], r[6], r[7]; ty, tx = nx, -ny; reach = [0, 0]
        for side, sg in enumerate((-1, 1)):
            cy, cx = cy0, cx0; run = 0
            for dd in range(4, 41, 4):
                qy, qx = cy + 4 * sg * ty, cx + 4 * sg * tx
                if not (2 <= qy < cube.shape[1] - 2 and 2 <= qx < cube.shape[2] - 2): break
                s, sm = prof1(z, qy, qx, ny, nx, 2 * p + 4); kk = counter(sm)
                if len(kk) == 0: break
                win = max(0.75 * W, 0.6 * p) + 1; inn = [k for k in kk[np.abs(s[kk]) <= win] if width(s, sm, k, kk)[1] >= 0.5 * P0]
                if len(inn) >= 2 and np.ptp(s[inn]) >= 0.5 * p:
                    run += 1
                    if run >= 3: return True, reach
                    mid = 0.5 * (s[min(inn)] + s[max(inn)]); cy, cx = qy + mid * ny, qx + mid * nx; reach[side] = dd; continue
                run = 0; j = np.argmin(np.abs(s[kk]))
                if abs(s[kk[j]]) > max(W / 2 + 1, 0.3 * p): break
                cy, cx = qy + s[kk[j]] * ny, qx + s[kk[j]] * nx; reach[side] = dd
        return False, reach
    tk = [track(P[i]) for i in thick]; ck = [track(P[i]) for i in ctl]
    nth = int(np.sum(Wv >= 1.5 * Wmed))
    mer_share_of_thick = float(np.mean([t[0] for t in tk])) if tk else np.nan
    out.update(n_thick=nth, n_tracked=len(tk), mer_of_thick=mer_share_of_thick, mer_frac=mer_share_of_thick * nth / len(P) if tk else np.nan,
               ctl_split=float(np.mean([c[0] for c in ck])) if ck else np.nan,
               reach_med_vox=float(np.median([min(c[1]) for c in ck])) if ck else np.nan)
    return out, P
