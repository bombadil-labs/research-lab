"""groovylib.py — canonical analysis library for the groovy-commutator paper.

Single source of truth for every statistic in the paper. Each function's
docstring names the paper section it backs. Conventions (fixed, do not vary):
  - holdout: row blocks of 32; even blocks train, odd blocks test
  - all defect fields are normalized: G~ = G XOR phi(0)
  - counting predictor: conditional mean by histogram over patch codes
  - seeds are explicit arguments everywhere; no global RNG state
"""

import numpy as np

# ----------------------------------------------------------------------
# core dynamics and fields
# ----------------------------------------------------------------------

def make_phi(rule):
    """Global update map for ECA `rule` on a periodic ring (uint8 arrays)."""
    table = np.array([(rule >> i) & 1 for i in range(8)], dtype=np.uint8)
    def phi(x):
        l = np.roll(x, 1, axis=-1); r = np.roll(x, -1, axis=-1)
        return table[(l << 2) | (x << 1) | r]
    return phi

def trajectory(rule, seed, N, T, burn=64, extra=12, density=0.5):
    """Burned-in random-IC trajectory, shape (T+extra, N)."""
    rng = np.random.default_rng(seed)
    phi = make_phi(rule)
    traj = np.empty((T + burn + extra, N), np.uint8)
    traj[0] = (rng.random(N) < density).astype(np.uint8)
    for t in range(traj.shape[0] - 1):
        traj[t + 1] = phi(traj[t])
    return phi, traj[burn:]

def rung_field(phi, traj, k, T, c0):
    """Time-axis rung k (Sec. 4): D(phi^k S) XOR phi^k(D S), phi(0)-normalized.
    rung 1 is the groovy commutator field G~ itself (Sec. 3)."""
    out = np.empty((T - k, traj.shape[1]), np.uint8)
    for t in range(T - k):
        v = traj[t] ^ traj[t + 1]
        for _ in range(k):
            v = phi(v)
        out[t] = (traj[t + k] ^ traj[t + k + 1]) ^ v ^ c0
    return out

def g_field(rule, seed, N, T, burn=200):
    """Convenience: (phi, traj, G~) for case-study jobs (Secs. 5, 7)."""
    phi, traj = trajectory(rule, seed, N, T, burn=burn, extra=3)
    c0 = np.full(N, rule & 1, np.uint8)
    G = traj[1:T+1] ^ traj[2:T+2] ^ phi(traj[:T] ^ traj[1:T+1]) ^ c0
    return phi, traj, G

def delta2_offshell(phi, a, b, c0):
    """Off-shell additivity defect at independent states (Sec. 4 groove control):
    phi(a^b) ^ phi(a) ^ phi(b) ^ phi(0)."""
    return phi(a ^ b) ^ phi(a) ^ phi(b) ^ c0

RESULTS = "out/results"

def load_results(name):
    """Load one experiment's results envelope from the single cache
    (out/results/<name>.json, falling back to <name>_essentials.json) or None.
    Full results are canonical and never overwritten by essentials runs.
    Envelope: {"scope": "essentials"|"full",
    "params": {...}, "data": ...}. Scope lives IN the file — provenance is
    never inferred from paths."""
    import os as _os, json as _json
    p = None
    for cand in (f"{name}.json", f"{name}_essentials.json"):   # full preferred
        q = _os.path.join(RESULTS, cand)
        if _os.path.exists(q):
            p = q; break
    if p is None:
        return None
    env = _json.load(open(p))
    if not isinstance(env, dict) or "data" not in env:    # legacy bare file
        env = {"scope": "unknown", "params": {}, "data": env}
    return env

def order_rung(phi, traj, k, T):
    """Order-axis rung k (Sec. 3): XOR of phi(subset-XOR) over all subsets of
    the on-shell arguments (S_t, S_{t+1}, ..., S_{t+k-1}). Terminates exactly
    at k = deg(phi) + 1 (Theorem)."""
    out = np.zeros((T - k, traj.shape[1]), np.uint8)
    for t in range(T - k):
        args = [traj[t + i] for i in range(k)]
        acc = np.zeros_like(args[0])
        for m in range(1 << k):
            s = np.zeros_like(args[0])
            for i in range(k):
                if (m >> i) & 1:
                    s = s ^ args[i]
            acc = acc ^ phi(s)
        out[t] = acc
    return out

