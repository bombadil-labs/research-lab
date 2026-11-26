import mpmath as m, json, time
from pathlib import Path
OUT=Path(__file__).resolve().parent

def run(dps):
 m.mp.dps=dps; start=time.monotonic(); L=2*m.log(3); z=m.exp(-2*L); k=2*m.pi/L; rho=lambda x:m.exp(x/2)/(2*m.sinh(x)); primes=[(2,2),(3,3),(4,2),(5,5),(7,7),(8,2),(9,3)]
 cw=m.log((m.exp(L/2)-1)/(m.exp(L/2)+1))/2+m.atan(m.exp(L/2))-m.pi/4+m.euler/2+m.log(8*m.pi)/2
 c=m.quad(lambda x: -m.expm1(-x/2)*rho(x) if x else m.mpf(1)/4,[0,L]); w=(m.euler+m.log(4*m.pi))/2-m.log((m.exp(L)+1)/(m.exp(L)-1))/2
 def coeff(n):
  a=m.mpf(1)/4+1j*m.pi*n/L; H=m.hyp2f1(1,a,a+1,z)/(2*a)
  K=dps+10; lerch=m.fsum(z**j/(a+j)**2 for j in range(K))
  S=m.exp(-L/2)*m.im(H)+m.im(m.digamma(a))/2
  J=-L*m.exp(-L/2)*m.re(H)-m.exp(-L/2)*m.re(lerch)/4+m.re(m.polygamma(1,a))/4
  C=-m.exp(-L/2)*m.re(H)+2*m.exp(-L/2)*m.hyp2f1(m.mpf(1)/4,1,m.mpf(5)/4,z)-m.re(m.digamma(a)-m.digamma(m.mpf(1)/4))/2
  return S/m.pi,J/L,C+cw
 coeffs={n:coeff(n) for n in range(17)}
 def get(n):
  a,b,g=coeffs[abs(n)];return (-a if n<0 else a),b,g
 def q(i,j,x):
  if i==j:return 2*(1-x/L)*m.cos(k*i*x)
  return (m.sin(k*i*x)-m.sin(k*j*x))/(m.pi*(j-i))
 def qind(i,j,x):
  if i==j:return 2*(1-x/L)*m.cos(k*i*x)
  return -2*x/L*m.cos(k*(i+j)*x/2)*m.sinc(k*(i-j)*x/2)
 def arch(i,j):
  a,b,g=get(i);a2,b2,g2=get(j)
  return 2*(g-b) if i==j else (a-a2)/(j-i)
 def pole(i,j):return 32*L*m.sinh(L/4)**2*(L**2-16*m.pi**2*i*j)/((L**2+16*m.pi**2*i*i)*(L**2+16*m.pi**2*j*j))
 def prime(i,j):return m.fsum(m.log(p)/m.sqrt(r)*q(i,j,m.log(r)) for r,p in primes)
 def entry(i,j):return pole(i,j)-arch(i,j)-prime(i,j)
 def integral(i,j):
  q0=2 if i==j else 0
  def fn(x):
   if not x:return m.mpf(q0)/4-1/L
   diff=(-4*m.sin(k*i*x/2)**2-2*x/L*m.cos(k*i*x)) if i==j else qind(i,j,x)
   return (q0*m.expm1(x/2)+m.exp(x/2)*diff)/(2*m.sinh(x))
  nodes=[0,L/4,L/2,3*L/4,L]; nodes2=[L*a/8 for a in range(9)]
  av,ae=m.quad(fn,nodes,error=True); av2,ae2=m.quad(fn,nodes2,error=True)
  pv,pe=m.quad(lambda x:qind(i,j,x)*2*m.cosh(x/2),nodes,error=True)
  pv2,pe2=m.quad(lambda x:qind(i,j,x)*2*m.cosh(x/2),nodes2,error=True)
  qerr=max(abs(q(i,j,x)-2/L*m.quad(lambda t:m.cos(k*((j-i)*t+i*x)),[x,L])) for x in [L/7,L/3]+[m.log(r) for r,p in primes])
  return max(abs(arch(i,j)-av2-q0*w),abs(pole(i,j)-pv2),qerr),max(ae,ae2,pe,pe2,abs(av-av2),abs(pv-pv2)),abs(arch(i,j)-av2-q0*w),abs(pole(i,j)-pv2),qerr
 def norm(x):return m.norm(x,2) if isinstance(x,m.matrix) else abs(x)
 def rel(x,*ys):return norm(x)/max([m.mpf(1)]+[norm(y) for y in ys])
 def vecstr(x):return [m.nstr(y,dps) for y in x]
 def matstr(x):return [vecstr(x[i,:]) for i in range(x.rows)]
 results=[]; matrices={}; checked={}
 for N in [4,8,16]:
  ns=list(range(-N,N+1)); M=len(ns); pairs=[(0,0),(0,1),(1,1),(1,-1),(N,N),(N,N-1)]
  for ij in pairs:
   if ij not in checked:checked[ij]=integral(*ij)
  err=max(checked[ij][0] for ij in pairs); qe=max(checked[ij][1] for ij in pairs)
  if err>m.mpf('1e-30'):raise ValueError(f'entry error {N} {err}, details {checked}')
  W=m.matrix([[entry(i,j) for j in ns] for i in ns]); literal=W-2*c*m.eye(M)
  E,Q=m.eigsy(W); e=E[0]; xi=Q[:,0]; B=Q[:,1:]; delta=m.matrix([[1/m.sqrt(L)]*M]); d=(delta*xi)[0]; gap=E[1]-e; refl=m.matrix(list(reversed(list(xi))))
  if abs(d)<m.mpf('1e-30') or gap<m.mpf('1e-30') or norm(xi-refl)>m.mpf('1e-30'):raise ValueError('bottom gate')
  xi=xi/d; D=m.diag([k*n for n in ns]); Dp=D-(D*xi)*delta; T=W-e*m.eye(M); A=B.T*Dp*B; G=B.T*T*B
  ge,U=m.eigsy(G); assert ge[0]>0; R=U*m.diag([m.sqrt(x) for x in ge])*U.T; Ri=U*m.diag([1/m.sqrt(x) for x in ge])*U.T; H=R*A*Ri
  errors={'W_sym':rel(W-W.T,W),'W_eigenpair':rel(W*Q-Q*m.diag(E),W),'bottom_even':rel(xi-m.matrix(list(reversed(list(xi)))),xi),'Dprime_kernel':rel(Dp*xi,Dp),'T_kernel':rel(T*xi,T),'B_orthogonality':rel(B.T*B-m.eye(M-1)),'weighted_adjoint':rel(G*A-A.T*G,G*A),'similarity_hermitian':rel(H-H.T,H),'sqrt_metric':rel(R*R-G,G)}
  S=m.diag([m.mpf(2) if j%2 else m.mpf('0.5') for j in range(M-1)]); Si=S**-1; A2=Si*A*S; G2=S.T*G*S
  errors['changed_metric_adjoint']=rel(G2*A2-A2.T*G2,G2*A2);errors['changed_coordinate_action']=rel(A*S-S*A2,A*S)
  P=m.matrix([[1,1],[0,1]]); K=P**-1*m.diag([1,3])*P; Gk=P.T*P
  errors['known_metric_pair']=rel(Gk*K-K.T*Gk,Gk*K)
  if max(errors.values())>m.mpf('1e-30'):raise ValueError(f'metric failure {errors}')
  vals,V=m.eig(H); ev=m.diag(vals); errors['spectral_eigenpair']=rel(H*V-V*ev,H);errors['imaginary_eigenvalue']=max(abs(m.im(x)) for x in vals)
  if max(errors.values())>m.mpf('1e-30'):raise ValueError('eigen gate')
  El,Ql=m.eigsy(literal); errors['literal_scalar_quotient']=rel((literal-El[0]*m.eye(M))-T,T); errors['literal_bottom_angle']=min(norm(Ql[:,0]-Q[:,0]),norm(Ql[:,0]+Q[:,0])); assert max(errors.values())<m.mpf('1e-30')
  allpos=sorted([(m.re(v),'quotient') for v in vals if m.re(v)>m.mpf('1e-30')]+[(k*j,'tail') for j in range(N+1,N+7)],key=lambda x:x[0])[:5]
  results.append({'N':N,'errors':{x:m.nstr(y,8) for x,y in errors.items()},'entry_error':m.nstr(err,8),'quad_estimate':m.nstr(qe,8),'entry_details':{str(ij):[m.nstr(a,8) for a in checked[ij]] for ij in pairs},'gap':m.nstr(gap,45),'endpoint':m.nstr(abs(d),45),'metric_min':m.nstr(ge[0],45),'metric_condition':m.nstr(ge[len(ge)-1]/ge[0],45),'euclidean_adjoint_defect':m.nstr(rel(A-A.T,A),12),'euclidean_changed_defect':m.nstr(rel(A2-A2.T,A2),12),'candidates':[[m.nstr(v,65),label] for v,label in allpos]})
  matrices[str(N)]={'W':matstr(W),'B':matstr(B),'T':matstr(T),'A':matstr(A),'G':matstr(G),'H':matstr(H),'eps':m.nstr(e,dps),'xi':vecstr(xi),'Dprime':matstr(Dp),'spectrum':vecstr(sorted(m.re(v) for v in vals))}
  print('completed',dps,N,'time',time.monotonic()-start,flush=True)
  (OUT/f'matrices-{dps}.json').write_text(json.dumps(matrices,separators=(',',':')))
  (OUT/f'partial-{dps}.json').write_text(json.dumps(results,indent=2))
 return {'dps':dps,'seconds':time.monotonic()-start,'c':m.nstr(c,65),'cw_error':m.nstr(abs(c+w-cw),8),'results':results,'coefficients':{str(n):vecstr(v) for n,v in coeffs.items()}}
if __name__=='__main__':
 out=[]
 for p in [80,160]:
  out.append(run(p)); (OUT/'build-output.json').write_text(json.dumps(out,indent=2))
