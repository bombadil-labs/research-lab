import mpmath as m,json,time,sys
m.mp.dps=int(sys.argv[1]) if len(sys.argv)>1 else 80
L=2*m.log(3); k=2*m.pi/L; ns=list(range(-16,17)); start=time.monotonic()
w=(m.euler+m.log(4*m.pi))/2-m.log((m.exp(L)+1)/(m.exp(L)-1))/2
nodes=[L*i/8 for i in range(9)]
def diag(x,n):
 if not x:return m.mpf(1)/2-1/L
 return (2*m.expm1(x/2)+m.exp(x/2)*(-4*m.sin(k*n*x/2)**2-2*x/L*m.cos(k*n*x)))/(2*m.sinh(x))
def sine(x,n):return k*n/2 if not x else m.exp(x/2)*m.sin(k*n*x)/(2*m.sinh(x))
A=[m.quad(lambda x:diag(x,n),nodes)+2*w for n in range(17)]
S=[m.quad(lambda x:sine(x,n),nodes) if n else m.mpf(0) for n in range(17)]
s=lambda n:m.sign(n)*S[abs(n)]
def q(i,j,x):return 2*(1-x/L)*m.cos(k*i*x) if i==j else -2*x/L*m.cos(k*(i+j)*x/2)*m.sinc(k*(i-j)*x/2)
def entry(i,j):
 arch=A[abs(i)] if i==j else (s(i)-s(j))/(m.pi*(j-i))
 pole=32*L*m.sinh(L/4)**2*(L**2-16*m.pi**2*i*j)/((L**2+16*m.pi**2*i*i)*(L**2+16*m.pi**2*j*j))
 return pole-arch-sum(m.log(p)/m.sqrt(r)*q(i,j,m.log(r)) for r,p in [(2,2),(3,3),(4,2),(5,5),(7,7),(8,2),(9,3)])
W=m.matrix([[entry(i,j) for j in ns] for i in ns]); E,V=m.eigsy(W); v=V[:,0]; print('matrix',time.monotonic()-start,file=sys.stderr,flush=True)
gamma=18*m.pi; h={}; pro={}
for n in [32,64]:
 a=lambda j:m.mpf(j+1)/m.sqrt((2*j+1)*(2*j+3)); J=m.matrix(2*n+1)
 for j in range(2*n):J[j,j+1]=J[j+1,j]=a(j)
 J2=J*J
 F=m.matrix([[gamma**2*J2[2*i,2*j]+(2*i*(2*i+1) if i==j else 0) for j in range(n)] for i in range(n)])
 ev,U=m.eigsy(F); b=U[:,0]; c=U[:,2]; h[n]=c-c[0]/b[0]*b; pro[n]=[str(gamma**2*abs(J2[2*n,2*n-2]*U[n-1,i])) for i in (0,2)]
print('prolate',time.monotonic()-start,file=sys.stderr,flush=True)
def leg(t):
 a=m.mpf(1);b=t;out=[a/m.sqrt(2)]
 for j in range(1,127):
  a,b=b,((2*j+1)*t*b-j*a)/(j+1)
  if (j+1)%2==0:out.append(b*m.sqrt(m.mpf(2*j+3)/2))
 return out
X,Q=m.gauss_quadrature(128,'legendre'); cuts=sorted([-L/2,L/2]+[m.log(m.mpf(3)/j) for j in range(2,9)]); co={s:m.matrix(33,1) for s in ['32','64','constant','gaussian']}
for lo,hi in zip(cuts,cuts[1:]):
 J=int(m.floor(3/m.exp((lo+hi)/2)))
 for node,weight in zip(X,Q):
  x=(lo+hi)/2+(hi-lo)/2*node; u=m.exp(x); wt=weight*(hi-lo)/2; vals={'32':m.mpf(0),'64':m.mpf(0)}
  for j in range(1,J+1):
   p=leg(j*u/3)
   for n in (32,64):vals[str(n)]+=m.fdot(h[n],p[:n])*m.sqrt(u/3)
  vals.update(constant=m.mpf(1),gaussian=m.exp(-(2*x/L)**2)); phase=[m.exp(-1j*k*i*(x+L/2))/m.sqrt(L) for i in ns]
  for s,y in vals.items():
   for i in range(33):co[s][i]+=wt*y*phase[i]
print('projection',time.monotonic()-start,file=sys.stderr,flush=True)
res={}
for s,c in co.items():
 x=c/m.norm(c); rho=m.re((x.H*W*x)[0]);r=m.norm(W*x-rho*x);d=min(abs(E[j]-rho) for j in range(1,33));ov=abs((v.H*x)[0]);res[s]={key:str(value) for key,value in dict(rho=rho,residual=r,separation=d,ratio=r/d,overlap=ov,angle=m.acos(ov)).items()}
print(json.dumps({'precision':m.mp.dps,'gap':str(E[1]-E[0]),'bottom':str(E[0]),'boundary':pro,'rows':res},indent=2))
