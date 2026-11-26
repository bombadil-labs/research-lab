import mpmath as m,json,time,sys,platform
from pathlib import Path
# Independent W3 P1 defining-integral approach, no target code imported.
def run(dps,cut):
 m.mp.dps=dps; L=m.log(cut); k=2*m.pi/L; rho=lambda x:m.exp(x/2)/(2*m.sinh(x)); panels=[L*j/4 for j in range(5)]
 w=(m.euler+m.log(4*m.pi)-m.log((m.exp(L)+1)/(m.exp(L)-1)))/2
 sin=[m.quad(lambda x:m.sin(k*n*x)*rho(x) if x else k*n/2,panels) for n in range(17)]
 diag=[2*(w+m.quad(lambda x:(-2*m.sin(k*n*x/2)**2-x/L*m.cos(k*n*x)-m.expm1(-x/2))*rho(x) if x else m.mpf(1)/4-1/(2*L),panels)) for n in range(17)]
 ns=list(range(-16,17)); M=len(ns); J=m.matrix([[int(i+j==M-1) for j in range(M)] for i in range(M)])
 def s(n):return sin[abs(n)]*(-1 if n<0 else 1)
 def q(i,j,x):
  if i==j:return 2*(1-x/L)*m.cos(k*i*x)
  return -2*x/L*m.cos(k*(i+j)*x/2)*m.sinc(k*(i-j)*x/2)
 def arch(i,j):return diag[abs(i)] if i==j else (s(i)-s(j))/(m.pi*(j-i))
 def pole(i,j):return 32*L*m.sinh(L/4)**2*(L**2-16*m.pi**2*i*j)/((L**2+16*m.pi**2*i*i)*(L**2+16*m.pi**2*j*j))
 base=m.matrix([[pole(i,j)-arch(i,j) for j in ns] for i in ns]); pp=[]
 for p in range(2,cut+1):
  if any(p%j==0 for j in range(2,int(p**.5)+1)):continue
  r=p
  while r<cut:
   pp.append((r,p));r*=p
 pp.sort()
 terms=[(r,p,m.matrix([[m.log(p)/m.sqrt(r)*q(i,j,m.log(r)) for j in ns] for i in ns])) for r,p in pp]
 out={}; mats={}
 for mode in (['full','omit13','omitall','reverse'] if cut==14 else ['full']):
  ts=[t for t in terms if not(mode=='omit13' and t[1]==13) and mode!='omitall'];ts=ts[::-1] if mode=='reverse' else ts
  W=m.matrix([[base[i,j]-m.fsum(t[2][i,j] for t in ts) for j in range(M)] for i in range(M)]);ev,V=m.eigsy(W); v=V[:,0]; T=W-ev[0]*m.eye(M); endpoint=abs(m.fsum(v)/m.sqrt(L)); gap=ev[1]-ev[0]
  fmt=lambda x:m.nstr(x,45)
  name=mode+str(cut) if mode in ('full','reverse') else mode
  out[name]={'minimum':fmt(ev[0]),'gap':fmt(gap),'endpoint':fmt(endpoint),'Wnorm':fmt(m.norm(W)),'even_defect':fmt(m.norm(v-J*v)),'odd_defect':fmt(m.norm(v+J*v)),'reflection_commutator':fmt(m.norm(W*J-J*W)),'eigen_residual':fmt(m.norm(W*v-ev[0]*v)),'prime_powers':[t[:2] for t in ts], 'gate':{'gap':gap>m.mpf('1e-30'),'even':m.norm(v-J*v)<m.mpf('1e-30'),'endpoint':endpoint>m.mpf('1e-30')}}
  mats[name]=(W,T,v)
 if cut==14:
  for name,(W,T,v) in mats.items():
   a,b,u=mats['full14'];out[name].update(delta_W=fmt(m.norm(W-a)),delta_T=fmt(m.norm(T-b)),abs_inner=fmt(abs((u.T*v)[0])))
 return out
if __name__=='__main__':
 dps,cut=map(int,sys.argv[1:]); start=time.monotonic();out={'dps':dps,'cut':cut,'cases':run(dps,cut),'mpmath':m.__version__,'python':platform.python_version()};out['seconds']=time.monotonic()-start;Path(__file__).with_name(f'independent-{dps}-{cut}.json').write_text(json.dumps(out,indent=2));print(json.dumps(out),flush=True)
