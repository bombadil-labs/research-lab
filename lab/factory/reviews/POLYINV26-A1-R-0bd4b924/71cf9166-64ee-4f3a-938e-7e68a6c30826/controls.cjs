// Independent finite controls: tuple encoding vs direct truth evaluation.
const xor=(s,k)=>s.has(k)?s.delete(k):s.add(k);
const key=m=>JSON.stringify(m.slice().sort((a,b)=>a-b));
const parse=k=>JSON.parse(k);
const perm=a=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(p=>[x,...p]));
function tuples(a,d){return d===0?[[]]:a.flatMap(x=>tuples(a,d-1).map(y=>[x,...y]));}
function anf(P,D){
 const out=new Set();
 for(const m of D){
  for(const t of tuples(P,m.length))xor(out,key([...new Set(m.map((x,i)=>x+t[i]))]));
  for(const a of P)xor(out,key(m.map(x=>x+a)));
 }return out;
}
function orbit(M,d){const s=new Set();for(const m of M)if(m.length===d)for(const p of perm(m))xor(s,JSON.stringify(p));return s;}
function product(P,D,d){
 const s=new Set();for(const k of orbit(D,d)){const m=parse(k);
 for(const t of tuples(P,d))xor(s,JSON.stringify(m.map((x,i)=>x+t[i])));
 for(const a of P)xor(s,JSON.stringify(m.map(x=>x+a)));
 }return s;
}
function equal(a,b){return a.size===b.size&&[...a].every(k=>b.has(k))}
const check=(x,msg)=>{if(!x)throw Error(msg)};
const choose=(a,d)=>d===0?[[]]:a.flatMap((x,i)=>choose(a.slice(i+1),d-1).map(y=>[x,...y]));
let fixtures=0,truthChecks=0,layerChecks=0,nonlinear=0,pure=0,lower=0;
for(const P of [[0,1],[-2,1],[-1,0,2],[2],[-2,-1,1,2]])for(const d of [2,3,4]){
 const ms=choose([-2,-1,0,1,2],d);
 const inputs=ms.map(x=>[x]).concat(ms.slice(1).map((x,i)=>[ms[i],x]),[ms]);
 for(const D0 of inputs){
 const D=D0.concat([[0]]),out=anf(P,D),M=[...out].map(parse);
 const top=orbit(M,d),K=product(P,D,d);
 check(equal(top,K),'layer');layerChecks++;
 check([...K].every(k=>new Set(parse(k)).size===d),'diagonal');
 if(P.length>1){check(top.size>0,'injectivity');nonlinear++;
  const xs=D0.flat(),ys=M.filter(m=>m.length===d).flat();
  check(Math.min(...ys)===Math.min(...xs)+Math.min(...P),'left');
  check(Math.max(...ys)===Math.max(...xs)+Math.max(...P),'right');
 }else{check(out.size===0,'pure shift');pure++}
 if(M.some(m=>m.length<d))lower++;
 const sites=[...new Set(D.flat().flatMap(x=>P.map(a=>x+a)))].sort((a,b)=>a-b);
 const f=(m,b,get)=>m.reduce((v,x)=>v&get(x,b),1);
 const get=(x,b)=>(b>>sites.indexOf(x))&1;
 const evalD=(b,getter)=>D.reduce((v,m)=>v^f(m,b,getter),0);
 for(let b=0;b<2**sites.length;b++){
 const de=evalD(b,(x,b)=>P.reduce((v,a)=>v^get(x+a,b),0));
 const ed=P.reduce((v,a)=>v^evalD(b,(x,b)=>get(x+a,b)),0);
 const actual=M.reduce((v,m)=>v^f(m,b,get),0);
 check(actual===(de^ed),'truth');truthChecks++;
 }fixtures++;
 }
}
const ex=anf([0,1],[[0,1]]);check(equal(ex,new Set(['[0,2]','[1]'])),'residual example');
const result={fixtures,truthChecks,layerChecks,nonlinear,pure,lower,example:[...ex].sort()};
console.log(JSON.stringify(result,null,2));
