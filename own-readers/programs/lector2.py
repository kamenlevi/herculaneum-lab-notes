"""lector2.py (lab rewrite, 22 Dec 2026), version 2 = lector1.py with two mends for its slow start: (1) every norm takes each CHANNEL in units of its own mean and spread, counted over the seen places of the lesson's crops while teaching, FIXED numbers (their running mean) when reading, so an answer still hangs on nothing beyond 65 px; before, a norm over the channels of one place left every channel its constant offset, and faint ink drowned in it; (2) STROKE: the stem's answers averaged over 12, 28 and 60 px, given to the last four blocks (62 px in all). And four faults a skeptic found in version 1: the far ring joined so late that nothing averaged it (now behind block 5, 64 px in all); 'strength' was taken after a norm that had removed it; cells with few seen px were up to 4 times too loud; the filter and the looks darkened the rims of holes (teaching only). Half the filters that look sideways start as averages. The eye. 'Is there ink here, against the papyrus right around it?' Full detail, depth in its order, and NOTHING more than 65 px away can change an answer, every mean and spread counted (the judge's limit 1). torch only.
  net(seed)              the net, untaught; net(seed, w=592) = the same plan with 35 M weights
  raw(V, dev)            uint8 scan (B, 17, H, W) -> x, keep: one fixed scale, blanked px (0 in all layers) one fixed grey; no number of the crop enters
  dress(V, L, A, dev)    for teaching, in place of v9.py's dress: raw() + v9.py's own filter and looks -> x, y, keep
  answer(m, x, keep)     as in v9.py: one number a px (B, H, W); H and W multiples of 4; keep (B, H, W) bool, papyrus = True, or None
A blanked px is never read, the crop's border counts as blanked.
  px each way
   1  FILTERS     8 small 3D filters slide through all 17 layers
  25  GROUND      each filter's answer against the papyrus around it, in units of its spread there, two ways: against ALL layers (keeps where the sheet lies) and against ITS OWN layer (shows what is written on it). Gauss of 12 px cut at 20, worked out on 4 x 4 cells. The only surroundings in the net; it makes brightness, contrast and each filter's loudness of a scan fall out in one step
   3  STEM        8 more 3D filters on both; every layer's answer goes on in its order beside each filter's strongest, mean and local strength; one 3 x 3 step
  35  FOLD, BODY  4 x 4 px -> channels, nothing thrown away; 12 blocks, 4 x wide, the first eight look one cell further, norms over the channels of the one cell
      FAR RING    (lab history's) beside this chain, not on top of it: each cell's grey, layer by layer, against the papyrus 32 to 48 px away (52 px in all), because a mean cut at 20 px takes brightness out of the middle of a wide stroke. It joins behind the fifth block (three more look sideways) and has a say from the start (lab scale128 14:59: 0139's ink shows best against far papyrus)
   1  UNFOLD      back to full detail beside the stem's answers
  65  together"""
import os, sys, math, torch, torch.nn as nn, torch.nn.functional as F
L, FOLD, NEAR, CUT, RING, JOIN, REACH, MID, SPAN = 17, 4, 3., 5, (7, 12), 5, 65, 85., 36.          # layers; px a cell side; surroundings in cells: spread and cut; the far ring in cells; px each way; the fixed grey and the fixed scale (public scrolls: 0139 88 and 41, Paris 4 filtered 77 and 30)
def raw(V, dev=None): V = V.to(dev) if dev else V; hole = (V == 0).all(1); return torch.where(hole[:, None], torch.zeros((), device=V.device), (V.float() - MID) / SPAN), ~hole
def dress(V, L_, A, dev='cpu'):
    """v9.py's looks on the fixed scale. The looks may use the crop's own numbers (they only make the lessons differ); reading never does"""
    try: import v9
    except ImportError: sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'scale128', 'atra')); import v9
    V, L_, A = (torch.as_tensor(a).to(dev) for a in (V, L_, A)); x, keep = raw(V); k = keep[:, None].float(); x = torch.where(keep[:, None], x, (x * k).sum((1, 2, 3), keepdim=True) / (k.sum((1, 2, 3), keepdim=True) * L).clamp(min=1)); s = A[:, 0] > .5          # what blurs over a rim finds papyrus grey there; the net itself never reads a blanked px
   
    if bool(s.any()): x = torch.where(s.view(-1, 1, 1, 1), v9.soften(x), x)
    return v9.look(x, ~keep, A), torch.where(keep, L_, torch.full_like(L_, 255)), keep
