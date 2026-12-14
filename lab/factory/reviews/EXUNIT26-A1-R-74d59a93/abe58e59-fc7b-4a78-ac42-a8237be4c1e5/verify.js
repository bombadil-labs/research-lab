function check(){
 const assert=(b,s)=>{if(!b)throw Error(s)};
 function block(k,extra){
  const adj=new Map(); const verts=new Set(["s0","s1","t0","t1","h"]);let edges=0;
  function edge(a,b,q=0,v=0){verts.add(a);verts.add(b);if(!adj.has(a))adj.set(a,[]);adj.get(a).push({b,q,v});edges++}
  for(let s=0;s<2;s++){edge("s"+s,"t"+s);let a="s"+s;for(let j=0;j<k;j++){let l=`${s}.${j}.l`,r=`${s}.${j}.r`,z=`${s}.${j}.z`;edge(a,l);edge(a,r);edge(l,z);edge(r,z);a=z;}edge(a,"h",s===0?1:0,s===1?1:0);edge("h","t"+s);}
  if(extra){edge("s0","d");edge("d","t0");edge("s0","t1");edge("s1","t0");}
  function paths(a,t,seq=[a],q=0,v=0){if(a===t)return [{seq,q,v}];return (adj.get(a)||[]).flatMap(e=>paths(e.b,t,[...seq,e.b],q+e.q,v+e.v));}
  const objs=[];for(let p=0;p<2;p++)for(const a of paths("s0","t"+p))for(const b of paths("s1","t"+(1-p)))objs.push({a:a.seq,b:b.seq,p,q:a.q+b.q,v:a.v+b.v,sign:p?-1:1});
  const key=(a,b)=>a.join("/")+"|"+b.join("/");const map=new Map(objs.map(o=>[key(o.a,o.b),o]));
  assert(map.size===objs.length,"unique graph path ids");
  let fixed=0,zp=0,zn=0,qAtoms=0;
  for(const o of objs){const common=o.a.filter(x=>o.b.includes(x));assert(common.every(x=>x==="h"),"unexpected intersection");if(!common.length){fixed++;if(o.q===0&&o.v===0){if(o.sign>0)zp++;else zn++;}if(o.q===1&&o.v===0&&o.sign===1)qAtoms++;continue;}
   const i=o.a.indexOf("h"),j=o.b.indexOf("h"),a=[...o.a.slice(0,i+1),...o.b.slice(j+1)],b=[...o.b.slice(0,j+1),...o.a.slice(i+1)];const p=map.get(key(a,b));assert(p&&p.sign===-o.sign&&p.q===o.q&&p.v===o.v,"suffix partner");
   assert(key([...p.a.slice(0,i+1),...p.b.slice(j+1)],[...p.b.slice(0,j+1),...p.a.slice(i+1)])===key(o.a,o.b),"involution");
  }
  return {raw:objs.length,fixed,zp,zn,qAtoms,vertices:verts.size,edges};
 }
 function walk(M,grade,sign){
  let st={w:0,a:0,t:grade,s:sign};const seen=new Set([JSON.stringify(st)]);let g=0,i=0,maxWord=0;
  const weight=x=>(x.w?1:0)+(x.a?1:0)+x.t,sg=x=>x.s*(x.w?-1:1);
  function advance(y){assert(weight(st)===weight(y)&&sg(st)===-sg(y),"signed grade");st=y;const k=JSON.stringify(st);assert(!seen.has(k),"repeated state");seen.add(k);}
  while(true){let x={...st};const live=(x.a?1:0)+x.t;
   if(live===1){const j=x.s===1?(x.a+1)%(M+1):(x.a+M)%(M+1);x.a=j;x.t=j?0:1;}x.s=-x.s;advance(x);g++;
   if(!st.a&&!st.w)break;
   x={...st};if(x.a){assert(!x.w,"two inverse letters in degree one");x.w=x.a;x.a=0;}else{x.a=x.w;x.w=0;}advance(x);i++;maxWord=Math.max(maxWord,st.w?1:0);
  }
  assert(st.t===grade&&st.s===-sign,"endpoint");assert(g===(grade?2*M+1:1)&&i===(grade?2*M:0),"call count");assert(seen.size===(grade?4*M+2:2),"component size");
  return {grade,sign,g,i,visited:seen.size,maxWord};
 }
 const rows=[];for(const [m,k] of [[1,0],[1,1],[2,1],[1,6]]){let p=block(k,false),n=block(k,true),N=2**k;
  assert(p.raw===1+2*N+2*N*N&&p.fixed===1+2*N&&p.zp===1&&p.zn===0&&p.qAtoms===N,"positive formula");
  assert(n.raw===2*N*N+5*N+3&&n.fixed===5*N+3&&n.zp===2&&n.zn===1,"negative formula");
  assert(p.vertices===6*k+5&&p.edges===8*k+6,"graph size");
  rows.push({m,k,positiveBlock:p,negativeBlock:n,raw:p.raw**m,fixed:p.fixed**m,negativeZeroPositive:(3**m+1)/2,negativeZeroNegative:(3**m-1)/2,walks:[walk(m*p.qAtoms,1,1),walk(m*p.qAtoms,1,-1),walk(m*p.qAtoms,0,1),walk(m*p.qAtoms,0,-1)]});
 }
 return {rows,largeSymbolicIndexControl:walk(2**12,1,1),note:"Block counts from explicit DAG vertex path DFS, Cartesian product counts by independent factorization. Degree-one alternating graph traversed independently; large control is indexed only, not graph expansion."};
}
console.log(JSON.stringify(check(), null, 2));
