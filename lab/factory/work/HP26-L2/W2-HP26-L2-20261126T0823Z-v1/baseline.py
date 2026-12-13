# HP26 L2 exact-setting revalidation, adapted from pinned P1 build.py; N=16 only.
import mpmath as m, json, time, hashlib, sys
from pathlib import Path
P=Path(__file__).parent

def run(dps):
 m.mp.dps=dps;start=time.monotonic();times={};L=2*m.log(3);k=2*m.pi/L;z=m.exp(-2*L);N=16;ns=list(range(-N,N+1));M=len(ns);tol=m.mpf('1e-30');primes=[(2,2),(3,3),(4,2),(5,5),(7,7),(8,2),(9,3)]
 def tick(s):
  nonlocal start
  times[s]=time.monotonic()-start;start=time.monotonic();print(dps,s,times[s],flush=True)
 norm=lambda x:m.norm(x,2)
 rel=lambda x,*ys:norm(x)/max([m.mpf(1)]+[norm(y) for y in ys])
 cw=m.log((m.exp(L/2)-1)/(m.exp(L/2)+1))/2+m.atan(m.exp(L/2))-m.pi/4+m.euler/2+m.log(8*m.pi)/2
 c=m.quad(lambda x:-m.expm1(-x/2)*m.exp(x/2)/(2*m.sinh(x)) if x else m.mpf(1)/4,[0,L]);w=(m.euler+m.log(4*m.pi))/2-m.log((m.exp(L)+1)/(m.exp(L)-1))/2
 def coeff(n):
  a=m.mpf(1)/4+1j*m.pi*n/L;H=m.hyp2f1(1,a,a+1,z)/(2*a);lerch=m.fsum(z**j/(a+j)**2 for j in range(dps+10));S=m.exp(-L/2)*m.im(H)+m.im(m.digamma(a))/2;J=-L*m.exp(-L/2)*m.re(H)-m.exp(-L/2)*m.re(lerch)/4+m.re(m.polygamma(1,a))/4;C=-m.exp(-L/2)*m.re(H)+2*m.exp(-L/2)*m.hyp2f1(m.mpf(1)/4,1,m.mpf(5)/4,z)-m.re(m.digamma(a)-m.digamma(m.mpf(1)/4))/2;return S/m.pi,J/L,C+cw
 cs={n:coeff(n) for n in range(N+1)}
 def get(n):
  a,b,g=cs[abs(n)];return (-a if n<0 else a),b,g
 def q(i,j,x):return 2*(1-x/L)*m.cos(k*i*x) if i==j else (m.sin(k*i*x)-m.sin(k*j*x))/(m.pi*(j-i))
 def qi(i,j,x):return 2*(1-x/L)*m.cos(k*i*x) if i==j else -2*x/L*m.cos(k*(i+j)*x/2)*m.sinc(k*(i-j)*x/2)
 def arch(i,j):
  a,b,g=get(i);aa,bb,gg=get(j);return 2*(g-b) if i==j else (a-aa)/(j-i)
 def pole(i,j):return 32*L*m.sinh(L/4)**2*(L**2-16*m.pi**2*i*j)/((L**2+16*m.pi**2*i*i)*(L**2+16*m.pi**2*j*j))
 def entry(i,j):return pole(i,j)-arch(i,j)-m.fsum(m.log(p)/m.sqrt(r)*q(i,j,m.log(r)) for r,p in primes)
 W=m.matrix([[entry(i,j) for j in ns] for i in ns]);tick('raw_matrix');E,Q=m.eigsy(W);e=E[0];v=Q[:,0];B=Q[:,1:];delta=m.matrix([[1/m.sqrt(L)]*M]);d=(delta*v)[0];gap=E[1]-e;assert abs(d)>=tol and gap>=tol and norm(v-m.matrix(list(reversed(list(v)))) )<=tol
 tick('reference_eigensolve_gap');xi=v/d;D=m.diag([k*n for n in ns]);Dp=D-(D*xi)*delta;T=W-e*m.eye(M);A=B.T*Dp*B;G=B.T*T*B;ge,U=m.eigsy(G);assert ge[0]>0;R=U*m.diag([m.sqrt(x) for x in ge])*U.T;Ri=U*m.diag([1/m.sqrt(x) for x in ge])*U.T;H=R*A*Ri
 errs={'W_sym':rel(W-W.T,W),'W_eigenpair':rel(W*Q-Q*m.diag(E),W),'bottom_even':rel(xi-m.matrix(list(reversed(list(xi)))),xi),'Dprime_kernel':rel(Dp*xi,Dp),'T_kernel':rel(T*xi,T),'B_orthogonality':rel(B.T*B-m.eye(M-1)),'weighted_adjoint':rel(G*A-A.T*G,G*A),'similarity_hermitian':rel(H-H.T,H),'sqrt_metric':rel(R*R-G,G)}
 S=m.diag([m.mpf(2) if j%2 else m.mpf('0.5') for j in range(M-1)]);Si=S**-1;A2=Si*A*S;G2=S.T*G*S;errs['changed_metric_adjoint']=rel(G2*A2-A2.T*G2,G2*A2);errs['changed_coordinate_action']=rel(A*S-S*A2,A*S);J=m.matrix([[1,1],[0,1]]);K=J**-1*m.diag([1,3])*J;Gk=J.T*J;errs['known_metric_pair']=rel(Gk*K-K.T*Gk,Gk*K)
 vals,V=m.eig(H);errs['spectral_eigenpair']=rel(H*V-V*m.diag(vals),H);errs['imaginary_eigenvalue']=max(abs(m.im(x)) for x in vals);literal=W-2*c*m.eye(M);El,Ql=m.eigsy(literal);errs['literal_scalar_quotient']=rel(literal-El[0]*m.eye(M)-T,T);errs['literal_bottom_angle']=min(norm(Ql[:,0]-v),norm(Ql[:,0]+v));assert max(errs.values())<tol
 tick('quotient_validation');detail={}
 for i,j in [(0,0),(0,1),(1,1),(1,-1),(N,N),(N,N-1)]:
  q0=2 if i==j else 0
  def fn(x):
   if not x:return m.mpf(q0)/4-1/L
   diff=(-4*m.sin(k*i*x/2)**2-2*x/L*m.cos(k*i*x)) if i==j else qi(i,j,x)
   return (q0*m.expm1(x/2)+m.exp(x/2)*diff)/(2*m.sinh(x))
  nodes=[L*a/4 for a in range(5)];nodes2=[L*a/8 for a in range(9)];av,ae=m.quad(fn,nodes,error=True);av2,ae2=m.quad(fn,nodes2,error=True);pv,pe=m.quad(lambda x:qi(i,j,x)*2*m.cosh(x/2),nodes,error=True);pv2,pe2=m.quad(lambda x:qi(i,j,x)*2*m.cosh(x/2),nodes2,error=True);qerr=max(abs(q(i,j,x)-2/L*m.quad(lambda t:m.cos(k*((j-i)*t+i*x)),[x,L])) for x in [L/7,L/3]+[m.log(r) for r,p in primes]);detail[str((i,j))]=[abs(arch(i,j)-av2-q0*w),abs(pole(i,j)-pv2),qerr,max(ae,ae2,pe,pe2,abs(av-av2),abs(pv-pv2))];assert max(detail[str((i,j))][:3])<=tol
 tick('independent_entries');candidates=sorted([(m.re(a),'quotient') for a in vals if m.re(a)>tol]+[(k*j,'tail') for j in range(N+1,N+7)])[:5]
 def conv(x):
  if isinstance(x,dict):return {str(k):conv(v) for k,v in x.items()}
  if isinstance(x,(list,tuple)):return [conv(v) for v in x]
  if isinstance(x,(m.mpf,m.mpc)):return str(x)
  return x
 Wstr=[[str(W[i,j]) for j in range(M)] for i in range(M)]; arr={'W':Wstr,'E':list(E),'v':list(v)}; (P/f'arrays-{dps}.json').write_text(json.dumps(conv(arr)))
 out={'dps':dps,'gap':gap,'endpoint':abs(d),'metric_condition':ge[len(ge)-1]/ge[0],'metric_min':ge[0],'entry_details':detail,'setting_errors':errs,'candidates':candidates,'arch_shift_check':abs(c+w-cw),'times':times,'W_sha256':hashlib.sha256(json.dumps(Wstr).encode()).hexdigest()};(P/f'baseline-{dps}.json').write_text(json.dumps(conv(out),indent=2));return out
if __name__=='__main__':
 for d in map(int,sys.argv[1:] or ['80','160']):run(d)
