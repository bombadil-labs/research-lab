import mpmath as m, json, platform, time
from pathlib import Path
# Source: CCM25 v1 (4.2)-(4.4), signed Fourier basis. Direct quadrature,
# no source builder imported, no target data read during construction.
def run(dps):
    m.mp.dps=dps; L=2*m.log(3); k=2*m.pi/L; rho=lambda x:m.exp(x/2)/(2*m.sinh(x)); panels=[0,L/2,L]
    w=(m.euler+m.log(4*m.pi)-m.log((m.exp(L)+1)/(m.exp(L)-1)))/2
    c=m.quad(lambda x:-m.expm1(-x/2)*rho(x) if x else m.mpf(1)/4,panels)
    # Each n has two separately integrated basis coefficients.
    sin={n:m.quad(lambda x:m.sin(k*n*x)*rho(x) if x else k*n/2,panels) for n in range(17)}
    diag={n:2*(w+m.quad(lambda x:((m.cos(k*n*x)-1)-x/L*m.cos(k*n*x)-m.expm1(-x/2))*rho(x) if x else m.mpf(1)/4-1/(2*L),panels)) for n in range(17)}
    def s(n):return sin[abs(n)]*(-1 if n<0 else 1)
    def q(i,j,x):
        if i==j:return 2*(1-x/L)*m.cos(k*i*x)
        return -2*x/L*m.cos(k*(i+j)*x/2)*m.sinc(k*(i-j)*x/2)
    pp=[(2,2),(3,3),(4,2),(5,5),(7,7),(8,2),(9,3)]
    def entry(i,j):
        arch=diag[abs(i)] if i==j else (s(i)-s(j))/(m.pi*(j-i))
        pole=32*L*m.sinh(L/4)**2*(L**2-16*m.pi**2*i*j)/((L**2+16*m.pi**2*i*i)*(L**2+16*m.pi**2*j*j))
        return pole-arch-m.fsum(m.log(p)/m.sqrt(r)*q(i,j,m.log(r)) for r,p in pp)
    out=[]
    for N in (4,8,16):
        ns=list(range(-N,N+1)); d=len(ns); W=m.matrix([[entry(i,j) for j in ns] for i in ns]); ev,V=m.eigsy(W); v=V[:,0]; B=V[:,1:]; delta=m.matrix([[1/m.sqrt(L)]*d]); dv=(delta*v)[0]; xi=v/dv; D=m.diag([k*i for i in ns]); Dp=D-D*xi*delta; G=B.T*(W-ev[0]*m.eye(d))*B; A=B.T*Dp*B
        # Diagonalize G rather than assuming diagonal, and use general eigenvalue solver.
        g,U=m.eigsy(G); R=U*m.diag([m.sqrt(x) for x in g])*U.T; Ri=U*m.diag([1/m.sqrt(x) for x in g])*U.T; H=R*A*Ri; vals,vec=m.eig(H)
        def rel(x,y):return m.norm(x)/max(1,m.norm(y))
        res={'weighted':rel(G*A-A.T*G,G*A),'hermitian':rel(H-H.T,H),'eig':rel(H*vec-vec*m.diag(vals),H),'imaginary':max(abs(m.im(x)) for x in vals),'even':rel(v-m.matrix(list(reversed(list(v)))),v),'kernel':rel(Dp*xi,Dp)}
        cand=sorted([(m.re(x),'quotient') for x in vals if m.re(x)>m.mpf('1e-30')]+[(k*j,'tail') for j in range(N+1,N+7)])[:5]
        out.append(dict(N=N,values=[[m.nstr(x,65),label] for x,label in cand],minimum=m.nstr(ev[0],50),gap=m.nstr(ev[1]-ev[0],50),endpoint=m.nstr(abs(dv),50),condition=m.nstr(g[len(g)-1]/g[0],50),residuals={a:m.nstr(b,12) for a,b in res.items()}));print(dps,N,out[-1]['values'],flush=True)
    return dict(dps=dps,c=m.nstr(c,65),arch0=m.nstr(diag[0],65),results=out)
if __name__=='__main__':
    start=time.monotonic(); out={'python':platform.python_version(),'mpmath':m.__version__,'runs':[run(d) for d in (80,160)]};out['seconds']=time.monotonic()-start;Path(__file__).with_name('INDEPENDENT.json').write_text(json.dumps(out,indent=2)+'\n')
