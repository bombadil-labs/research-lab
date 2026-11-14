#!/usr/bin/env python3
"""Exact finite exact-cover controls and source-geometry smoke tests.

This is a combinatorial control, not a Lean proof of History.Selected.
Source locality/inventory rules are modeled literally; the source-specific
quantitative estimate remains a written mathematical theorem conditional on
Selected and the standard SU(2) central-defect evaluations.
"""
from fractions import Fraction
from dataclasses import dataclass
from itertools import combinations, product
from math import exp, floor, log
import json
from pathlib import Path

@dataclass(frozen=True)
class Label:
    name: str
    inventory: frozenset
    support: frozenset
    coefficient: Fraction
    def __post_init__(self):
        assert self.inventory and self.inventory <= self.support

def interval(a,b): return frozenset(range(a,b+1))

def gas(labels, flags, region=None):
    """Sum of nonzero exact-cover disjoint-support family weights; K permit embedded."""
    flags=frozenset(flags)
    allowed = [l for l in labels if (region is None or l.support <= region) and
               (l.support & flags) == l.inventory]
    total=Fraction(int(len(flags)==0),1)
    # iterate only subsets up to <=#flags; all inventories nonempty
    for k in range(1,min(len(allowed),len(flags))+1):
        for combo in combinations(allowed,k):
            inv=frozenset()
            supp=frozenset()
            valid=True
            for l in combo:
                if inv & l.inventory or supp & l.support:
                    valid=False;break
                inv |= l.inventory
                supp |= l.support
            if valid and inv==flags:
                prod=Fraction(1)
                for l in combo: prod *= l.coefficient
                total += prod
    return total

def gas_short(labels, flags, A, B, L):
    if flags <= A:
        return gas(labels,flags,frozenset(y for x in A for y in range(x-L,x+L+1)))
    if flags <= B:
        return gas(labels,flags,frozenset(y for x in B for y in range(x-L,x+L+1)))
    DA=frozenset(y for x in A for y in range(x-L,x+L+1))
    DB=frozenset(y for x in B for y in range(x-L,x+L+1))
    return gas([l for l in labels if l.support <= DA or l.support <= DB],flags)

def construct(R, signed=False):
    # distance between two disjoint three-site inventories is R.
    a=(1,2,3); b=(R+3,R+4,R+5)
    A=frozenset(a); B=frozenset(b)
    labs=[]
    for x in a+b:
        labs.append(Label(f'single-{x}',frozenset({x}),frozenset({x}),Fraction(1,30)))
    labs += [Label('A-all',A,interval(a[0],a[-1]),Fraction(1,20)),
             Label('B-all',B,interval(b[0],b[-1]),Fraction(1,20)),
             Label('A-pair',frozenset(a[:2]),interval(a[0],a[1]),Fraction(-1 if signed else 1,40)),
             Label('B-pair',frozenset(b[:2]),interval(b[0],b[1]),Fraction(1,40))]
    for name,inv,supp in [
        ('A-to-B-without-inventory',frozenset({a[1]}),interval(a[1],b[0])),
        ('B-to-A-without-inventory',frozenset({b[1]}),interval(a[-1],b[1])),
        ('cross-pair',frozenset({a[1],b[1]}),interval(a[1],b[1])),
        ('cross-all',A|B,interval(a[0],b[-1])),
    ]:
        labs.append(Label(name, inv, supp, Fraction(1,100*(2**len(supp)))))
    return A,B,labs

def weighted_budget_bound(labels,sigma=0.3):
    """Connected interval supports => coverNumber_B <= |support|, B>=1."""
    sites=set.union(*(set(l.support) for l in labels))
    budget={x:sum(float(abs(l.coefficient))*exp(sigma*len(l.support)) for l in labels if x in l.support) for x in sites}
    return max(budget.values())

