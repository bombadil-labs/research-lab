import mpmath as m, time, json, sys
from pathlib import Path
P=Path(__file__).parent

def run(dps):
 m.mp.dps=dps;L=2*m.log(3);k=2*m.pi/L;N=16;M=33;tol=m.mpf('1e-30');gamma=18*m.pi;times={};start=time.monotonic()
 def tick(key):
  nonlocal start
  times[key]=time.monotonic()-start;start=time.monotonic();print(dps,key,times[key],flush=True)
 norm=lambda x:m.norm(x,2)
 a0=json.loads((P/f'arrays-{dps}.json').read_text());W=m.matrix([[m.mpf(z) for z in row] for row in a0['W']]);E=m.matrix([m.mpf(z) for z in a0['E']]);v=m.matrix([m.mpf(z) for z in a0['v']]);
 def a(j):return m.mpf(j+1)/m.sqrt((2*j+1)*(2*j+3))
 def b(j):return a(j-1) if j else m.mpf(0)
 def leg(t,n):
  p0=m.mpf(1);p1=t;out=[p0/m.sqrt(2)]
  for j in range(1,2*n-1):
   p0,p1=p1,((2*j+1)*t*p1-j*p0)/(j+1)
   if (j+1)%2==0:out.append(p1*m.sqrt(m.mpf(2*j+3)/2))
  return out
 pro={};checks={}
 for n in (32,64):
  F=m.matrix(n)
  for i in range(n):
   j=2*i;F[i,i]=j*(j+1)+gamma**2*(a(j)**2+b(j)**2)
   if i+1<n:F[i,i+1]=F[i+1,i]=gamma**2*a(j)*a(j+1)
  pairs=[(0,0),(0,1),(2,3),(n-1,n-1),(n-2,n-1)];re=[]
  for i,j in pairs:
   integ=m.quad(lambda t:t*t*m.legendre(2*i,t)*m.legendre(2*j,t)*m.sqrt(m.mpf((4*i+1)*(4*j+1))/4),[-1,0,1]);re.append(abs(integ-(F[i,j]-(2*i*(2*i+1) if i==j else 0))/gamma**2))
  assert max(re)<tol
  ev,U=m.eigsy(F);h0=U[:,0];h4=U[:,2];l0=m.matrix(leg(0,n));h0*=m.sign((l0.T*h0)[0]);h4*=m.sign((l0.T*h4)[0]);I0=m.sqrt(6)*h0[0];I4=m.sqrt(6)*h4[0];assert abs(I0)>tol;h=h4-I4/I0*h0;assert abs(h[0])<tol
  pro[n]=h;checks[n]={'eigenvalues':list(ev[:3]),'recurrence_error':max(re),'zero_integral':m.sqrt(6)*h[0],'I0':I0,'I4':I4,'eigen_residuals':[norm(F*h0-ev[0]*h0),norm(F*h4-ev[2]*h4)],'boundary_residuals':[gamma**2*a(2*n-2)*a(2*n-1)*abs(h0[-1]),gamma**2*a(2*n-2)*a(2*n-1)*abs(h4[-1])]}
 tick('prolate_construction_and_recurrence')
 def project(order):
  X,V=m.gauss_quadrature(order,'legendre');cuts=sorted([-L/2,L/2]+[m.log(m.mpf(3)/j) for j in range(2,9)]);out={str(n):m.matrix(M,1) for n in pro};out.update({s:m.matrix(M,1) for s in ('constant','gaussian')});norms={s:m.mpf(0) for s in out}
  for lo,hi in zip(cuts,cuts[1:]):
   J=int(m.floor(3/m.exp((lo+hi)/2)))
   for node,weight in zip(X,V):
    x=(lo+hi)/2+(hi-lo)/2*node;u=m.exp(x);wt=weight*(hi-lo)/2;vv={n:m.mpf(0) for n in pro}
    for j in range(1,J+1):
     ll=leg(j*u/3,64)
     for n,h in pro.items():vv[n]+=m.fdot(ll[:n],h)
    data={str(n):m.sqrt(u/3)*y for n,y in vv.items()};data.update(constant=m.mpf(1),gaussian=m.exp(-(2*x/L)**2));phase=m.exp(-1j*k*(x+L/2));ph=phase**(-N)/m.sqrt(L)
    for s,y in data.items():norms[s]+=wt*y*y
    for i in range(M):
     for s,y in data.items():out[s][i]+=wt*y*ph
     ph*=phase
  return out,norms
 p1,n1=project(96);tick('projection_96');p2,n2=project(128);tick('projection_128')
 def obs(x):
  assert norm(x)>tol;x=x/norm(x);rho=m.re((x.H*W*x)[0]);r=norm(W*x-rho*x);sep=min(abs(E[j]-rho) for j in range(1,M));ov=abs((v.T*x)[0]);sin=m.sqrt(max(0,1-ov**2));return {'rho':rho,'residual':r,'separation':sep,'overlap':ov,'angle':m.acos(min(1,ov)),'sin':sin,'ratio':r/sep,'parity_defect':norm(x-m.matrix(list(reversed(list(x))))),'imag_norm':norm(m.matrix([m.im(z) for z in x]))}
 observations={s:obs(x) for s,x in p2.items()};tick('residual_angle_certificate');out={'dps':dps,'prolate_checks':checks,'projection_norms':{s:norm(x) for s,x in p2.items()},'quadrature_refinement':{s:norm(p1[s]-p2[s]) for s in p2},'support_projection_loss':{s:n2[s]-norm(x)**2 for s,x in p2.items()},'support_norm_squared':n2,'basis_refinement':norm(p2['32']/norm(p2['32'])-p2['64']/norm(p2['64'])),'observations':observations,'times':times,'coefficients':{s:[[m.re(z),m.im(z)] for z in x] for s,x in p2.items()},'prolate_coefficients':{s:list(x) for s,x in pro.items()}}
 def conv(x):
  if isinstance(x,dict):return {str(k):conv(v) for k,v in x.items()}
  if isinstance(x,(list,tuple)):return [conv(v) for v in x]
  if isinstance(x,(m.mpf,m.mpc)):return str(x)
  return x
 (P/f'projection-{dps}.json').write_text(json.dumps(conv(out),indent=2));return out
if __name__=='__main__':
 for d in map(int,sys.argv[1:] or ['80','160']):run(d)
