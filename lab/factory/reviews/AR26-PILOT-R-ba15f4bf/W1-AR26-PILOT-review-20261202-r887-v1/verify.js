function verify(d){
 let errors=[],stages=0,witnesses=0,scores=0,partitionRows=0,cases=[];
 for(const c of d.cases){
  const {rule,n,N}=c,S=Array.from({length:N},(_,x)=>x),bits=x=>Array.from({length:n},(_,i)=>Math.floor(x/2**i)%2),word=b=>b.reduce((a,v,i)=>a+v*2**i,0);
  const e=S.map(x=>{const b=bits(x);return word(b.map((v,i)=>Math.floor(rule/2**(4*b[(i+n-1)%n]+2*v+b[(i+1)%n]))%2))});
  const D=S.map(x=>x^e[x]),F=S.map(x=>D[e[x]]),G=S.map(x=>F[x]^e[D[x]]);
  const A={D,future1:F,future2:S.map(x=>F[e[x]]),G,state:S,constant:S.map(()=>0),"adjacent-parity":S.map(x=>{const b=bits(x);return word(b.map((v,i)=>v^b[(i+1)%n]))}),"birth-mask":S.map(x=>word(bits(x).map((v,i)=>(1-v)*bits(e[x])[i]))),"pair-product":S.map(x=>{const b=bits(x);return word(b.map((v,i)=>v*b[(i+1)%n]))}),"two-step-change":S.map(x=>x^e[e[x]])};
  let a=D.slice(),passes=0;
  while(true){let m=new Map(),b=S.map(x=>{const k=[a[x],a[e[x]]].join(":");if(!m.has(k))m.set(k,m.size);return m.get(k)});passes++;const done=m.size===new Set(a).size;a=b;if(done)break;} A["stable-class"]=a;
  const eq=(q,r)=>{let m=new Map(),v=new Map();for(const x of S){if((m.has(q[x])&&m.get(q[x])!==r[x])||(v.has(r[x])&&v.get(r[x])!==q[x]))return false;m.set(q[x],r[x]);v.set(r[x],q[x])}return true};
  if(!eq(S.map(x=>[D[x],F[x]].join(",")),S.map(x=>[D[x],G[x]].join(","))))errors.push([rule,n,"G equivalence"]);partitionRows+=N;
  for(const strategy of c.strategies)for(const st of strategy.stages){
    const q=S.map(x=>st.keys.map(k=>A[k][x]).join(",")),groups=new Map();
    for(const x of S){if(!groups.has(q[x]))groups.set(q[x],[]);groups.get(q[x]).push(x)}
    let pairs=[],seed=true,allPairs=0;
    for(const xs of groups.values()){let by=new Map();allPairs+=xs.length*(xs.length-1)/2;for(const x of xs){if(D[x]!==D[xs[0]])seed=false;const k=q[e[x]];if(!by.has(k))by.set(k,[]);by.get(k).push(x)}const ys=[...by.values()];for(let i=0;i<ys.length;i++)for(let j=i+1;j<ys.length;j++)for(const x of ys[i])for(const y of ys[j])pairs.push([x,y])}
    stages++;if(groups.size!==st.attained||pairs.length!==st.violations||seed!==st.seed_preserved||st.closed!==(pairs.length===0))errors.push([rule,n,st.label,"status"]);
    if(st.witness){witnesses++;let w=st.witness;if(q[w.x]!==q[w.y]||q[e[w.x]]===q[e[w.y]]||w.Ex!==e[w.x]||w.Ey!==e[w.y]||w.Q!==q[w.x]||w.QEx!==q[e[w.x]]||w.QEy!==q[e[w.y]])errors.push([rule,n,st.label,"witness"])}else if(pairs.length)errors.push([rule,n,st.label,"missing witness"]);
    if(st.scores){for(const [k,v] of Object.entries(st.scores)){scores++;if(pairs.filter(([x,y])=>A[k][x]!==A[k][y]).length!==v)errors.push([rule,n,k,"score"])}let best=Object.keys(st.scores).sort((a,b)=>st.scores[b]-st.scores[a]||a.localeCompare(b))[0];if(st.selected!==(st.scores[best]?best:null))errors.push([rule,n,"tie"])}
    if(strategy.name==="stable"&&st.refinement_passes!==passes)errors.push([rule,n,"passes"]);
  }
  const get=k=>c.strategies.find(s=>s.name===k),g=get("guided"),fixed=get("fixed"),delta=Object.fromEntries(Object.keys(g.total_cost).map(k=>[k,g.total_cost[k]-fixed.total_cost[k]]));
  const same=JSON.stringify(g.stages.at(-1).keys)===JSON.stringify(fixed.stages.at(-1).keys);
  const K=g.stages.at(-1).keys,stableEqual=eq(S.map(x=>K.map(k=>A[k][x]).join(",")),a.map(String));
  cases.push({rule,n,states:N,seedClasses:get("seed").stages[0].attained,seedViolations:get("seed").stages[0].violations,guidedClasses:g.stages.at(-1).attained,stableClasses:new Set(a).size,futureClosed:get("future").stages.map(x=>x.closed),sameFinalKeys:same,stableEqual,delta});
 }
 return {cases,stages,witnesses,scores,partitionRows,errors};
}
// Pass parsed pinned PILOT-DATA.json to verify(data); actual tool replay output in CHECKS.json.
