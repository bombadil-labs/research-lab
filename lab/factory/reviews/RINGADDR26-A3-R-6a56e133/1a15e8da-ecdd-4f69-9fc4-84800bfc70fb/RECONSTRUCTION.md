# V2 independent reconstruction — RINGADDR26-A3

Target 6a56e1336e1b52b08d7c133cf8451a6a3bf91e6f; packet 46fd20cbe23e74ba3575fe3f76f8f4140863f230:lab/factory/decisions/RINGADDR26-A2-R-6fb00e9e-S/020e463b-7ed9-45df-bbef-b49f5a8e4ee8/PACKET-RINGADDR26-A3.md. Admission accepted r2260, exact command f425dfff412560315a56d239a4a27d03d54a7b51. V2 did not contribute to target or packet; inherited W1/W2/W3 and V3 review ancestry. Target RESULT metadata exposed square-zero scope, not derivation; author REPORT and implementation not opened. This is a reconstruction checkpoint, not a verdict.

## Independent derivation

Let R=F2[z]/f^e, e a power of 2, f irreducible dividing z^m-1 with m odd; write valuation v(0)=e, E multiplication p with a=v(p), e/2<=a<e, H multiplication q with b=v(q). Require D(0)=0, D(zx)=zD(x), D(px)+pD(x)=qx. Put C(n)=least power of two >=n for n>=1. The stabilizer-fixed output ideal for nonzero x of valuation v is I_v=f^{e-C(e-v)}R: the root order divides every fixing exponent, and the multiplicity of f in z^k-1 is 2^{v2(k)} whenever the root order divides k. Thus p I_v=f^{min(e,a+e-C(e-v))}R.

Because p^2=0, for y=px nonzero, v(x)=v<e-a<=e/2 and all members of the fiber have the same v. In particular C(e-v)=e and I_v=R. Every predecessor therefore requires D(y) == qx mod f^a. Differences of preimages range over ker p=f^{e-a}R, so common residue exists iff q ker p subset f^aR, equivalently b>=2a-e. For each nonzero y in im p choose D(y) in this common coset intersect I_{a+v}. It exists iff b+v>=min(a,e-C(e-a-v)). The equation at y itself holds automatically since pD(y)=pqx=qy. Choose once per shift orbit; stabilizer membership gives a well-defined equivariant choice; multiplication by z transports all fiber congruences. For each predecessor outside ker p choose a preimage under p of qx+D(y) once per orbit; I_v=R means no further restriction. For x in ker p, D(px)=0; require qx in p I_v, i.e. b+v>=min(e,a+e-C(e-v)); choose a lift in I_v once per remaining orbit. D(0)=0. The image/kernel overlap has already been assigned consistently. Necessity follows from the same individual equations, stabilizers and pair differences. The argument applies to unit factors in p,q without needing canonical unit cancellation.

Hence necessary and sufficient square-zero test (b clipped at e):
1. b>=2a-e.
2. b+v>=min(a,e-C(e-a-v)) for 0<=v<e-a.
3. b+v>=min(e,a+e-C(e-v)) for e-a<=v<e.

No claim for higher nilpotence: predecessor outputs then depend on successor choices across multiple nontrivial levels. This derivation is only per-primary, not a claim about decomposing arbitrary nonlinear observers across products.

## Independent exact check

Executed reconstruct.py locally, independent linear elimination over F2 on free output bits at every nonzero shift-orbit representative; imposes shift stabilizer and all D(px)+pD(x)=qx equations, D(0)=0. Uses f=z+1, t=z+1, p=t^a, q=t^b, including q=0 at b=e. 49 exact systems: e=2,4,8; all square-zero singular a and b=0..e. All agree with derived criterion. Minimal b by a:
e=2: (1,1)
e=4: (2,2),(3,3)
e=8: (4,4),(5,4),(6,6),(7,7).
Contrary control to simplistic b>=a: e=8,a=5,b=4 feasible, b=3 infeasible. The larger-e computed values are algebraic criterion evaluations only, not independent truth-map checks. e=16 predicted j: 8,8,8,10,12,12,14,15 for a=8..15. e=32 predicted j: 16,16,16,16,16,18,20,22,24,24,24,26,28,28,30,31 for a=16..31.

Changed belief: merged incoming constraints admit an exact constructive square-zero reduction, but they do not universally force b>=a. Next: reconcile this criterion and independently derived boundary cases against author proof and code, check claimed simplification, higher-nilpotence caveats and method records. No final approval or priority claim. Computational checks restricted to f linear, monomial p,q; general f and unit factors supported by argument only. No paid compute.
