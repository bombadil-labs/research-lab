// Independent endpoint-orbit check for degree <= 6, frozen two-vertex graph.
const C=[[],["a"],["d"],["a","d"],["bc"]], H=C.slice(1);
const E={a:[0,0],b:[0,1],c:[1,0],d:[1,1]};
const cap=6;
const key=x=>JSON.stringify(x);
const eq=(x,y)=>key(x)===key(y);
const chars=x=>[...x].sort().join("");
const degree=x=>x.l.flat().join("").length+x.c.join("").length+x.w.length;
const weight=x=>chars(x.l.flat().join("")+x.c.join("")+x.w);
const parity=n=>n%2===0?1:-1;
const sign=x=>parity(x.c.length+x.l.reduce((n,c)=>n+c.length+1,0));
function f(x){
 if(x.c.length) return {...x,l:[...x.l,x.c],c:[]};
 if(x.l.length) return {...x,l:x.l.slice(0,-1),c:x.l.at(-1)};
 return x;
}
function g(x){
 let v=0; const seen=new Map();
 for(let j=0;j<=x.w.length;j++){
  const c=x.c.find(c=>[...c].some(e=>E[e][0]===v));
  if(c!==undefined){
   const k=[...c].findIndex(e=>E[e][0]===v);
   return {...x,c:x.c.filter(t=>t!==c),w:x.w.slice(0,j)+c.slice(k)+c.slice(0,k)+x.w.slice(j)};
  }
  if(seen.has(v)){
   const i=seen.get(v), cycle=x.w.slice(i,j);
   const canonical=[...cycle].map((_,k)=>cycle.slice(k)+cycle.slice(0,k)).sort()[0];
   return {...x,c:[...x.c,canonical].sort(),w:x.w.slice(0,i)+x.w.slice(j)};
  }
  seen.set(v,j);
  if(j<x.w.length){if(E[x.w[j]][0]!==v)throw Error("invalid walk");v=E[x.w[j]][1]}
 }
 if(v!==1)throw Error("wrong endpoint");
 return x;
}
function check(b,msg){if(!b)throw Error(msg)}
function follow(ep){
 let x=ep.x, which=1-ep.side, steps=0;
 const seen=new Set([key([x,which])]);
 while(true){
  const m=which===0?f:g, y=m(x);
  if(eq(x,y))return {ep:{side:which,x},steps};
  check(eq(m(y),x),"edge involution");
  check(weight(y)===weight(x)&&sign(y)===-sign(x),"edge sign/weight");
  x=y;which=1-which;steps++;
  const k=key([x,which]);check(!seen.has(k),"orbit loop");seen.add(k);
 }
}
const endpoints=[];
function walks(w,v){
 if(v===1)endpoints.push({side:0,x:{l:[],c:[],w}});
 if(w.length===cap)return;
 for(const e of Object.keys(E))if(E[e][0]===v)walks(w+e,E[e][1]);
}
function lists(l,d){
 endpoints.push({side:1,x:{l,c:[],w:"b"}});
 for(const h of H){const k=h.join("").length;if(d+k+1<=cap)lists([...l,h],d+k);}
}
walks("",0);lists([],0);
const available=new Set(endpoints.map(key));let steps=0,maxSteps=0,same=0,cross=0;
for(const ep of endpoints){
 const r=follow(ep);
 check(available.has(key(r.ep)),"endpoint missing");
 check(key(r.ep)!==key(ep),"tagged fixed point");
 check(eq(follow(r.ep).ep,ep),"endpoint pairing involution");
 const s=sign(ep.x)*(ep.side===0?1:-1),t=sign(r.ep.x)*(r.ep.side===0?1:-1);
 check(s===-t&&weight(ep.x)===weight(r.ep.x)&&degree(ep.x)===degree(r.ep.x),"endpoint sign/weight");
 steps+=r.steps;maxSteps=Math.max(maxSteps,r.steps);
 if(ep.side===r.ep.side)same++;else cross++;
}
const output={cap,walkEndpoints:endpoints.filter(e=>e.side===0).length,listFlowEndpoints:endpoints.filter(e=>e.side===1).length,taggedEndpoints:endpoints.length,sameSideEndpoints:same,crossSideEndpoints:cross,steps,maxSteps};

console.log(JSON.stringify(output));
