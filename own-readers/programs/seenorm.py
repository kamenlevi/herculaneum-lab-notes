"""lab firstink seenorm.py: readers whose layers take mean and spread over the whole tile (InstanceNorm), on tiles that are partly closed. seen(mask): from then on these layers take mean and spread from the VISIBLE px only and give 0 (their own mean) at hidden px. seen(None): as built. Weights unchanged; a tile with nothing hidden gives exactly the built-in map.
test FAM|argus3|ink9um [N]: public 0139 training windows. The same px read three ways: whole tile; about half hidden by grey boxes; hidden with seen(). Compared on visible px 64 px or more from anything hidden."""
import os, sys, torch, torch.nn.functional as F
M = [None]; IN = (torch.nn.InstanceNorm2d, torch.nn.InstanceNorm3d); _o = {c: c.forward for c in IN}
def seen(mask): M[0] = None if mask is None or bool(mask.all()) else torch.from_numpy(mask.astype('float32'))[None, None]
def _f(s, x):
    if M[0] is None: return _o[type(s)](s, x)
    m = F.adaptive_avg_pool2d(M[0], x.shape[-2:]) >= .5
    if int(m.sum()) < 4: return _o[type(s)](s, x)
    m = m.to(x.dtype); m = m if x.dim() == 4 else m[:, :, None]; d = tuple(range(2, x.dim())); n = m.sum() * (1 if x.dim() == 4 else x.shape[2]); mu = (x * m).sum(d, keepdim=True) / n; va = ((x - mu) ** 2 * m).sum(d, keepdim=True) / n; y = (x - mu) / torch.sqrt(va + s.eps) * m
    if s.affine: k = (1, -1) + (1,) * len(d); y = y * s.weight.view(k) + s.bias.view(k)
    return y
for c in IN: c.forward = _f
if __name__ == '__main__':
    os.environ.setdefault('OMP_NUM_THREADS', '1'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import numpy as np, readers as RD, pubmaps as PM, pubcpu as PC, bias as BI, lean3d, time; from core import dist, auc; lean3d.on(); fam, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 2; E = RD.R.env(); px = E[2]; T = {'argus3': 512, 'ink9um': 128}.get(fam, 576); O = []
    m = PM.load(fam, 'cpu', 1) if fam in ('argus3', 'ink9um') else RD.net(E, RD.reg()[fam][0], 'cpu')
    for k, w in enumerate(['fx_0139_PLACE_2048_3072', 'a8_0139_PLACE_W01', 'fx_0139_PLACE_2048_2048', 'fx_0139_PLACE_3072_1024'][:n]):
        D = PM.R.data(E, [w], 0); s = (slice(200, 200 + max(T, 256)),) * 2; V = np.asarray(D.V(w))[(slice(None),) + s].astype(np.float32); lab = BI.on_scan(np.asarray(D.T(w)).copy())[s]; H = V.shape[1]; g = np.random.default_rng(k + 5); q = np.ones((H, H), bool); b = H // 4
        while q.mean() > .55: y, x = g.integers(-b // 2, H - b // 2, 2); q[max(0, y):y + b, max(0, x):x + b] = 0
        X = V.copy(); X[:, ~q] = np.array([np.median(v[q]) for v in V])[:, None]; far = q & (dist(~q) >= min(64, T // 4)); al = np.ones((H, H), bool); st = RD.scale(V, q); r = {}
        def rd(v, p):
            if fam in ('argus3', 'ink9um'): return RD.argus(m, v, p, px, fam)
            return RD.small(E, m, v, p, 'cpu', st)
        t = time.time()
        for nm, v, p, sn in (('whole', V, al, 0), ('grey', X, q, 0), ('seen', X, q, 1)): RD.SEEN = bool(sn); r[nm] = rd(v, p)
        ink, bare = far & (lab >= 128), far & (lab < 64); row = [w, round(float(q.mean()), 2), int(far.sum())]
        for nm in ('grey', 'seen'): a, c = r['whole'][far], r[nm][far]; row += [nm, 'corr', round(float(np.corrcoef(a, c)[0, 1]), 3), 'mean diff / spread', round(float(np.abs(a - c).mean() / a.std()), 2)]
        row += ['| letters over bare: whole, grey, seen'] + ([round(auc(r[nm], ink, bare), 3) for nm in r] if ink.sum() > 300 else ['too few']); print(fam, *row, round(time.time() - t), 's', flush=True)
