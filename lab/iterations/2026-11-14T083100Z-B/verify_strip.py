"""Finite numerical checks of the SU(2) strip optimizer, NOT a YM simulation or Lean proof."""
import random, math, json
rng=random.Random(20261114)
one=(1.,0.,0.,0.)

def mul(a,b):
 w,x,y,z=a; v,p,q,r=b
 return (w*v-x*p-y*q-z*r,w*p+x*v+y*r-z*q,w*q-x*r+y*v+z*p,w*r+x*q-y*p+z*v)
def inv(a): return (a[0],-a[1],-a[2],-a[3])
def prod(xs):
 z=one
 for x in xs:z=mul(z,x)
 return z
def dist(a,b):return math.sqrt(max(0.,2*(1-max(-1.,min(1.,mul(a,inv(b))[0])))))
def chord(a):return dist(a,one)
def angle(a):return math.acos(max(-1.,min(1.,a[0])))
def root(a,L):
 t=angle(a); n=math.sqrt(sum(x*x for x in a[1:]))
 if n<1e-12:return (math.cos(t/L),math.sin(t/L),0.,0.) if a[0]<0 else one
 return (math.cos(t/L),*(math.sin(t/L)*x/n for x in a[1:]))
def randomq():
 a=[rng.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(x*x for x in a))
 return tuple(x/n for x in a)
def strip(bottom,top,left,right):
 L=len(bottom); B=[one]; A=[one]
 for b,a in zip(bottom,top):B.append(mul(B[-1],b));A.append(mul(A[-1],a))
 H=prod((B[-1],right,inv(A[-1]),inv(left)))
 h=root(H,L)
 v=[prod((inv(B[i]),prod([h]*i),left,A[i])) for i in range(L+1)]
 P=[prod((bottom[i],v[i+1],inv(top[i]),inv(v[i]))) for i in range(L)]
 errs=[dist(P[i],prod((inv(B[i]),h,B[i]))) for i in range(L)]
 return max(errs),dist(v[-1],right),max(map(chord,P)),2*math.sin(angle(H)/(2*L))

E=[]
for L in (1,2,3,4,5,7,8):
 for j in range(50):
  r=strip([randomq() for _ in range(L)],[randomq() for _ in range(L)],randomq(),randomq())
  assert max(r[0],r[1],abs(r[2]-r[3]))<1e-6,(L,j,r)
  E.append(r)
for L in (2,3,4,8):
 r=strip([one]*L,[one]*L,one,(-1.,0.,0.,0.))
 assert abs(r[2]-2*math.sin(math.pi/(2*L)))<1e-6
# SU(2) Haar class-angle density is (2/pi)sin(theta)^2.
def ball(e):
 t=2*math.asin(e/2)
 return (t-math.sin(2*t)/2)/math.pi
L=4;t=1.;s=2*math.sin(math.pi/(2*L));eps=(t-s)/3
assert 2*math.sin(math.pi/4)>1 and s<1
qfloor=math.exp(-2)  # κ=1, 1/Z >=1
out={'trials':len(E),'lengths':[1,2,3,4,5,7,8],
 'max_word_error':max(x[0] for x in E),'max_fixed_boundary_error':max(x[1] for x in E),
 'max_minimax_error':max(abs(x[2]-x[3]) for x in E),
 'hostile_H_minus_I':{'L2_minimum':2*math.sin(math.pi/4),'L4_minimum':s},
 'example':{'kappa':1,'t':t,'L':L,'s':s,'epsilon':eps,
 'haar_ball':ball(eps),'floor_probability':(qfloor*ball(eps))**(L-1)},
 'status':'numerical quaternion word tests; no Lean proof or selected-law simulation'}
print(json.dumps(out,indent=2,sort_keys=True))