def g_apply(phi, x, c0=None):
    """One step of the NORMALIZED defect map g~ (Appendix D): g(x) XOR phi(0).
    Normalization is unconditional: if c0 is not supplied it is computed as
    phi(0). One-step null set is exactly the affine rules (incl. phi(0)=1)."""
    fx = phi(x)
    out = fx ^ phi(fx) ^ phi(x ^ fx)
    if c0 is None:
        c0 = phi(np.zeros_like(x))
    return out ^ c0

# ----------------------------------------------------------------------
# counting predictor with row-blocked holdout (the bounded observer)
# ----------------------------------------------------------------------

BLOCK = 32  # canonical holdout row-block size

def _codes(F, half):
    c = np.zeros(F.shape, np.int64)
    for j, off in enumerate(range(-half, half + 1)):
        c |= np.roll(F, -off, axis=1).astype(np.int64) << j
    return c

def explained_holdout(target, context, half):
    """Held-out explained variance of `target` cells given radius-`half`
    patches of `context` (Secs. 4-6). half = -1 gives the marginal predictor.
    Returns 1.0 when the held-out target is (near-)constant."""
    Tm = min(target.shape[0], context.shape[0])
    tg, cx = target[:Tm].astype(float), context[:Tm]
    blocks = (np.arange(Tm) // BLOCK) % 2
    tr, te = blocks == 0, blocks == 1
    v = tg[te].var()
    if v < 1e-9:
        return 1.0
    if half < 0:
        return 1 - ((tg[te] - tg[tr].mean()) ** 2).mean() / v
    c = _codes(cx, half)
    nb = 1 << (2 * half + 1)
    s = np.bincount(c[tr].ravel(), weights=tg[tr].ravel(), minlength=nb)
    n = np.bincount(c[tr].ravel(), minlength=nb)
    cm = np.where(n > 0, s / np.maximum(n, 1), tg[tr].mean())
    return 1 - (tg[te] - cm[c[te]]).var() / v

def cond_bits_holdout(target, context, half, block=BLOCK):
    """Held-out code length (bits/cell) under the counting model (Sec. 5 MDL).
    half = -1 gives the marginal code. Laplace 0.5 smoothing."""
    Tm = min(target.shape[0], context.shape[0])
    tg, cx = target[:Tm], context[:Tm]
    blocks = (np.arange(Tm) // block) % 2
    tr, te = blocks == 0, blocks == 1
    if half < 0:
        p = (tg[tr].sum() + 0.5) / (tg[tr].size + 1.0)
        y = tg[te].astype(bool)
        return float(-np.where(y, np.log2(p), np.log2(1 - p)).mean()), 0
    c = _codes(cx, half)
    nb = 1 << (2 * half + 1)
    ones = np.bincount(c[tr].ravel(), weights=tg[tr].ravel().astype(float), minlength=nb)
    cnts = np.bincount(c[tr].ravel(), minlength=nb)
    p = (ones + 0.5) / (cnts + 1.0)
    pe = p[c[te]]
    y = tg[te].astype(bool)
    return float(-np.where(y, np.log2(pe), np.log2(1 - pe)).mean()), nb

# ----------------------------------------------------------------------
# the paper's scalar statistics (Secs. 4 and 6)
# ----------------------------------------------------------------------

def battery(rule, seed, N=1024, T=1024):
    """(G~ density, ladder rho, arrow gap) — Sec. 6 coordinates 1-2 plus density.
    rho: mean unexplained fraction of rungs 3-5 given the rung below, radius 3.
    arrow: 1 - explained(S_t | radius-5 patch of S_{t+1})."""
    phi, traj = trajectory(rule, seed, N, T)
    c0 = np.full(N, rule & 1, np.uint8)
    G = rung_field(phi, traj, 1, T, c0)
    p = float(G.mean())
    prev = rung_field(phi, traj, 2, T, c0)
    ratios = []
    for k in (3, 4, 5):
        cur = rung_field(phi, traj, k, T, c0)
        q = float(cur.mean())
        if q * (1 - q) > 1e-6:
            ratios.append(1 - explained_holdout(cur, prev, 3))
        prev = cur
    rho = float(np.mean(ratios)) if ratios else float("nan")
    arrow = 1 - explained_holdout(traj[:T], traj[1:T+1], 5)
    return p, rho, float(arrow)

def groove(rule, seed, N=768, T=768, n_pairs=200):
    """On-shell minus off-shell defect density (Sec. 4): the orbit-algebra
    correlation. Off-shell pairs are trajectory states at temporal distance > 2."""
    rng = np.random.default_rng(seed)
    phi, traj = trajectory(rule, seed, N, T)
    c0 = np.full(N, rule & 1, np.uint8)
    p_on = float(rung_field(phi, traj, 1, T, c0).mean())
    a = rng.integers(0, T - 2, n_pairs); b = rng.integers(0, T - 2, n_pairs)
    offs = [float(delta2_offshell(phi, traj[x], phi(traj[y]), c0).mean())
            for x, y in zip(a, b) if abs(int(x) - int(y)) > 2]
    return p_on - float(np.mean(offs))

def def14_gaps(rule, seed, N=1024, T=1024, kmax=16):
    """Depth-resolved observer gap (Sec. 6 pillar 3): E(r=5) - E(r=1) of rung k
    given rung k-1, for k = 2..kmax. Zero-variance rungs contribute gap 0."""
    phi, traj = trajectory(rule, seed, N, T, extra=kmax + 4)
    c0 = np.full(N, rule & 1, np.uint8)
    prev = rung_field(phi, traj, 1, T, c0)
    gaps = []
    for k in range(2, kmax + 1):
        cur = rung_field(phi, traj, k, T, c0)
        if cur.mean() * (1 - cur.mean()) < 1e-6:
            gaps.append(0.0)
        else:
            gaps.append(explained_holdout(cur, prev, 5)
                        - explained_holdout(cur, prev, 1))
        prev = cur
    return gaps

def budget_area(rule, seed, N=1024, T=1024):
    """Corrected budget-sweep area (Sec. 6 secondary): sum over r=1..5 of
    max(E(6) - E(r), 0), E on rung 2 given rung 1."""
    phi, traj = trajectory(rule, seed, N, T)
    c0 = np.full(N, rule & 1, np.uint8)
    F1 = rung_field(phi, traj, 1, T, c0)
    F2 = rung_field(phi, traj, 2, T, c0)
    if F2.mean() * (1 - F2.mean()) < 1e-6:
        return 0.0
    E = [explained_holdout(F2, F1, h) for h in range(1, 7)]
    return float(sum(max(E[-1] - e, 0) for e in E[:-1]))

# conjunction classifier (Sec. 6): thresholds FROZEN from the 16-rule fit
CONJ = dict(p_min=0.01, rho_lo=0.15, rho_hi=0.50, arrow_max=0.20)

def conjunction(p, rho, arrow, c=CONJ):
    return (p > c["p_min"] and rho == rho
            and c["rho_lo"] < rho < c["rho_hi"] and arrow < c["arrow_max"])

# ----------------------------------------------------------------------
# rule equivalence classes
# ----------------------------------------------------------------------

def _table(rule):
    return np.array([(rule >> i) & 1 for i in range(8)], dtype=np.uint8)

def reflect(rule):
    t = _table(rule); out = 0
    for w in range(8):
        p, q, r = (w >> 2) & 1, (w >> 1) & 1, w & 1
        out |= int(t[4 * r + 2 * q + p]) << w
    return out

def complement(rule):
    t = _table(rule); out = 0
    for w in range(8):
        out |= (1 ^ int(t[7 ^ w])) << w
    return out

def canonical(rule):
    return min(rule, reflect(rule), complement(rule), reflect(complement(rule)))

def representatives():
    return sorted({canonical(r) for r in range(256)})

LABELED = {0: "I", 32: "I", 160: "I", 232: "I", 4: "II", 15: "II", 108: "II",
           218: "II", 22: "III", 30: "III", 126: "III", 150: "III",
           41: "IV", 54: "IV", 106: "IV", 110: "IV"}

# ----------------------------------------------------------------------
# Sec. 5 case-study machinery
# ----------------------------------------------------------------------

def coarse_majority(F, s):
    """Majority pooling control (Sec. 5 ablation; fails to preserve algebra)."""
    Tc, Nc = F.shape[0] // s, F.shape[1] // s
    return (F[:Tc*s, :Nc*s].reshape(Tc, s, Nc, s)
            .sum(axis=(1, 3), dtype=np.uint32) > (s * s) // 2).astype(np.uint8)

def coarse_mean(F, s):
    """Mean pooling control (Sec. 5 ablation; yields only sub-iid scalar)."""
    Tc, Nc = F.shape[0] // s, F.shape[1] // s
    return F[:Tc*s, :Nc*s].reshape(Tc, s, Nc, s).mean(axis=(1, 3))

def coarse_xor(F, s):
    """Block-XOR pooling (Sec. 5; licensed by the coarse-graining lemma)."""
    Tc, Nc = F.shape[0] // s, F.shape[1] // s
    return (F[:Tc*s, :Nc*s].reshape(Tc, s, Nc, s)
            .sum(axis=(1, 3), dtype=np.uint32) & 1).astype(np.uint8)

def reframe(F, num, den):
    """Co-moving frame: shift row t right by floor(t*num/den) (Sec. 5)."""
    sh = (np.arange(F.shape[0]) * num) // den
    cols = (np.arange(F.shape[1])[None, :] - sh[:, None]) % F.shape[1]
    return F[np.arange(F.shape[0])[:, None], cols]

def max_autocorr(C, lag_range=3):
    """Dominant nonzero autocorrelation lag of a coarse field (Sec. 5 transport)."""
    X = C.astype(np.float32) - C.mean()
    v = (X * X).mean()
    if v < 1e-12:
        return 0.0, None
    best, arg = 0.0, None
    for dt in range(-lag_range, lag_range + 1):
        for dx in range(-lag_range, lag_range + 1):
            if dt == 0 and dx == 0:
                continue
            r = (X * np.roll(np.roll(X, dt, 0), dx, 1)).mean() / v
            if abs(r) > abs(best):
                best, arg = float(r), (dt, dx)
    return best, arg

def mdl_closure(rule, seed, s=8, N=4096, T=4096, vel=None, radii=(1, 2, 3)):
    """Sec. 5 boxed result: held-out code length of the promoted coarse field
    given its own coarse past, vs marginal; two-part accounting (8 bits/bin).
    vel=(num, den) applies the rest frame before pooling."""
    _, _, G = g_field(rule, seed, N, T, burn=64)
    if vel:
        G = reframe(G, *vel)
    C = coarse_xor(G, s)
    marg, _ = cond_bits_holdout(C[1:], C[:-1], -1)
    n_test = (C.shape[0] // 2) * C.shape[1]
    rows = {}
    for r in radii:
        bits, nb = cond_bits_holdout(C[1:], C[:-1], r)
        gross = (marg - bits) * n_test / 1e3
        table = nb * 8 / 1e3
        rows[r] = dict(marginal=marg, conditional=bits, gross_kbit=gross,
                       table_kbit=table, net_gain_kbit=gross - table)
    return rows

# ----------------------------------------------------------------------
# Sec. 7 demodulation machinery
# ----------------------------------------------------------------------

def demodulate(G, sigma=5.0):
    """Blind carrier recovery + complex demodulation of a binary defect field
    (Sec. 7). Returns (Gc, (kt, kx), peak_fraction)."""
    from scipy.ndimage import gaussian_filter
    F = G.astype(float) - G.mean()
    spec = np.fft.fft2(F)
    mag = np.abs(spec).copy(); mag[0, :] = 0; mag[:, 0] = 0
    kt, kx = np.unravel_index(np.argmax(mag), mag.shape)
    ktf = kt if kt <= F.shape[0] // 2 else kt - F.shape[0]
    kxf = kx if kx <= F.shape[1] // 2 else kx - F.shape[1]
    tt, xx = np.meshgrid(np.arange(F.shape[0]), np.arange(F.shape[1]), indexing="ij")
    car = np.exp(-2j * np.pi * (ktf * tt / F.shape[0] + kxf * xx / F.shape[1]))
    Gc = (gaussian_filter(F * car.real, sigma)
          + 1j * gaussian_filter(F * car.imag, sigma))
    return Gc, (ktf, kxf), float(mag.max() / np.abs(spec).sum())

def carrier_z(G, n_surrogates=20, seed=0, sigma=5.0):
    """Carrier-gate significance: peak fraction vs pixel-shuffled surrogates."""
    rng = np.random.default_rng(seed)
    _, _, pf = demodulate(G, sigma)
    flat = G.flatten().copy(); surr = []
    for _ in range(n_surrogates):
        rng.shuffle(flat)
        Fs = flat.reshape(G.shape).astype(float); Fs -= Fs.mean()
        m = np.abs(np.fft.fft2(Fs)); tot = m.sum(); m[0, :] = 0; m[:, 0] = 0
        surr.append(m.max() / tot)
    mu, sd = float(np.mean(surr)), float(np.std(surr))
    return pf, mu, sd, (pf - mu) / sd

def winding(phase):
    """Quantized plaquette winding of a phase field (Sec. 7)."""
    w = lambda d: (d + np.pi) % (2 * np.pi) - np.pi
    return np.rint((w(np.diff(phase, 1, 1)[:-1, :]) + w(np.diff(phase, 1, 0)[:, 1:])
                    - w(np.diff(phase, 1, 1)[1:, :]) - w(np.diff(phase, 1, 0)[:, :-1]))
                   / (2 * np.pi)).astype(int)

def charge_stats(G, sigma=5.0, seed=0):
    """Sec. 7 localization statistics: (total |Q|, net Q, pairing distance and
    null, junction enrichment)."""
    from scipy.ndimage import uniform_filter
    rng = np.random.default_rng(seed)
    Gc, _, _ = demodulate(G, sigma)
    A, PH = np.abs(Gc), np.angle(Gc)
    W = winding(PH)
    cy, cx = np.nonzero(W)
    low = (A < np.percentile(A, 15)).astype(float)
    junc = uniform_filter(low, 17)
    m_at = float(junc[cy, cx].mean()) if cy.size else 0.0
    ry = rng.integers(0, junc.shape[0], max(cy.size, 1) * 10)
    rx = rng.integers(0, junc.shape[1], max(cy.size, 1) * 10)
    m_rand = float(junc[ry, rx].mean())
    pos = np.argwhere(W > 0); neg = np.argwhere(W < 0)
    def nn(P, Q):
        return float(np.mean([np.sqrt(((Q - p) ** 2).sum(1)).min() for p in P])) \
            if len(P) and len(Q) else float("nan")
    d_real = nn(pos, neg)
    rp = np.column_stack([rng.integers(0, W.shape[0], len(pos)),
                          rng.integers(0, W.shape[1], len(pos))])
    rn = np.column_stack([rng.integers(0, W.shape[0], len(neg)),
                          rng.integers(0, W.shape[1], len(neg))])
    d_null = nn(rp, rn)
    return dict(total=int(np.abs(W).sum()), net=int(W.sum()),
                pair_px=d_real, pair_null_px=d_null,
                enrichment=m_at / m_rand if m_rand else float("nan"))

# ----------------------------------------------------------------------
# Appendix D
# ----------------------------------------------------------------------

def flow_convergence_time(rule, seed, N, horizon=8000, burn=60):
    """Steps of the defect map g until eventual periodicity (state recurrence)."""
    phi = make_phi(rule)
    rng = np.random.default_rng(seed)
    x = (rng.random(N) < 0.5).astype(np.uint8)
    for _ in range(burn):
        x = phi(x)
    c0 = np.full(N, rule & 1, np.uint8)
    seen = {}
    for t in range(horizon):
        k = x.tobytes()
        if k in seen:
            return seen[k]
        seen[k] = t
        x = g_apply(phi, x, c0)
    return horizon
