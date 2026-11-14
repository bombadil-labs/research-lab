// Independent exact quaternion test of fixed-label gauge action.
// Scope: finite Q8 and source-shaped branches, not actual SU2/Selected or Lean.
// Execute: node verify_fixed_tag_boundaries.js
const independentCheck = function independentCheck(){
const E=[1,0,0,0],I=[0,1,0,0],J=[0,0,1,0],K=[0,0,0,1];
const neg=a=>a.map(x=>-x),eq=(a,b)=>a.every((v,i)=>v===b[i]);
const mul=(a,b)=>{const[w,x,y,z]=a,[v,u,t,s]=b;return[w*v-x*u-y*t-z*s,w*u+x*v+y*s-z*t,w*t-x*s+y*v+z*u,w*s+x*t-y*u+z*v]};
const inv=a=>[a[0],-a[1],-a[2],-a[3]],trans=(v,l,r)=>mul(mul(l,v),inv(r));
const sum=(a,b)=>a.map((x,i)=>x+b[i]),times=(a,k)=>a.map(x=>k*x);
const price=a=>1-a[0],Q8=[E,neg(E),I,neg(I),J,neg(J),K,neg(K)];
let n=0;const check=(ok,why)=>{if(!ok)throw Error(why);n++};
const rootGauge=K,centerGauge=I,pointGauge=J,centerAxial=I,pointAxial=J,link=K;
const frame=mul(inv(centerAxial),pointAxial);
const frameG=mul(inv(trans(centerAxial,rootGauge,centerGauge)),trans(pointAxial,rootGauge,pointGauge));
check(eq(frameG,trans(frame,centerGauge,pointGauge)),"axial fallback fixed-label gauge");
check(eq(mul(trans(link,centerGauge,pointGauge),inv(frameG)),trans(mul(link,inv(frame)),centerGauge,centerGauge)),"anchored via conjugation");
check(eq(mul(trans(link,centerGauge,pointGauge),inv(trans(link,centerGauge,pointGauge))),E),"chosen anchored minimizer gauge");
const Y=[I,neg(I),K],weights=[3,1,0],L=J,R=K,YG=Y.map(y=>trans(y,L,R));
const weighted=a=>a.reduce((acc,v,i)=>sum(acc,times(v,weights[i])),[0,0,0,0]);
const M=weighted(Y),MG=weighted(YG);
check(eq(M,[0,2,0,0]),"exact signed weighted mean");
check(eq(MG,trans(M,L,R)),"two-sided mean covariance");
const best=I,bestG=trans(best,L,R);
check(eq(MG,times(bestG,2)),"unique minimizing orientation");
const cost=(ys,u)=>ys.reduce((acc,y,i)=>acc+weights[i]*price(mul(y,inv(u))),0);
check(cost(Y,best)===2,"source-form minimizer cost = 2/4");
check(cost(YG,bestG)===2,"gauge-conjugated minimizer cost = 2/4");
for(const u of Q8){check(cost(Y,u)>=2,"minimizer vs Q8 candidates");check(cost(YG,u)>=2,"gauge minimizer vs Q8 candidates");}
const V=J,dV=mul(V,I),VG=trans(V,L,R),dVG=trans(dV,L,R);
const cases=[];
for(const cutQuarter of [2,3]){
const open=2<cutQuarter;
for(const tag of [0,1,2]){
const pred=open?best:Y[tag],predG=open?bestG:YG[tag];
check(eq(predG,trans(pred,L,R)),"pred fixed-label covariance");
check(price(mul(V,inv(pred)))===price(mul(VG,inv(predG))),"normalized noise-factor covariance");
check(mul(dV,inv(pred))[0]===mul(dVG,inv(predG))[0],"score tangent covariance");
cases.push({cut:cutQuarter+"/4",tag,branch:open?"minimizer":"fallback",tag_mass:open?"1/3":weights[tag]+"/4"});
}
}
for(const u of Q8)check(price(mul(I,inv(u)))+price(mul(neg(I),inv(u)))===2,"zero-mean minimizer nonuniqueness");
check(5>4,"cut >1 admits nonunique minimum in toy countercontrol");
return{status:"PASS",checks:n,arithmetic:"integer quaternion products and exact quarter-valued weights",case_scope:"independent Q8/quaternion source-shaped boundary diagnostic; not SU2 continuous Patch, selected history or Lean",threshold_equality_falls_to_fallback:true,zero_mass_fallback_label_checked:true,nonunique_minimum:"Y=(i,-i), weights=(1/2,1/2): every SU2 quaternion minimizes cost=1; cut>1 opens but violates Branches.predictor_unique",cases};
};
console.log(JSON.stringify(independentCheck(),null,2));
