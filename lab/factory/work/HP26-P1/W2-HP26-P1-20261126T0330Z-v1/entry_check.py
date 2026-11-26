import mpmath as mp, json, time

def run(dps):
    mp.mp.dps=dps; L=2*mp.log(3); z=mp.exp(-2*L)
    rho=lambda x: mp.exp(x/2)/(2*mp.sinh(x))
    # Stable evaluation of the two possible c integrands, using expm1.
    c_needed=mp.quad(lambda x: -mp.expm1(-x/2)*rho(x) if x else mp.mpf(1)/4,[0,L])
    c_print_integrand=mp.quad(lambda x: -mp.expm1(-x/2)/(2*mp.sinh(x)) if x else mp.mpf(1)/4,[0,L])
    c_print_closed=mp.log(mp.exp(L/2)+1)+(-2*mp.log(mp.exp(L)+1)-mp.pi-mp.log(4))/4+mp.atan(mp.exp(L/2))
    w=(mp.euler+mp.log(4*mp.pi))/2-mp.log((mp.exp(L)+1)/(mp.exp(L)-1))/2
    cw_print=mp.log((mp.exp(L/2)-1)/(mp.exp(L/2)+1))/2+mp.atan(mp.exp(L/2))-mp.pi/4+mp.euler/2+mp.log(8*mp.pi)/2
    # n=0 avoids all trig/sign ambiguity; direct defining integral (3.15) from overlap q=2(L-x)/L.
    def direct(x):
        if not x: return mp.mpf(1)/2-1/L
        return (2*mp.expm1(x/2)-2*x/L*mp.exp(x/2))/(2*mp.sinh(x))
    defining=2*w+mp.quad(direct,[0,L])
    beta=mp.re(mp.polygamma(1,mp.mpf(1)/4))/4-mp.exp(-L/2)*mp.re(mp.lerchphi(z,2,mp.mpf(1)/4))/4-L*mp.exp(-L/2)*mp.re(2*mp.hyp2f1(1,mp.mpf(1)/4,mp.mpf(5)/4,z))
    beta/=L
    gamma_print=c_needed+cw_print
    literal=2*gamma_print-2*beta
    corrected=2*(c_needed+w)-2*beta
    vals=locals(); keys=['c_needed','c_print_integrand','c_print_closed','w','cw_print','beta','defining','literal','corrected']
    return {k:mp.nstr(vals[k],dps-8) for k in keys}|{'literal_minus_defining':mp.nstr(literal-defining,dps-8),'corrected_minus_defining':mp.nstr(corrected-defining,12),'mpmath':mp.__version__,'dps':dps}
if __name__=='__main__':
    start=time.monotonic(); rows=[run(d) for d in (80,160)]; print(json.dumps({'rows':rows,'wall_seconds':time.monotonic()-start},indent=2))