def _blur(c):
    B, C, H, W = c.shape; k = torch.exp(-.5 * (torch.arange(-CUT, CUT + 1., device=c.device) / NEAR) ** 2).to(c.dtype); k = k / k.sum(); y = c.reshape(B * C, 1, H, W); return F.conv2d(F.conv2d(y, k.view(1, 1, -1, 1), padding=(CUT, 0)), k.view(1, 1, 1, -1), padding=(0, CUT)).view(B, C, H, W)
class Ground:
    """which px are seen, and what follows from it, worked out once a batch"""
    def __init__(s, v): s.v = v; s.cell = F.avg_pool2d(v, FOLD); s.n = _blur(s.cell).clamp(min=1e-3); s.q = (s.cell > 0).to(v.dtype); s.r, s.rq = s.share(v), s.share(s.q)
    share = staticmethod(lambda v: 1 / F.avg_pool2d(v, 3, 1, 1).clamp(min=1 / 9))          # a sum over 9 px is stretched by 9 / (seen px)
    def around(s, a): return F.interpolate(_blur(F.avg_pool2d(a, FOLD)) / s.n, scale_factor=FOLD, mode='bilinear', align_corners=False)          # mean over the seen px around each px; a must be 0 where nothing is seen
def ring(x, g):
    """each cell's grey against the papyrus 32 to 48 px away, layer by layer: against that layer there and against all layers there, in units of the spread there; 0 where too little is seen"""
    a, b = (2 * r + 1 for r in RING); v = g.cell; far = lambda t: F.avg_pool2d(t, b, 1, b // 2) * b * b - F.avg_pool2d(t, a, 1, a // 2) * a * a; y = F.avg_pool2d(x * g.v, FOLD); n = far(v); w = (n > .1 * (b * b - a * a)).to(x.dtype) * g.q; n = n.clamp(min=1.)
    m = far(y) / n; u = m.mean(1, keepdim=True); k = torch.rsqrt((far(F.avg_pool2d((x * x * g.v).mean(1, keepdim=True), FOLD)) / n - u.square()).clamp(min=0) + 1e-2); c = y / v.clamp(min=1 / FOLD ** 2); return (torch.cat([c - m, c - u], 1) * k * w).clamp(-12, 12)
def stroke(h, g):
    """the stem's answers averaged over 3, 7 and 15 cells around each cell, seen px only"""
    y = F.avg_pool2d(h * g.v, FOLD); return torch.cat([F.avg_pool2d(y, k, 1, k // 2) / F.avg_pool2d(g.cell, k, 1, k // 2).clamp(min=1e-2) for k in (3, 7, 15)], 1)
def deep(z): return torch.cat([z[:, :1], z, z[:, -1:]], 1)          # the first and the last layer once more
def conv3(c, z):
    """a 3 x 3 x 3 filter worked out flat, over three layers side by side (lab speed's v9fast.py); beyond the ends the last layer stands again. z (B, layers, C, H, W)"""
    p = deep(z); return F.conv2d(torch.cat([p[:, :-2], p[:, 1:-1], p[:, 2:]], 2).flatten(0, 1), c.weight.transpose(1, 2).flatten(1, 2).contiguous(), None, 1, 1).unflatten(0, z.shape[:2])
class Per(nn.Module):
    """norm over the channels of one place. over = 2: channels and layers (lector1)"""
    def __init__(s, c, over=1): super().__init__(); s.d = (1,) if over == 1 else (1, 2); v = (1,) * over + (c, 1, 1); s.g, s.o = nn.Parameter(torch.ones(v)), nn.Parameter(torch.zeros(v))
    def forward(s, x, v=None): d = x - x.mean(s.d, keepdim=True); return d * torch.rsqrt(d.square().mean(s.d, keepdim=True) + 1e-4) * s.g + s.o
class Own(nn.Module):
    """each channel in units of its own mean and spread over all seen places of the lesson's crops; reading: the running numbers, fixed. x (B, C, H, W) or (B, layers, C, H, W); v (B, 1, H, W) seen"""
    def __init__(s, c, over=1): super().__init__(); s.d = (0, 2, 3) if over == 1 else (0, 1, 3, 4); v = (1,) * over + (c, 1, 1); s.g, s.o = nn.Parameter(torch.ones(v)), nn.Parameter(torch.zeros(v)); s.register_buffer('m', torch.zeros(v)); s.register_buffer('s', torch.ones(v)); s.register_buffer('n', torch.zeros(()))
    def forward(s, x, v):
        if s.training:
            t = x.dtype; X = x.float(); w = (v if x.dim() == 4 else v[:, None]).float(); n = (w.sum() * (1 if x.dim() == 4 else x.shape[1])).clamp(min=1); m = (X * w).sum(s.d, keepdim=True) / n; q = ((X - m).square() * w).sum(s.d, keepdim=True) / n
            with torch.no_grad(): s.n += 1; k = torch.clamp(1 / s.n, min=.02); s.m.lerp_(m.detach().to(s.m.dtype), k); s.s.lerp_(q.detach().to(s.s.dtype), k)
            return ((X - m) * torch.rsqrt(q + 1e-5)).to(t) * s.g + s.o
        return (x - s.m) * torch.rsqrt(s.s + 1e-5) * s.g + s.o
NORM = dict(per=Per, own=Own)
class Stem(nn.Module):
    def __init__(s, c, c3=8, norm='own'):
        super().__init__(); N = NORM[norm]; s.a = nn.Conv3d(1, c3, 3, bias=False); s.b = nn.Conv3d(2 * c3, c3, 3, bias=False); s.nb = N(c3, 2); s.m = nn.Conv2d(c3 * (L + 3), c, 1, bias=False); s.nm = N(c); s.h = nn.Conv2d(c, c, 3, padding=1, bias=False); s.nh = N(c); t = torch.tensor([1., 2, 1]); f = -(t[:, None] * t) / 16; f[1, 1] += 1
        with torch.no_grad():
            for j in range(c3 // 2): q = torch.tensor([[0, 1., 0], [1, 1, 1], [-1, 2, -1], [1, 0, -1]][j % 4])[:, None, None] * f; s.a.weight[j, 0] = q * s.a.weight[j].norm() / q.norm()          # half the filters start on the finest pattern, free to learn from there
    def first(s, x, g):
        """the first filters over seen px: a blanked px inside the 3 x 3 counts as the mean of the seen ones, so no filter rings at a hole's rim"""
        y = conv3(s.a, (x * g.v)[:, :, None]); w = s.a.weight[:, 0]; gap = F.conv2d(F.pad(1 - g.v, (1, 1, 1, 1), value=1.), w.flatten(0, 1)[:, None]).unflatten(1, w.shape[:2]); m = deep(F.avg_pool2d(x * g.v, 3, 1, 1) * g.r); return y + sum(gap[:, None, :, k] * m[:, k:k + L, None] for k in range(3))
    def forward(s, x, g):
        v = g.v[:, None]; a = s.first(x, g) * v; B, D, C, H, W = a.shape; q = g.around(torch.cat([a.flatten(1, 2), a.square().mean(1)], 1)); m, sq = q[:, :D * C].unflatten(1, (D, C)), q[:, None, D * C:]; u = m.mean(1, keepdim=True)
        p = (a - u) * torch.rsqrt((sq - u.square()).clamp(min=0) + 1e-4); z = (a - m) * torch.rsqrt((sq - m.square().mean(1, keepdim=True)).clamp(min=0) + 1e-4); h = F.leaky_relu(torch.cat([p, z], 2).clamp(-12, 12), .01) * v
        b = conv3(s.b, h) * g.r[:, None]; h = F.leaky_relu(s.nb(b, g.v), .01); e = .5 * torch.log(F.avg_pool2d(b.square().mean(1) * g.v, 3, 1, 1) * g.r + 1e-3); h = F.gelu(s.nm(s.m(torch.cat([h.transpose(1, 2).flatten(1, 2), h.amax(1), h.mean(1), e], 1)), g.v)); return h + F.gelu(s.nh(s.h(h * g.v) * g.r, g.v))
class Block(nn.Module):
    def __init__(s, w, depth, wide, norm='own'):
        super().__init__(); s.d = nn.Conv2d(w, w, 3, padding=1, groups=w, bias=False) if wide else None; s.n = NORM[norm](w); s.a = nn.Conv2d(w, 4 * w, 1); s.b = nn.Conv2d(4 * w, w, 1); s.q = 1 / math.sqrt(depth); nn.init.zeros_(s.b.weight); nn.init.zeros_(s.b.bias)
        if wide:
            with torch.no_grad(): t = torch.tensor([1., 2, 1]); t = t[:, None] * t; h = w // 2; s.d.weight[:h] = t / t.norm() * s.d.weight[:h].flatten(1).norm(dim=1)[:, None, None, None]          # half start as averages: a stroke is wider than a cell
    def forward(s, x, g): return x + s.q * s.b(F.gelu(s.a(s.n(x if s.d is None else s.d(x * g.q) * g.rq, g.q))))
class Eye(nn.Module):
    def __init__(s, w=224, blocks='111111110000', c=None, norm='own', stroke=True):
        super().__init__(); c = c or max(8, w // 4); s.stem = Stem(c, 8, norm); s.i = nn.Conv2d(c * FOLD ** 2, w, 1); s.nf = NORM[norm](2 * L); s.far = nn.Conv2d(2 * L, w, 1, bias=False); s.t = nn.ModuleList([Block(w, len(blocks), b == '1', norm) for b in blocks]); s.n = NORM[norm](w); s.ns = NORM[norm](3 * c) if stroke else None; s.st = nn.Conv2d(3 * c, w, 1, bias=False) if stroke else None; s.u = nn.Conv2d(w, c * FOLD ** 2, 1); s.p = nn.Conv2d(2 * c, c, 3, padding=1); s.o = nn.Conv2d(c, 1, 1); nn.init.zeros_(s.o.weight); nn.init.zeros_(s.o.bias)
    def forward(s, x, keep=None):
        v = torch.ones_like(x[:, :1]) if keep is None else keep[:, None].to(x.dtype); g = Ground(v); h, f = s.stem(x, g), ring(x, g); z = s.i(F.pixel_unshuffle(h * v, FOLD) / g.cell.clamp(min=1 / FOLD ** 2).sqrt())
        n = sum(b.d is not None for b in s.t)          # the blocks that look sideways; what joins behind them reaches no further than its own window
        for i, b in enumerate(s.t):
            if i == JOIN: z = z + s.far(s.nf(f, g.q))
            if i == n and s.st is not None: z = z + s.st(s.ns(stroke(h, g), g.q))
            z = b(z, g)
        return s.o(F.gelu(s.p(torch.cat([h, F.pixel_shuffle(s.u(s.n(z, g.q)), FOLD)], 1) * v) * g.r))[:, 0]
def net(seed=511, w=224, **o): torch.manual_seed(seed); return Eye(w, **o)
def answer(m, x, keep=None): return m(x, keep)
size = lambda m: sum(p.numel() for p in m.parameters())
if __name__ == '__main__': import test_lector2; test_lector2.main(*sys.argv[1:])
