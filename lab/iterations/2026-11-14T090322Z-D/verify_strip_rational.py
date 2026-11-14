"""Independent exact-rational SU(2) strip-word adversarial test.

No Yang--Mills selected-history sampling; only quaternion group algebra.
"""
import json
import math
from fractions import Fraction as F

ONE = (F(1), F(0), F(0), F(0))

def q(a,b,c,d): return tuple(F(x) for x in (a,b,c,d))
def mul(a,b):
    w,x,y,z=a; r,s,t,u=b
    return (w*r-x*s-y*t-z*u,w*s+x*r+y*u-z*t,w*t-x*u+y*r+z*s,w*u+x*t-y*s+z*r)
def inv(a): return (a[0],-a[1],-a[2],-a[3])
def prod(a):
    x=ONE
    for y in a: x=mul(x,y)
    return x
def power(a,n): return prod([a]*n)
def norm2(a): return sum(t*t for t in a)

def run(L):
    b=[q(F(3,5),F(4,5),0,0),q(F(5,13),0,F(12,13),0),q(0,0,0,1),q(F(12,13),F(5,13),0,0)]*2
    a=[q(F(12,13),0,0,F(5,13)),q(F(3,5),0,F(4,5),0),q(0,1,0,0),q(F(5,13),F(12,13),0,0)]*2
    b,a=b[:L],a[:L]
    left=q(F(5,13),0,F(12,13),0)
    h=q(F(12,13),F(5,13),0,0)
    B=[ONE]; A=[ONE]
    for x,y in zip(b,a): B.append(mul(B[-1],x)); A.append(mul(A[-1],y))
    right=prod((inv(B[-1]),power(h,L),left,A[-1]))
    H=prod((B[-1],right,inv(A[-1]),inv(left)))
    V=[prod((inv(B[i]),power(h,i),left,A[i])) for i in range(L+1)]
    P=[prod((b[i],V[i+1],inv(a[i]),inv(V[i]))) for i in range(L)]
    W=[prod((B[i],V[i],inv(A[i]),inv(left))) for i in range(L+1)]
    assert norm2(right)==norm2(h)==F(1)
    assert H==power(h,L) and V[0]==left and V[-1]==right
    assert W[0]==ONE and W[-1]==H
    assert all(mul(W[i+1],inv(W[i])) == prod((B[i],P[i],inv(B[i]))) for i in range(L))
    assert all(P[i]==prod((inv(B[i]),h,B[i])) for i in range(L))
    assert all(norm2(z)==1 for z in P)
    assert all(F(2)*(1-z[0])==F(2,13) for z in P)
    theta=math.acos(12/13)
    assert L*theta<math.pi
    expected=2*math.sin(math.acos(float(H[0]))/(2*L))
    assert abs(expected**2-float(F(2,13)))<1e-12
    return {"L":L,"H_re":str(H[0]),"all_face_chord_squared":"2/13", "boundary_word_exact":True,
            "principal_root":True,"word_chains_exact":L}

if __name__=="__main__":
    result={"status":"PASS exact rational group identities", "cases":[run(L) for L in (1,2,3,4,5,6,7)],
      "scope":"noncommuting SU2 strip algebra only; not Haar probability, generated RG law, nor physical decay"}
    print(json.dumps(result,indent=2))