def check_exact_cover():
    results=[]
    w=0.4; sigma=0.3; Bball=1
    for R in (8,12,20,30):
        for signed in (False,True):
            A,B,labels=construct(R,signed)
            fA,fB=len(A),len(B); f=fA+fB
            L=(R-1)//2
            GA,GB,GAB=(gas(labels,fset) for fset in (A,B,A|B))
            ZA=gas_short(labels,A,A,B,L)
            ZB=gas_short(labels,B,A,B,L)
            ZAB=gas_short(labels,A|B,A,B,L)
            assert ZAB==ZA*ZB, ('short gas does not factor', R,signed,ZAB,ZA*ZB)
            q=exp(-sigma*max(L-2*Bball,0)/(4*Bball+2))
            MA=w*(1+w)**(fA-1); MB=w*(1+w)**(fB-1)
            DA=fA*w*(1+w)**(fA-1)*q
            DB=fB*w*(1+w)**(fB-1)*q
            DAB=f*w*(1+w)**(f-1)*q
            lhs=abs(float(GAB-GA*GB))
            rhs=DAB+DA*MB+MA*DB
            assert lhs <= rhs+1e-15
            assert abs(float(GA-ZA))<=DA+1e-15
            assert abs(float(GB-ZB))<=DB+1e-15
            assert abs(float(GAB-ZAB))<=DAB+1e-15
            measured_w=weighted_budget_bound(labels,sigma)
            assert measured_w < w, ('KBound upper check',measured_w,w)
            assert GA>0 and GB>0 and GAB>0
            # Hypothetical Selected one-link bound, S=2,kappa=4: e^(S-2kappa).
            S=2; kappa=4
            floor_local=exp(S-2*kappa)
            assert float(GA)>floor_local and float(GB)>floor_local
            epsilon=rhs/(floor_local**2)
            relative=abs(float(GAB/(GA*GB)-1))
            assert relative <= epsilon+1e-12
            results.append({'distance':R,'signed':signed,'n_labels':len(labels),'L':L,
                'max_weighted_site_budget':measured_w,'G_A':float(GA),'G_B':float(GB),
                'G_AB':float(GAB),'short_factorization_exact':True,
                'absolute_error':lhs,'proven_error_cap':rhs,
                'log_cross_ratio':log(float(GAB/(GA*GB))),
                'relative_error':relative,'conditional_relative_cap':epsilon})
    return results

def central_flags(n,edge):
    """4d fundamental SU(2) centre-link plaquette holonomies. All computations exact."""
    origin, direction=edge
    def plus(x,d):
        z=list(x); z[d]=(z[d]+1)%n;return tuple(z)
    def changed(a,d): return a==origin and d==direction
    pflags=set(); n_bad=0
    # only faces within distance 1 of edge needed, but brute force at n=12/20 okay
    for start in product(range(n),repeat=4):
        for i,j in combinations(range(4),2):
            sign=(int(changed(start,i))+int(changed(plus(start,i),j))
                 +int(changed(plus(start,j),i))+int(changed(start,j)))%2
            if sign:
                n_bad+=1
                pflags.update((start,plus(start,i),plus(start,j),plus(plus(start,i),j)))
    return frozenset(pflags),n_bad

def check_su2_flags():
    n=12;origin=(2,2,2,2)
    def distance(x,y):
        return max(min(abs(a-b),n-abs(a-b)) for a,b in zip(x,y))
    A,pA=central_flags(n,(origin,0))
    B,pB=central_flags(n,((7,7,7,7),0))
    assert pA==pB==6 and len(A)==len(B)==14
    R=min(distance(a,b) for a in A for b in B)
    assert len(A&B)==0 and R>=3
    return {'n':n,'bad_plaquettes_each':pA,'flag_sites_each':len(A),
      'flag_distance':R,'disjoint':True}

