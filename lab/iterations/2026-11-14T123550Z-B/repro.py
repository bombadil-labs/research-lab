#!/usr/bin/env python3
"""Four-field source-shaped SU(2) PathActions.kept test, NOT History.Selected.

Only a homogeneous zero-walk curvature row and the unsymmetrized principal
reference action are evaluated. See CHECKPOINT.md for scope and source pins.
"""
import json, math
from pathlib import Path
N,T,R,D,L,B=501,0.5,120.0,0.5,0.01,1.0
OR=(0,0,0,0); FAR=(100,0,0,0); TH=0.1
ONE=(1.,0.,0.,0.); MINUS=(-1.,0.,0.,0.)
def qm(x,y):
    a,b,c,d=x; e,f,g,h=y
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def qi(x): return (x[0],-x[1],-x[2],-x[3])
def step(x,k,z=1):
    y=list(x); y[k]=(y[k]+z)%N; return tuple(y)
def trace(U,x,k): return U.get((x,k),ONE)
def hol(U,x,i,j):
    return qm(qm(qm(trace(U,x,i),trace(U,step(x,i),j)),qi(trace(U,step(x,j),i))),qi(trace(U,x,j)))
def cd(q): return math.sqrt(max(0,2*(1-q[0])))
def cr2(q): return sum(z*z for z in q[1:])
def dis(x,y): return max(min((a-b)%N,(b-a)%N) for a,b in zip(x,y))
def faces(U):
    S=set()
    for x,k in U:
        for j in range(4):
            if k!=j:
                S.add((x,*sorted((k,j))))
                S.add((step(x,j,-1),*sorted((k,j))))
    return [(x,i,j,h) for x,i,j in S if cd(h:=hol(U,x,i,j))>1.e-12]
def stats(local,remote):
    U={}
    if local: U[(OR,0)]=(math.cos(TH),math.sin(TH),0.,0.)
    if remote: U[(FAR,1)]=MINUS
    ff=faces(U); gate=0.; clipped=0.; opened=[]
    for x,i,j,h in ff:
        s=cd(h)
        clipped+=D*s*s/2 if s<=T else L*T*s
        good=all(cd(v)<=T*math.exp(dis(x,y)/R) for y,a,b,v in ff)
        if cr2(h)>1.e-12: opened.append(good)
        if good: gate+=(1-D)*cr2(h)/2
    return dict(nontrivial_faces=len(ff),gate=gate,clipped=clipped,principal=B*(clipped+gate),noncentral_gate_states=opened)
def delta(x): return x['11']-x['10']-x['01']+x['00']
assert D>0 and 0<L<D/16 and R>0 and T<=1 and R*0.1>=12
assert abs(D+(1-D)-1)<1e-14   # source metric_zero, one zero-walk row per plaquette axis
out={a+b:stats(a=='1',b=='1') for a in '01' for b in '01'}
dg=delta({k:v['gate'] for k,v in out.items()})
dc=delta({k:v['clipped'] for k,v in out.items()})
dp=delta({k:v['principal'] for k,v in out.items()})
assert [out[x]['nontrivial_faces'] for x in ('00','10','01','11')]==[0,6,6,12]
assert all(out['10']['noncentral_gate_states']) and not any(out['11']['noncentral_gate_states'])
assert abs(dc)<1e-12 and abs(dg+1.5*math.sin(TH)**2)<1e-12 and abs(dp-B*dg)<1e-12
result={'type':'source-shaped 4D SU2 reference action, ONE principal channel, not selected history',
 'side':N,'threshold':T,'relaxation':R,'direct':D,'linear':L,'beta':B,
 'local_link':list(OR)+[0],'remote_link':list(FAR)+[1],
 'local_angle':TH,'remote_value':'-I','distance_in_site_linf':dis(OR,FAR),
 'gate_radius_in_site_units':R*math.log(2/T),'cases':out,
 'mixed_gate':dg,'mixed_clipped':dc,'mixed_reference':dp,
 'expected_gate':-1.5*math.sin(TH)**2,'passed':True,
 'limitations':['no constructed Selected/complete Rep','no exact-cover gas or regular sector',
 'signed-channel average not executed','kinematic finite check, not physical covariance or Lean']}
Path(__file__).with_name('checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
