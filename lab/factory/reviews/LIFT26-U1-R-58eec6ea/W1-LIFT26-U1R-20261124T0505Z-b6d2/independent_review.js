// Independent exact review. Run: node independent_review.js
// Rank is computed on short *state rows*, not source's packed truth-table columns.
function evolve(s,n,r){
  let z=0;
  for(let i=0;i<n;i++){
    let idx=4*((s>>((i+n-1)%n))&1)+2*((s>>i)&1)+((s>>((i+1)%n))&1);
    z+=((r>>idx)&1)*2**i;
  }
  return z;
}
function p(s,n){let out=0;for(let i=0;i<n/2;i++)out+=(((s>>(2*i))^(s>>(2*i+1)))&1)*2**i;return out;}
function d(s,n){return s^((s>>1)|((s&1)<<(n-1)));}
function rank(rows,width){
  let a=rows.slice(),k=0;
  for(let j=0;j<width;j++){
    let i=a.findIndex((x,i)=>i>=k&&((x>>j)&1));
    if(i<0)continue;
    [a[k],a[i]]=[a[i],a[k]];
    for(let i=k+1;i<a.length;i++)if((a[i]>>j)&1)a[i]^=a[k];
    k++;
  }
  return k;
}
function test(r,n){
  let N=2**n,m=n/2,S=Array.from({length:N},(_,i)=>i);
  let fine=S.slice(),coarse=S.map(s=>p(s,n)),packed=S.map(()=>0);
  let ranks=[],zeros=[],individual=[],twoScale=[],cores=[];
  let f2=S.slice(),c2=S.map(s=>p(p(s,n),m));
  let der=rank(S.map(s=>d(evolve(s,n,r),n)^evolve(d(s,n),n,r)),n);
  for(let t=1;t<=4;t++){
    fine=fine.map(s=>evolve(s,n,r));coarse=coarse.map(s=>evolve(s,m,r));
    f2=f2.map(s=>evolve(s,n,r));c2=c2.map(s=>evolve(s,m/2,r));
    let defect=fine.map((s,i)=>p(s,n)^coarse[i]);
    for(let i=0;i<N;i++)packed[i]|=defect[i]<<((t-1)*m);
    let core=S.filter(s=>packed[s]===0);
    cores.push(core);
    ranks.push(rank(packed,t*m));zeros.push(core.length);individual.push(defect.filter(x=>x===0).length);
    twoScale.push(f2.filter((s,i)=>p(p(s,n),m)===c2[i]).length);
  }
  // Recurrence K_(t+1)=K_1 intersect E^(-1)(K_t).
  for(let t=0;t<3;t++){
    let a=new Set(cores[t]),b=cores[0].filter(s=>a.has(evolve(s,n,r)));
    if(JSON.stringify(b)!==JSON.stringify(cores[t+1]))throw Error("recurrence");
  }
  const core=cores[1],coreSet=new Set(core);
  if(!core.every(s=>coreSet.has(evolve(s,n,r))))throw Error("not invariant");
  let obs=[new Map(),new Map(),new Map()];
  for(let s of S){
    let a=evolve(s,n,r),b=evolve(a,n,r),c=evolve(b,n,r),x=p(a,n),y=p(b,n)*2**m+p(c,n);
    [x,2*x+(p(s,n)&1),2*x+(a&1)].forEach((o,j)=>{
      if(!obs[j].has(o))obs[j].set(o,new Map());
      let v=obs[j].get(o);v.set(y,(v.get(y)||0)+1);
    });
  }
  return {r,n,ranks,zeros,individual,twoScale,der,core,forwardClosed:true,score:obs.map(v=>Array.from(v.values()).reduce((a,x)=>a+Math.max(...x.values()),0)),labels:obs.map(v=>v.size)};
}
console.log(JSON.stringify([8,12].flatMap(n=>[54,90,110].map(r=>test(r,n))),null,2));