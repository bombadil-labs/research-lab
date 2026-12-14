// Independent exact certificate and theorem-boundary checks. Run: node verify.js CONTROL-RESULTS.json
function verify(a){
 const out={rules:0,ringWords:0,certificateCases:0,primalRows:0,dualRows:0,walshCoefficients:0,triangleSites:0,syntheticSignSites:0,syntheticMinimumMargin:Infinity,reflection:0};
 const ck=(b,msg)=>{if(!b)throw Error(msg)};
 const words=n=>Array.from({length:2**n},(_,i)=>i.toString(2).padStart(n,"0"));
 const s=b=>2*Number(b)-1, f=(rule,w)=>2*((rule>>parseInt(w,2))&1)-1, g=(rule,w)=>s(w[1])*f(rule,w);
 const alt=(v)=>v.every((x,i)=>x===v[0]*(-1)**i);
 const ring=(rule,w)=>Array.from(w,(_,i)=>g(rule,w[(i+w.length-1)%w.length]+w[i]+w[(i+1)%w.length]));
 for(const c of a.controls){
  const rule=c.rule;out.rules++;
  let coeff=[],res={};
  for(let mask=0;mask<8;mask++){
   let S=[-1,0,1].filter((_,i)=>mask&(1<<i));
   let num=words(3).reduce((acc,w)=>acc+g(rule,w)*S.reduce((v,j)=>v*s(w[j+1]),1),0);
   if(num){coeff.push({S,num,den:8});if(S.length){let key=S.map(j=>j-S[0]).join(",");res[key]=(res[key]??0)+(-1)**S[0]*num;}}
   out.walshCoefficients++;
  }
  const canon=x=>JSON.stringify(x.map(y=>JSON.stringify(y)).sort());
  ck(canon(coeff)===canon(c.walsh.coef),"Walsh "+rule);
  ck(Object.values(res).every(x=>!x)===c.walsh.local_exact,"Walsh residue "+rule);
  const edges=Array.from({length:8},()=>[]);
  for(const w of words(3)){let z=g(rule,w),u=2*parseInt(w.slice(0,2),2)+(z===1?1:0),v=2*parseInt(w.slice(1),2)+(z===-1?1:0);edges[u].push(v);}
  let memo=Array(8).fill(-1),active=new Set(),cycle=false;
  function dfs(u){if(active.has(u)){cycle=true;return 0}if(memo[u]>=0)return memo[u];active.add(u);let m=0;for(const v of edges[u])m=Math.max(m,1+dfs(v));active.delete(u);return memo[u]=m;}
  let B=Math.max(...edges.map((_,i)=>dfs(i)));ck(cycle===!!c.alternating.alternating_periodic,"cycle "+rule);
  if(!cycle)ck(B===c.alternating.max_alternating_run,"longest run "+rule);
  else {let w=c.alternating.alternating_periodic.ring;ck(w.length%2===0&&alt(ring(rule,w)),"period witness "+rule);}
  for(const p of c.rings){let ne=0,ns=0;for(const w of words(p.n)){let v=ring(rule,w);ne+=Number(v.reduce((a,x,i)=>a+x*(-1)**i,0)!==0);ns+=Number(alt(v));out.ringWords++;
   if(p.n>=6){let z=[...w].map(s),n=z.length,at=(i)=>z[(i+n)%n],fs=Array.from(w,(_,i)=>f(rule,w[(i+n-1)%n]+w[i]+w[(i+1)%n])),F=i=>fs[(i+n)%n];let J=i=>(at(i+1)*F(i)+at(i)*F(i+1))/2,K=i=>-at(i-1)*at(i)*at(i+1)*F(i)/2;for(let i=0;i<n;i++){ck(J(i-1)*at(i-1)+J(i)*at(i+1)+K(i-1)*at(i-2)+K(i+1)*at(i+2)===F(i),"triangle "+rule);out.triangleSites++;}}
  }ck(ne===p.exact_failures&&ns===p.strict_failures,"ring counts "+rule+"/"+p.n);}
  for(const rr of c.radii){let r=rr.r,N=2**(2*r+2),W=words(2*r+3);for(const mode of ["E","S"]){let z=rr[mode];out.certificateCases++;ck(z.vars===N&&z.constraints===W.length*(mode==="E"?2:1),"shape");
    if(z.feasible){ck(z.table_numerators.length===N&&z.denominator>0,"table");for(const w of W){let y=z.table_numerators[parseInt(w.slice(0,-1),2)]+z.table_numerators[parseInt(w.slice(1),2)],q=g(rule,w.slice(r,r+3));ck(mode==="E"?y===z.denominator*q:q*y>=z.denominator,"primal");out.primalRows++;}}
    else{let vec=Array(N).fill(0),rhs=0;for(const d of z.dual){let q=g(rule,d.word.slice(r,r+3));ck(W.includes(d.word)&&[1,-1].includes(d.c),"row");ck(mode==="E"?d.rhs===d.c*q:d.c===q&&d.rhs===1,"dual row valid");vec[parseInt(d.word.slice(0,-1),2)]+=d.c;vec[parseInt(d.word.slice(1),2)]+=d.c;rhs+=d.rhs;out.dualRows++;}ck(vec.every(x=>x===0)&&rhs>0&&rhs===z.rhs_sum,"dual contradiction");}
  }}
 }
 for(const w of words(3)){ck(f(110,w)===f(124,[...w].reverse().join("")),"reflection");out.reflection++;}
 // Synthetic cyclic sign streams only: not claims about additional CA rules or radii.
 for(const w of words(6)){let v=[...w].map(s);if(alt(v))continue;let n=v.length,at=i=>v[(i+n)%n];let L=i=>{let l=1;while(at(i-l)!==at(i-l+1))l++;return l},R=i=>{let l=1;while(at(i+l)!==at(i+l-1))l++;return l};
  let x=i=>at(i)*L(i),two=i=>x(i)+at(i+1)*R(i+1);
  for(let i=0;i<n;i++){let a=at(i)*(x(i-1)+x(i)),b=at(i)*(two(i-1)+two(i));ck(a>=1&&b>=2,"run boundary");out.syntheticSignSites++;out.syntheticMinimumMargin=Math.min(out.syntheticMinimumMargin,a);}
 }
 return out;
}
const a=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8')); console.log(JSON.stringify(verify(a),null,2));
