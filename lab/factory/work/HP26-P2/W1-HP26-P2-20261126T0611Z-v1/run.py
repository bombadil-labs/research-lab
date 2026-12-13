import mpmath as m, json, hashlib, time, sys
from pathlib import Path
OUT=Path(__file__).resolve().parent
CASES=[('full12',12,'full'),('full13',13,'full'),('full14',14,'full'),('omit13',14,'omit13'),('omitall',14,'omitall'),('reverse14',14,'reverse')]
PAIRS=[(0,0),(0,1),(1,1),(1,-1),(16,16),(16,15)]
ALL=[(2,2),(3,3),(4,2),(5,5),(7,7),(8,2),(9,3),(11,11),(13,13)]
def norm(x):return m.norm(x,2) if isinstance(x,m.matrix) else abs(x)
def rel(x,*ys):return norm(x)/max([m.mpf(1)]+[norm(y) for y in ys])
def run(dps,name,cut,mode):
 m.mp.dps=dps;start=time.monotonic();L=m.log(cut);z=m.exp(-2*L);k=2*m.pi/L;rho=lambda x:m.exp(x/2)/(2*m.sinh(x));primes=[(r,p) for r,p in ALL if r<=cut and not(mode=='omit13' and p==13) and mode!='omitall']
 if mode=='reverse':primes.reverse()
 cw=m.log((m.exp(L/2)-1)/(m.exp(L/2)+1))/2+m.atan(m.exp(L/2))-m.pi/4+m.euler/2+m.log(8*m.pi)/2
 c=m.quad(lambda x:-m.expm1(-x/2)*rho(x) if x else m.mpf(1)/4,[0,L]);w=(m.euler+m.log(4*m.pi))/2-m.log((m.exp(L)+1)/(m.exp(L)-1))/2
 def coeff(n):
  a=m.mpf(1)/4+1j*m.pi*n/L;H=m.hyp2f1(1,a,a+1,z)/(2*a);lerch=m.fsum(z**j/(a+j)**2 for j in range(dps+10))
  S=m.exp(-L/2)*m.im(H)+m.im(m.digamma(a))/2
  J=-L*m.exp(-L/2)*m.re(H)-m.exp(-L/2)*m.re(lerch)/4+m.re(m.polygamma(1,a))/4
  C=-m.exp(-L/2)*m.re(H)+2*m.exp(-L/2)*m.hyp2f1(m.mpf(1)/4,1,m.mpf(5)/4,z)-m.re(m.digamma(a)-m.digamma(m.mpf(1)/4))/2
  return S/m.pi,J/L,C+cw
 coeffs={n:coeff(n) for n in range(17)}
 def get(n):
  a,b,g=coeffs[abs(n)];return (-a if n<0 else a),b,g
 def q(i,j,x):
  if x==L:return m.mpf(0)
  if i==j:return 2*(1-x/L)*m.cos(k*i*x)
  return (m.sin(k*i*x)-m.sin(k*j*x))/(m.pi*(j-i))
 def qind(i,j,x):
  if x==L:return m.mpf(0)
  if i==j:return 2*(1-x/L)*m.cos(k*i*x)
  return -2*x/L*m.cos(k*(i+j)*x/2)*m.sinc(k*(i-j)*x/2)
 def arch(i,j):
  a,b,g=get(i);a2,b2,g2=get(j);return 2*(g-b) if i==j else (a-a2)/(j-i)
 def pole(i,j):return 32*L*m.sinh(L/4)**2*(L**2-16*m.pi**2*i*j)/((L**2+16*m.pi**2*i*i)*(L**2+16*m.pi**2*j*j))
 def prime(i,j):return m.fsum(m.log(p)/m.sqrt(r)*q(i,j,m.log(r)) for r,p in primes)
 def entry(i,j):return pole(i,j)-arch(i,j)-prime(i,j)
 def integral(i,j):
  q0=2 if i==j else 0
  def fn(x):
   if not x:return m.mpf(q0)/4-1/L
   diff=(-4*m.sin(k*i*x/2)**2-2*x/L*m.cos(k*i*x)) if i==j else qind(i,j,x)
   return (q0*m.expm1(x/2)+m.exp(x/2)*diff)/(2*m.sinh(x))
  nodes=[L*a/4 for a in range(5)];nodes2=[L*a/8 for a in range(9)]
  av,ae=m.quad(fn,nodes,error=True);av2,ae2=m.quad(fn,nodes2,error=True)
  pv,pe=m.quad(lambda x:qind(i,j,x)*2*m.cosh(x/2),nodes,error=True);pv2,pe2=m.quad(lambda x:qind(i,j,x)*2*m.cosh(x/2),nodes2,error=True)
  xs=[L/7,L/3]+[m.log(r) for r,p in primes]
  direct=lambda x:2/L*m.quad(lambda t:m.cos(k*((j-i)*t+i*x)),[x,L])
  qerr=max(abs(q(i,j,x)-direct(x)) for x in xs)
  dp=m.fsum(m.log(p)/m.sqrt(r)*direct(m.log(r)) for r,p in primes)
  return [abs(arch(i,j)-av2-q0*w),abs(pole(i,j)-pv2),qerr,abs(prime(i,j)-dp),abs(entry(i,j)-(pv2-av2-q0*w-dp)),max(ae,ae2,pe,pe2,abs(av-av2),abs(pv-pv2))]
 def s(x,n=None):return m.nstr(x,n or dps)
 def vs(x):return [s(y) for y in x]
 def ms(x):return [vs(x[i,:]) for i in range(x.rows)]
 N=16;ns=list(range(-N,N+1));M=len(ns);tol=m.mpf('1e-30')
 checks={str(ij):integral(*ij) for ij in PAIRS};err=max(max(v[:5]) for v in checks.values());qe=max(v[5] for v in checks.values());entry_seconds=time.monotonic()-start
 W=m.matrix([[entry(i,j) for j in ns] for i in ns]);literal=W-2*c*m.eye(M)
 E,Q=m.eigsy(W);e=E[0];unit=Q[:,0];B=Q[:,1:];delta=m.matrix([[1/m.sqrt(L)]*M]);d=(delta*unit)[0];gap=E[1]-e;refl=m.matrix(list(reversed(list(unit))));parity=norm(unit-refl)
 errors={'W_sym':rel(W-W.T,W),'W_eigenpair':rel(W*Q-Q*m.diag(E),W),'bottom_even':parity,'cw_error':abs(c+w-cw),'endpoint_overlap':max(abs(q(i,j,L)) for i,j in PAIRS),'entry_error':err}
 T=W-e*m.eye(M);El,Ql=m.eigsy(literal);errors['literal_scalar_quotient']=rel((literal-El[0]*m.eye(M))-T,T);errors['literal_bottom_angle']=min(norm(Ql[:,0]-unit),norm(Ql[:,0]+unit))
 reasons=[]
 if err>tol or qe>tol or max(errors.values())>tol:reasons.append('entry/symmetry/eigenpair/parity/scalar gate')
 if abs(d)<tol:reasons.append('endpoint normalization unresolved')
 if gap<tol:reasons.append('P1 absolute gap gate')
 raw={'W':ms(W),'E':vs(E),'unit':vs(unit),'T':ms(T)};candidates=[];cond=None;minmetric=None;euclid=None
 if not reasons:
  xi=unit/d;D=m.diag([k*n for n in ns]);Dp=D-(D*xi)*delta;A=B.T*Dp*B;G=B.T*T*B
  ge,U=m.eigsy(G);minmetric=ge[0];cond=ge[len(ge)-1]/ge[0]
  if ge[0]<=0:reasons.append('nonpositive quotient metric')
  else:
   R=U*m.diag([m.sqrt(x) for x in ge])*U.T;Ri=U*m.diag([1/m.sqrt(x) for x in ge])*U.T;H=R*A*Ri
   errors.update({'Dprime_kernel':rel(Dp*xi,Dp),'T_kernel':rel(T*xi,T),'B_orthogonality':rel(B.T*B-m.eye(M-1)),'weighted_adjoint':rel(G*A-A.T*G,G*A),'similarity_hermitian':rel(H-H.T,H),'sqrt_metric':rel(R*R-G,G)})
   S=m.diag([m.mpf(2) if j%2 else m.mpf('0.5') for j in range(M-1)]);Si=S**-1;A2=Si*A*S;G2=S.T*G*S
   errors['changed_metric_adjoint']=rel(G2*A2-A2.T*G2,G2*A2);errors['changed_coordinate_action']=rel(A*S-S*A2,A*S)
   P=m.matrix([[1,1],[0,1]]);K=P**-1*m.diag([1,3])*P;Gk=P.T*P;errors['known_metric_pair']=rel(Gk*K-K.T*Gk,Gk*K);euclid=rel(A-A.T,A)
   raw.update({'B':ms(B),'A':ms(A),'G':ms(G),'H':ms(H),'xi':vs(xi),'Dprime':ms(Dp)})
   if max(errors.values())>tol:reasons.append('metric gate')
   else:
    vals,V=m.eig(H);errors['spectral_eigenpair']=rel(H*V-V*m.diag(vals),H);errors['imaginary_eigenvalue']=max(abs(m.im(x)) for x in vals);raw['spectrum']=vs(sorted(m.re(v) for v in vals))
    if max(errors.values())>tol:reasons.append('spectral gate')
    else:
     ordered=sorted([(m.re(v),'quotient') for v in vals if m.re(v)>tol]+[(k*j,'tail') for j in range(N+1,N+7)],key=lambda x:x[0]);candidates=[[s(v,65),label] for v,label in ordered[:5]];raw['ordered_positive']=[[s(v),label] for v,label in ordered]
 rawbytes=json.dumps(raw,separators=(',',':'),sort_keys=True).encode();(OUT/f'{name}-{dps}-raw.json').write_bytes(rawbytes)
 result={'name':name,'cut':cut,'dps':dps,'prime_powers':primes,'nonzero_prime_powers':[r for r,p in primes if r<cut],'L':s(L,40),'k':s(k,40),'c':s(c,40),'w':s(w,40),'raw_sha256':hashlib.sha256(rawbytes).hexdigest(),'raw_bytes':len(rawbytes),'Wnorm':s(norm(W),40),'min':s(e,40),'gap':s(gap,40),'endpoint':s(abs(d),40),'metric_min':s(minmetric,40) if minmetric is not None else None,'metric_condition':s(cond,40) if cond is not None else None,'euclidean_defect':s(euclid,12) if euclid is not None else None,'errors':{a:s(b,8) for a,b in errors.items()},'entry_details':{a:[s(x,8) for x in b] for a,b in checks.items()},'quad_estimate':s(qe,8),'gate_failures':reasons,'candidates':candidates,'seconds':time.monotonic()-start,'entry_seconds':entry_seconds}
 (OUT/f'{name}-{dps}-summary.json').write_text(json.dumps(result,sort_keys=True));print(name,dps,'seconds',result['seconds'],'fail',reasons,'gap',s(gap,6),'min',s(e,6),'first',candidates[:1],flush=True)
 return result
if __name__=='__main__':
 for dps in (80,160):
  if len(sys.argv)>1 and dps!=int(sys.argv[1]):continue
  for name,cut,mode in CASES:run(dps,name,cut,mode)