def check_background_cavity():
    """Extensive background: exact-cover KBound plus uniform flag-toggling
    ratios do NOT imply distance-decaying conditional log interactions.
    This is abstract source-shaped flag data, not a Selected SU2 law.
    """
    s=Fraction(1,20)
    sigma=0.3; w=0.1
    rows=[]
    for R in (4,8,12,20,40,80):
        sites=frozenset(range(R+2))
        mid=frozenset(range(1,R+1))
        A=frozenset({0}); B=frozenset({R+1})
        bridge=s**len(sites)
        def g(F):
            F=frozenset(F)
            return s**len(F)*(2 if F==sites else 1)
        G0,GA,GB,GAB=[g(F) for F in (mid,mid|A,mid|B,sites)]
        ratio=GAB*G0/(GA*GB)
        assert ratio==2
        # Source's coverNumber_B of a connected line interval <= size.
        # Weighted per-site budget <= e^(sigma) s + e^(sigma*length) bridge.
        conservative=exp(sigma)*float(s)+exp(sigma*len(sites))*float(bridge)
        assert conservative<w
        # Every ONE SITE flag toggle (arbitrary other flags) changes G by
        # precisely s or 2s; this is a uniform analogue of local finite-energy.
        if R<=12:
            for bits in product((0,1),repeat=len(sites)-1):
                off=frozenset(x for x,b in zip(range(1,R+2),bits) if b)
                q=g(off|{0})/g(off)
                assert q==s or q==2*s
        # A mock reference action of 2 per endpoint and kappa=4 would be
        # compatible with the (two endpoint) output-link log-ratio gate.
        mock_noise_single_min=exp(-2)*float(s)
        mock_noise_single_max=exp(-2)*float(2*s)
        assert exp(-8)<mock_noise_single_min<=mock_noise_single_max<exp(8)
        # Normalize the full 2^(R+2) abstract flag model. This shows
        # that persistent *worst-case conditional log interaction* need not
        # imply persistent UNCONDITIONAL endpoint covariance.
        nsites=R+2
        Z=(1+s)**nsites + bridge
        qmix=bridge/Z
        pbase=s/(1+s)
        unconditional_cov=qmix*(1-qmix)*(1-pbase)**2
        assert unconditional_cov>0
        rows.append({'separation_R':R+1,'background_flags':R,
            'unconditional_endpoints_covariance':float(unconditional_cov),
            'conditional_background_log_cross_ratio':log(2),
            'local_singleton_weight':str(s),'bridge_weight':str(bridge),
            'KBound_upper_per_site':conservative,
            'G0':str(G0),'GA':str(GA),'GB':str(GB),'GAB':str(GAB),
            'exact_relative_cross_ratio':str(ratio),
            'log_cross_ratio':log(float(ratio)),
            'all_one_site_flag_toggle_ratios_in':[str(s),str(2*s)],
            'warning':'Not a full valid selected YM trajectory, and flag toggling is not literally a single SU2 output link.'})
    return rows

