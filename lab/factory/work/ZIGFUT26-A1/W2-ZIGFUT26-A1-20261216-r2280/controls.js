// Exact F2 bitmask controls; run node controls.js
const controls = function controls(){
 const assert=(b,msg)=>{if(!b)throw Error(msg)};
 const edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3],[4,5],[4,6],[5,6]];
 const edgeBit=(i,j)=>1<<edges.findIndex(([a,b])=>a===Math.min(i,j)&&b===Math.max(i,j));
 const tri=([i,j,k])=>edgeBit(i,j)^edgeBit(i,k)^edgeBit(j,k);
 const face={t:tri([0,1,2]),c:tri([0,1,3]),a:tri([0,2,3]),b:tri([1,2,3])};
 const u=tri([4,5,6]);const cycle=z=>{let d=0;edges.forEach(([i,j],k)=>{if(z&(1<<k))d^=(1<<i)|(1<<j)});return d===0};
 const span=vs=>[...new Set(vs.reduce((s,v)=>s.concat(s.map(x=>x^v)),[0]))].sort((a,b)=>a-b);
 const cases=[];
 for(const extra of [false,true])for(const kill of ["a","b"]){
  const Z=Array.from({length:1<<(extra?9:6)},(_,i)=>i).filter(cycle);
  const F=[["t","c"],["c"],["c",kill]], B=F.map(f=>span(f.map(k=>face[k])));
  const total=span(F.flat().map(k=>face[k]));
  const cls=(z,i)=>Math.min(...B[i].map(b=>z^b));
  const H=B.map((_,i)=>[...new Set(Z.map(z=>cls(z,i)))]);
  const other=kill==="a"?"b":"a";
  assert(F.every(f=>edges.every((_,i)=>f.filter(k=>face[k]&(1<<i)).length<=2)),"incidence");
  assert(F.slice(1).every((f,i)=>new Set([...f,...F[i]]).size-Math.min(f.length,F[i].length)===1),"single edit");
  for(const z0 of extra?[face.a, u, u^face.a]:[face.a]){
   const x0=cls(z0,0),lifts=H[1].filter(x=>cls(x,0)===x0);
   const basis=extra?[face.t,face.c,face.a,u]:[face.t,face.c,face.a];assert(span(basis).length===Z.length,"cycle basis");
   const idx=new Map(basis.reduce((pairs,v,i)=>pairs.concat(pairs.map(([z,j])=>[z^v,j^(1<<i)])),[[0,0]]));
   const dot=(a,b)=>{let r=0;for(let x=a&b;x;x>>=1)r^=x&1;return r};
   const dual=Array.from({length:1<<basis.length},(_,i)=>i).filter(r=>dot(r,idx.get(z0))===1&&total.every(z=>dot(r,idx.get(z))===0));
   const promised=dual.length>0;assert(promised===!total.includes(z0),"split criterion");
   const constant=B[0].map(b=>z0^b).map(z=>({chain:z,classes:[0,1,2].map(i=>cls(z,i))}));
   if(promised){assert(constant.every(s=>s.classes.every(Boolean)),"constant survival");assert(lifts.every(x=>cls(x,2)!==0),"every lift survival")}
   if(!extra){assert(!promised&&lifts.length===2&&lifts.filter(x=>cls(x,2)===0).length===1,"negative fork")}
   // Explicit decomposition: [0,1] killed at last arrow uses face[kill]; [1,2] born at backward arrow uses t, not the other lift.
   // t lies in kernel at left; its image on right equals surviving opposite face.
   const intervals=[{range:[0,1],chain:face[kill]},{range:[1,2],chain:face.t}];
   if(extra)intervals.push({range:[0,2],chain:promised?z0:u});
   const reps=H.map((_,i)=>intervals.filter(q=>q.range[0]<=i&&i<=q.range[1]).map(q=>cls(q.chain,i)));
   reps.forEach((v,i)=>{assert(v.every(Boolean),"nonzero basis");assert(span(v).length===H[i].length,"basis cardinality");assert(v.length===Math.log2(H[i].length),"independent basis");assert(span(v).every(z=>H[i].includes(cls(z,i))),"basis spans")});
   assert(cls(face.t,0)===0&&cls(face[kill],2)===0,"endpoint kernels");
   assert(cls(face.t,2)!==0,"surviving short bar");
   cases.push({extra,kill,z0,cycleDimension:Math.log2(Z.length),boundaryRanks:B.map(b=>Math.log2(b.length)),homologyDimensions:H.map(h=>Math.log2(h.length)),boundarySumRank:Math.log2(total.length),x0,lifts:lifts.map(x=>({middle:x,final:cls(x,2)})),dualCount:dual.length,constant,intervals,reps});
  }
 }
 return {edges,face,u,cases};
};
console.log(JSON.stringify(controls(),null,2));
