#!/usr/bin/env python3
"""Exact arithmetic certificate. Run python3 check.py. No third-party imports.

Every scalar lies in a closed interval [lo,hi]/10**500.  Arithmetic rounds
outwards.  Logarithms use the atanh series, with a rational remainder bound.
No decimal floating-point value enters a proof.  Lowercase d and e refer to
the original substitutions.  The two macro substitutions are d^p e^q,
d^r e^s.  This script never expands their words.
"""
from fractions import Fraction as Fr

P = 10**500
N = 2100
p = 2783233287360900895548463274489795
q = 556446657472180179109692654897959
r = 4423104001028986978482558313911964
s = 7483560617125977963585867915851016
k = 10**200

def check(ok, name):
    if not ok:
        raise ArithmeticError(name)
    print('PASS', name)

def ceildiv(x, y):
    return -((-x) // y)

class Interval:
    def __init__(self, lo, hi):
        if lo > hi:
            raise ArithmeticError("reversed interval")
        self.lo, self.hi = lo, hi
    @staticmethod
    def exact(x):
        if isinstance(x, Interval):
            return x
        t = Fr(x) * P
        return Interval(t.numerator // t.denominator, ceildiv(t.numerator, t.denominator))
    def __add__(self, other):
        y = self.exact(other)
        return Interval(self.lo+y.lo, self.hi+y.hi)
    __radd__ = __add__
    def __neg__(self):
        return Interval(-self.hi, -self.lo)
    def __sub__(self, other):
        return self + (-other)
    def __rsub__(self, other):
        return (-self) + other
    def __mul__(self, other):
        y = self.exact(other)
        a = [i*j for i in (self.lo, self.hi) for j in (y.lo, y.hi)]
        return Interval(min(a)//P, ceildiv(max(a), P))
    __rmul__ = __mul__
    def __truediv__(self, other):
        y = self.exact(other)
        if y.lo <= 0:
            raise ArithmeticError("positive denominator required")
        return self * Interval(P*P//y.hi, ceildiv(P*P, y.lo))
    def inside(self, lo, hi):
        return Fr(lo)*P < self.lo and self.hi < Fr(hi)*P
    def midfloor(self, denominator):
        # Also prove the exact value has the same floor.
        m = (self.lo+self.hi)*denominator//(2*P)
        if self.lo*denominator//P != m or self.hi*denominator//P != m:
            raise ArithmeticError("floor ambiguous")
        return m
    def enclosure(self, places=15):
        scale = 10**places
        return f"[{self.lo*scale//P},{ceildiv(self.hi*scale,P)}] * 10^-{places}"

I = Interval.exact

def poly(n):
    # P^3 times the polynomial evaluated at n/P
    return ((n - 5*P)*n + 6*P*P)*n - P**3

def root(left, right):
    l, h = I(left).lo, I(right).hi
    if poly(l)*poly(h) >= 0:
        raise ArithmeticError("missing sign change")
    rising = poly(l) < 0
    while h-l > 1:
        m = (h+l)//2
        if (poly(m)<0) == rising:
            l = m
        else:
            h = m
    if poly(l)*poly(h) >= 0:
        raise ArithmeticError("root enclosure failed")
    return Interval(l,h)

def log(x):
    t = I(x)
    z = (t-1)/(t+1)
    if not z.inside(Fr(-3,4), Fr(3,4)):
        raise ArithmeticError("series outside certified range")
    z2 = z*z
    # Horner evaluation with outward rounding of each odd denominator.
    a = Interval(0,0)
    for j in range(N-1,-1,-1):
        m = 2*j+1
        a = a*z2 + Interval(P//m,ceildiv(P,m))
    return 2*z*a + Interval(-1,1)

def bounds(t, lo, hi, name):
    check(t.inside(lo,hi), f"{lo} < {name} < {hi}")
    print("    ", t.enclosure())

def matrix_checks():
    from itertools import product
    I3 = ((1,0,0),(0,1,0),(0,0,1))
    U = ((1,1,0),(1,2,1),(0,1,2))
    D = ((2,3,1),(3,6,4),(1,4,5))
    E = ((5,0,4),(0,9,4),(4,4,5))
    W = tuple(tuple(U[i][j]-I3[i][j] for j in range(3)) for i in range(3))
    def mul(A,B):
        return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B))
                     for row in A)
    def power(A,n):
        B=I3
        for _ in range(n):
            B=mul(B,A)
        return B
    def det(A):
        (a,b,c),(d,e,f),(g,h,i)=A
        return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    def col(A):
        return tuple(row[0] for row in A)
    check(det(U)==det(D)==det(E)==1, "unit determinants")
    check(power(U,2)==D and mul(D,E)==mul(E,D)==power(W,6), "commuting identities")
    check(all(min(map(min,mul(a,b)))>=2 for a,b in product([D,E],repeat=2)),
          "all two-rule products have entries at least two")
    check(max(sum(row) for A in (D,E) for row in zip(*A))==13, "maximum image length")
    gaps=[]
    for j in range(4):
        v=col(mul(power(D,j),power(E,3-j)))
        sums=sorted(sum(a*b for a,b in zip(v,w)) for w in product([0,1],repeat=3))
        gap=min(b-a for a,b in zip(sums,sums[1:]))
        gaps.append(gap)
        print("D^%d E^%d first column"%(j,3-j),v,"minimum subset-sum gap",gap)
    check(gaps==[61,74,65,65], "equal-letter return lattice certificate")
    check([det((col(I3),col(a),col(mul(a,b)))) for a,b in product([D,E],repeat=2)]
          ==[29,44,-124,-64], "three successive first-column determinants")

def main():
    matrix_checks()
    check(2*P*3**(2*N+1)*16 < 4**(2*N+1)*(2*N+1)*7, "logarithm tail < 10^-500")
    zero, identity = log(1), log(2)+log(Fr(1,2))
    check(zero.lo <= 0 <= zero.hi and identity.lo <= 0 <= identity.hi
          and identity.hi-identity.lo < 1000, "controls log(1)=log(2)+log(1/2)=0")
    check(log(2).inside('0.69314718055994530941','0.69314718055994530942'), "control log(2)")
    x, y, z = root('0.198062','0.198063'), root('1.554958','1.554959'), root(3,4)
    check((x+y+z).lo <= 5*P <= (x+y+z).hi and (x*y*z).lo <= P <= (x*y*z).hi,
          "three disjoint root intervals, Vieta sum and product")
    A0, B0 = -2*log(x), 2*log(y)
    C0, F0 = 6*log(1-x)-2*log(x), 2*log(y)-6*log(y-1)
    bounds(A0,'3.238','3.239','A0')
    bounds(B0,'0.882','0.883','B0')
    bounds(C0,'1.913','1.915','C0')
    bounds(F0,'4.416','4.417','F0')
    a, g = A0-5*C0/3, 5*F0/3-8*B0
    bounds(a,'0.046','0.051','a')
    bounds(g,'0.296','0.306','g')
    check((C0/2-8*a-I('.01')).lo > I('.53').hi and (A0/2-9*a-I('.01')).lo > I('.53').hi,
          "rectangle x mesh and leakage margins > .53")
    check((B0/2-g-I('.01')).lo > I('.125').hi and (7*F0/6-g-I('.01')).lo > I('.125').hi,
          "rectangle y mesh and leakage margins > .125")
    check((8*a-I('.01')).lo > I('.28').hi and (g-I('.01')).lo > I('.28').hi,
          "both rectangle ratio exponents exceed .28 after copies")
    # Since e>2 these are conservative rational checks.
    check(704*4 < 2**72 and (600*(B0-a)).lo > 9*P and 2**9 > 400,
          "rectangle relative error < 1/4 and coordinate area > 100")
    A, b, c, F = p*A0-q*C0, p*B0-q*F0, s*C0-r*A0, s*F0-r*B0
    bounds(A,10**30,10**36,'A')
    bounds(F,10**30,10**36,'F')
    bounds(b,'.05','.1','b')
    bounds(c,'.05','.1','c')
    Q0 = (A*F)/(b*c)
    ell = ((A-I('.001')/Q0)/c).midfloor(k)
    L = I(Fr(ell,k))
    num = ((F*L-I('.001'))/b).midfloor(k)
    Q = I(Fr(num,k))
    print("k =",k)
    print("ell =",ell)
    print("Q_numerator =",num)
    check(L.lo > P, "L > 1")
    bounds(Q/Q0,'.99','1.01','Q/Q0')
    bounds((A-c*L)*Q,'.0009','.0011','(A-cL)Q')
    bounds(F*L-b*Q,'.0009','.0011','FL-bQ')

if __name__ == '__main__':
    main()