def check_geometric_background():
    """Actual 4D SU2 centre-link flag SETS along a path; source-shaped
    singleton/bridge covers with extensive intervening flags. Demonstrates
    fixed log cross-ratio despite exact local one-link noise ratio checks.
    This is NOT a full Selected history or a translation-invariant Moves proof.
    """
    base=(4,4,4,4)
    base_flags,n_bad=central_flags(12,(base,0))
    assert n_bad==6 and len(base_flags)==14
    offsets=frozenset(tuple(((v[i]-base[i]+6)%12)-6 for i in range(4)) for v in base_flags)
    assert all(-2<=v<=2 for offset in offsets for v in offset)
    s=Fraction(1,20); sigma=0.3; w=0.1
    rows=[]
    for count in (2,4,8,12):
        n=4*(count+5)
        origin=(4,n//2,n//2,n//2)
        centers=[(origin[0]+4*i,*origin[1:]) for i in range(count+2)]
        sets=[]
        for c in centers:
            sets.append(frozenset(tuple((c[i]+d[i])%n for i in range(4)) for d in offsets))
        assert all(len(S)==14 for S in sets)
        assert all(not sets[i].intersection(sets[j]) for i in range(len(sets)) for j in range(i+1,len(sets)))
        F0=frozenset().union(*sets[1:-1])
        FA=F0|sets[0]
        FB=F0|sets[-1]
        FAB=FA|sets[-1]
        assert len(FAB)==14*(count+2)
        support=set(FAB)
        for x in range(centers[0][0],centers[-1][0]+1):
            support.add((x,*origin[1:]))
        def near(u,v):return max(min(abs(a-b),n-abs(a-b)) for a,b in zip(u,v))<=1
        visited={next(iter(support))}; pending=list(visited)
        while pending:
            v=pending.pop()
            for u in support-visited:
                if near(u,v):visited.add(u);pending.append(u)
        assert visited==support, ('bridge not connected',count)
        bridge=s**len(FAB)
        # c_B(support) <= support cardinality for any connected set.
        max_site_cost=float(s)*exp(sigma)+float(bridge)*exp(sigma*len(support))
        assert max_site_cost<w
        G0=s**len(F0)
        GA=s**len(FA)
        GB=s**len(FB)
        GAB=2*s**len(FAB)
        ratio=GAB*G0/(GA*GB)
        assert ratio==2
        R=min(max(min(abs(a-b),n-abs(a-b)) for a,b in zip(x,y)) for x in sets[0] for y in sets[-1])
        # mock S defect increment 2, kappa=30, source one-link ratio gate:
        v_ratio_A=exp(-2)*float(s**14)
        v_ratio_AB_given_A=2*v_ratio_A
        assert exp(-60)<v_ratio_A<v_ratio_AB_given_A<exp(60)
        rows.append({'background_centre_links':count,'torus_side':n,
          'endpoint_flag_separation':R,'background_flag_count':len(F0),
          'total_flag_count':len(FAB),'bridge_support_size':len(support),
          'connected_bridge':True,'weighted_site_budget_upper':max_site_cost,
          'log_cross_ratio':log(float(ratio)),'cross_ratio_exact':str(ratio),
          'center_defect_one_link_ratio_mock':v_ratio_A,
          'conditional_on_selected':False})
    return rows

def check_annealed_flag_set_geometry():
    """The 56-link local-good witness for a 4D flagged site, tested on tori.
    Formal probability estimate uses conditional independence of actual source
    output noise; this script only checks exact geometry and ball constants.
    """
    from math import asin,sin,pi,log
    results=[]
    for n in (4,8,12,16):
        def plus(x,d,k=1):
            v=list(x);v[d]=(v[d]+k)%n;return tuple(v)
        def patch(x):
            edges=set();vertices=set();faces=set()
            for i,j in combinations(range(4),2):
                for si,sj in product((0,-1),repeat=2):
                    base=plus(plus(x,i,si),j,sj)
                    a=plus(base,i);b=plus(base,j)
                    faces.add((base,i,j))
                    vertices.update((base,a,b,plus(a,j)))
                    edges.update(((base,i),(base,j),(a,j),(b,i)))
            return edges,vertices,faces
        x=(0,0,0,0)
        Ex,Vx,Px=patch(x)
        assert len(Ex)==56 and len(Px)==24 and len(Vx)==33
        assert all(max(min((q_i-x_i)%n,(x_i-q_i)%n) for q_i,x_i in zip(q,x))<=1 for q in Vx)
        if n>=8:
            y=(3,0,0,0)
            Ey,_,_=patch(y)
            assert not Ex & Ey
        results.append({'torus_side':n,'plaquettes_incident':len(Px),
           'local_links_for_flat_witness':len(Ex),'local_vertices':len(Vx),
           'tested_disjoint_radius_1_patches':n>=8})
    # For fundamental SU(2), chord(g)=2sin(theta/2),
    # Haar(theta in [0,pi]) = 2/pi sin(theta)^2 dtheta.
    # b(u)=P_H(chord(g)<u)=(theta-sin(theta)cos(theta))/pi.
    examples=[]
    for t,kappa in ((1.,1.),(.5,2.),(.2,2.)):
        u=t/8
        theta=2*asin(u/2)
        h=(theta-sin(theta)*__import__('math').cos(theta))/pi
        assert 0<h<1
        logrho=56*(-2*kappa+log(h))
        examples.append({'threshold':t,'kappa':kappa,'one_link_ball_Haar':h,
                         'log10_rho_min':logrho/log(10),'r':56,
                         'note':'rho=(exp(-2*kappa)*b(t/8))^56; extremely weak but positive'})
    return {'geometry':results,'rho_examples':examples,
            'greedy_separation_3_packing_cost_in_4D':5**4,
            'inequality':'P(Y subset flags) <= (1-rho)^(|Y|/625) <= exp(-rho*|Y|/625)'}

if __name__=='__main__':
    output={'method':'Exact rational cover identities, conservative exponential support budgets, and exact SU2 centre-face flag enumeration',
            'controls':check_exact_cover(),'su2_centre':check_su2_flags(),
            'background_cavity_controls':check_background_cavity(),
            'real_su2_flag_background_controls':check_geometric_background(),
            'annealed_flag_set_geometry':check_annealed_flag_set_geometry(),
            'note':'No Selected existence, continuum statement, or Lean compilation. The one-link lower bound is conditional on a genuine selected history.'}
    outpath=Path(__file__).with_name('verification.json')
    outpath.write_text(json.dumps(output,indent=2))
    print('PASS',len(output['controls']),'cover controls,',len(output['background_cavity_controls']),'abstract background controls,',len(output['real_su2_flag_background_controls']),'geometric SU2-flag controls;',output['su2_centre'])
    for row in output['controls']:
        if not row['signed']:
            print('R=',row['distance'],'gasA=',round(row['G_A'],7),'log_cross=',round(row['log_cross_ratio'],12),'err=',row['absolute_error'])
    print('Local-good geometry',output['annealed_flag_set_geometry']['geometry']);print('Saved',outpath)
