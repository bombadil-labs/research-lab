"""Smaller macro/schedule parameter certificate; no symbolic words expanded.

Uses the exact-interval implementation of Anonymous (MIT/CC0), pinned at
f60e8f7f019cd3ec32cb796f4e1bafafb8031040, saved alongside this script.
This certifies scalar hypotheses only, not the source's global theorems.
"""
from fractions import Fraction as Fr
from pathlib import Path
import json
import runpy

lib = runpy.run_path(str(Path(__file__).with_name("source_check.py")))
P, N, I, root, log = [lib[n] for n in ("P", "N", "I", "root", "log")]

def require(ok, name):
    if not ok:
        raise ArithmeticError(name)

def enc(t):
    return {"lo_numerator": str(t.lo), "hi_numerator": str(t.hi),
            "denominator_power10": 500, "display": t.enclosure(12)}

# The atanh-series remainder is < one fixed-point unit for |z| < 3/4.
require(2*P*3**(2*N+1)*16 < 4**(2*N+1)*(2*N+1)*7, "log tail")
require(log(1).lo <= 0 <= log(1).hi, "log1")
require(log(2).inside("0.69314718055994530941", "0.69314718055994530942"), "log2")
identity = log(2)+log(Fr(1,2))
require(identity.lo <= 0 <= identity.hi and identity.hi-identity.lo < 1000, "inverse log")

x, y, z = root("0.198062", "0.198063"), root("1.554958", "1.554959"), root(3,4)
require((x+y+z).lo <= 5*P <= (x+y+z).hi and (x*y*z).lo <= P <= (x*y*z).hi, "Vieta")
alpha, beta = -2*log(x), 2*log(y)
gamma, phi = 6*log(1-x)-2*log(x), 2*log(y)-6*log(y-1)
require(alpha.inside("3.238","3.239") and beta.inside(".882",".883"), "first logs")
require(gamma.inside("1.913","1.915") and phi.inside("4.416","4.417"), "second logs")

# Bounded deterministic search for a witness, not an optimality search.
def find_macro(kind):
    for index in range(10**11, 10**11+10000):
        if kind == "f":
            q = index
            p = (q*phi/beta).midfloor(1)+1
            decay, expansion = p*alpha-q*gamma, p*beta-q*phi
            pair = (p,q)
        else:
            r = index
            s = (r*alpha/gamma).midfloor(1)+1
            decay, expansion = s*phi-r*beta, s*gamma-r*alpha
            pair = (r,s)
        if expansion.inside(".05",".1") and (decay/expansion).lo >= 8*10**12*P:
            return pair, decay, expansion, index-10**11+1
    raise ArithmeticError("No witness in fixed bounded search")

(p,q), A,b,nf = find_macro("f")
(r,s), F,c,ng = find_macro("g")
require(A.inside(10**11,10**13) and F.inside(10**11,10**13), "smaller decays")
require((A-b).lo > 0 and (F-c).lo > 0, "Perron expansion")
require((A-8*b).lo > 0 and (F-8*c).lo > 0, "disjoint block margin")
k = 10**32
Q0 = A*F/(b*c)
ell = ((A-I(".001")/Q0)/c).midfloor(k)
L = I(Fr(ell,k))
num = ((F*L-I(".001"))/b).midfloor(k)
Q = I(Fr(num,k))
ex, ey = A-c*L, F*L-b*Q
require(L.lo > P and Q.lo > 100*P, "positive long schedule")
require((Q/Q0).inside(".99","1.01"), "relative Q")
require((ex*Q).inside(".0009",".0011"), "x slack")
require(ey.inside(".0009",".0011"), "y slack")

# For t >= .004*k*Q^(j-1), peak exponents are < t/2 for large j.
# These strict leading-coefficient margins absorb all fixed/sublinear errors.
require((2*ex*Q*Q/(Q-1)).hi < I(".004").lo, "x peak vs scale")
require((2*ey*Q/(Q-1)).hi < I(".004").lo, "y peak vs scale")
require(b.lo > 10*I(".005").hi and (c*L).lo > 10*I(".005").hi,
        "last tenth can contain smoothing blocks")
require((A/2-I(".005")).lo > 0 and (F*L/2-I(".005")).lo > 0,
        "cross coordinate errors decay faster than inverse radius")

# The scalar hypotheses are checked again without search in this checker.
def validate(p,q,r,s,k,ell,num):
    A,b,c,F = p*alpha-q*gamma,p*beta-q*phi,s*gamma-r*alpha,s*phi-r*beta
    if not b.inside(".05",".1") or not c.inside(".05",".1"):
        raise ArithmeticError("expansion window")
    if (A/b).lo < 8*10**12*P or (F/c).lo < 8*10**12*P:
        raise ArithmeticError("smoothing ratio")
    Q0=A*F/(b*c)
    if ((A-I(".001")/Q0)/c).midfloor(k) != ell:
        raise ArithmeticError("ell floor")
    L=I(Fr(ell,k))
    if ((F*L-I(".001"))/b).midfloor(k) != num:
        raise ArithmeticError("Q floor")
    Q=I(Fr(num,k))
    if not (Q/Q0).inside(".99","1.01") or not ((A-c*L)*Q).inside(".0009",".0011") or not (F*L-b*Q).inside(".0009",".0011"):
        raise ArithmeticError("schedule slack")

validate(p,q,r,s,k,ell,num)
rejected=[]
for label,args in [
    ("p+1",(p+1,q,r,s,k,ell,num)),
    ("s+1",(p,q,r,s+1,k,ell,num)),
    ("ell+1",(p,q,r,s,k,ell+1,num)),
    ("Q_numerator+1",(p,q,r,s,k,ell,num+1)),
]:
    try:
        validate(*args)
    except ArithmeticError:
        rejected.append(label)
    else:
        raise ArithmeticError("corruption not rejected: "+label)

result={
    "scope":"scalar macro/schedule hypotheses only; not a global theorem certificate",
    "status":"PASS", "source_commit":"f60e8f7f019cd3ec32cb796f4e1bafafb8031040",
    "p":p,"q":q,"r":r,"s":s,"macro_lengths":{"f":p+q,"g":r+s},
    "search_candidates":{"f":nf,"g":ng}, "k":str(k),"ell":str(ell),
    "Q_numerator":str(num),"Q_denominator":str(k),
    "enclosures":{n:enc(v) for n,v in {
        "Lambda_f":A,"b":b,"Lambda_g":F,"c":c,"Lambda_f_over_b":A/b,
        "Lambda_g_over_c":F/c,"Q0":Q0,"L":L,"Q":Q,
        "Q_over_Q0":Q/Q0,"epsilon_x_times_Q":ex*Q,"epsilon_y":ey}.items()},
    "negative_controls_rejected":rejected,"independent_review":False
}
import sys
destination=Path(__file__).with_name("expected.json")
if sys.argv[1:] == ["--write"]:
    destination.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
elif sys.argv[1:]:
    raise SystemExit("Usage: python verify.py [--write]")
else:
    require(result == json.loads(destination.read_text(encoding="utf-8")), "committed result match")
print(json.dumps({key: result[key] for key in
                 ("status","p","q","r","s","macro_lengths","search_candidates","k","ell","Q_numerator","negative_controls_rejected")},indent=2))
print("Wrote" if sys.argv[1:] else "Matched",destination.name)
