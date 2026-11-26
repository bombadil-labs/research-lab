// Independent bounded review of DT26-T2; node review.js TABLES.json
function reconstruct(input){
 const checks=[]; const X=Array.from({length:64},(_,i)=>i);
 for(const rule of [30,204]){
  const old=input.find(row=>row.rule===rule); const local=[...Array(8)].map((_,j)=>Math.floor(rule/2**j)%2);
  const bit=(x,i)=>Math.floor(x/2**(5-(i+6)%6))%2;
  const E=X.map(x=>X.slice(0,6).reduce((acc,i)=>2*acc+local[4*bit(x,i-1)+2*bit(x,i)+bit(x,i+1)],0));
  const D=X.map(x=>X.slice(0,6).reduce((acc,i)=>2*acc+Number(bit(x,i)!==bit(x,i+1)),0));
  const pre=X.map(y=>X.filter(x=>E[x]===y));const U=pre.map(a=>a.length===1?a[0]:-1);
  const step=(x,a)=>a==="E"?E[x]:U[x]; const answer=(x,w)=>{for(let i=0;i<w.length;i++){x=step(x,w[i]);if(x===-1)return "undefined:"+(i+1)}return "D:"+D[x]};
  // Independent word-equivalence rather than the target's successor-signature implementation.
  let words=[""],front=[""],p0=X.map(x=>X.find(y=>D[y]===D[x])),partitions=[p0],splits=[],round=0;
  while(true){
   round++;front=front.flatMap(w=>["E","U"].map(a=>w+a));words=words.concat(front);
   const answers=X.map(x=>words.map(w=>answer(x,w)));
   const p=X.map(x=>X.find(y=>answers[x].every((v,j)=>v===answers[y][j])));
   const prev=partitions.at(-1);if(p.every((v,i)=>v===prev[i]))break;
   for(const x of X)for(let y=x+1;y<64;y++)if(prev[x]===prev[y]&&p[x]!==p[y]){
    const k=words.findIndex((w,j)=>answers[x][j]!==answers[y][j]);splits.push({x,y,round,word:words[k],answers:[answers[x][k],answers[y][k]]});
   }
   partitions.push(p);if(round>=64)throw Error("unexpected bound");
  }
  const P=partitions.at(-1),DG=X.map(x=>X.find(y=>D[y]===D[x]&&(U[y]!==-1)===(U[x]!==-1)));
  const pairList=(p)=>X.flatMap(x=>X.filter(y=>x<y&&p[x]===p[y]).map(y=>[x,y]));
  const successor=(p,x,a)=>step(x,a)===-1?-1:p[step(x,a)];
  function candidate(p){let bad={E:[],U:[]};for(const [x,y] of pairList(p))for(const a of ["E","U"]){let v=successor(p,x,a),w=successor(p,y,a);if(v!==w)bad[a].push({x,y,kind:v===-1||w===-1?"domain":"successor",answers:[v,w]})}let labels=new Set(p).size;return {labels,bits:Math.ceil(Math.log2(labels)),bad};}
  let safe=X.filter(x=>X.filter(y=>D[y]===D[x]).every(y=>U[x]>=0&&U[y]>=0&&D[U[x]]===D[U[y]]));
  const safeTransitions=safe.map(x=>({x,E:E[x],U:U[x],E_in_safe:safe.includes(E[x]),U_in_safe:safe.includes(U[x])}));
  const quotient=X.filter(x=>P[x]===x).map(x=>({block:x,D:D[x],E:successor(P,x,"E"),U:successor(P,x,"U")}));
  const computed={rule,n:6,E,D,U,pre,partitions,counts:partitions.map(p=>new Set(p).size),splits,stablePairs:pairList(P).length,quotient,safeTransitions,candidates:{D:candidate(p0),DG:candidate(DG),stable:candidate(P),full:candidate(X)},actionReads:round*128,transitionConstruction:384,predecessorInsertions:64,quotientRows:quotient.length};
  const canonical=x=>JSON.stringify(x,(_,v)=>v&&typeof v==="object"&&!Array.isArray(v)?Object.fromEntries(Object.keys(v).sort().map(k=>[k,v[k]])):v);
  let fieldMatches=Object.fromEntries(Object.entries(computed).map(([k,v])=>[k,canonical(v)===canonical(old[k])]));
  const stablePairs=pairList(P).map(([x,y])=>({states:[x,y],predecessorCounts:[pre[x].length,pre[y].length],E:[E[x],E[y]],U:[U[x],U[y]]}));
  checks.push({rule,fieldMatches,allDeterministicFieldsMatch:Object.values(fieldMatches).every(Boolean),counts:computed.counts,shortestWords:splits.reduce((a,b)=>(a[b.word]=(a[b.word]||0)+1,a),{}),stablePairs,safeCount:safe.length,definedCount:U.filter(x=>x>=0).length,safeClosed:safeTransitions.every(t=>t.E_in_safe&&t.U_in_safe),candidates:Object.fromEntries(Object.entries(computed.candidates).map(([k,v])=>[k,{labels:v.labels,bits:v.bits,E:v.bad.E.length,U:v.bad.U.length,Udomain:v.bad.U.filter(x=>x.kind==="domain").length}])),reportedTiming:{constructionMs:old.constructionMs,validationMs:old.validationMs},wordDepthChecked:round});
 }
 return checks;
}
const fs=require('node:fs'); const rows=JSON.parse(fs.readFileSync(process.argv[2],'utf8')); const result=reconstruct(rows); console.log(JSON.stringify(result,null,2)); if(!result.every(c=>c.allDeterministicFieldsMatch))process.exitCode=1;
