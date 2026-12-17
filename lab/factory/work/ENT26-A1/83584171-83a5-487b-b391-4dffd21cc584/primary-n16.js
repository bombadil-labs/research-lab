function experiment(){
const N=16,M=1<<N,states=Array.from({length:M},(_,i)=>i),E=new Uint32Array(M);
function step(x){for(const o of [0,2]){let mask=0;for(let i=0;i<N;i+=4){let a=(i+o)%N,b=(i+o+1)%N,c=(i+o+2)%N;if((x>>a&1)&&(x>>b&1))mask|=1<<c;}x^=mask;}return x;}
for(let x=0;x<M;x++)E[x]=step(x);
if(new Set(E).size!==M)throw Error("not permutation");
function pop(x){let a=0;while(x){x&=x-1;a++;}return a}
const entropy=c=>N-Array.from(c).reduce((s,k)=>s+(k?k*Math.log2(k):0),0)/M;
function freq(a){const f=new Map();for(const x of a)f.set(x,(f.get(x)||0)+1);return f}
function ff(f){return [...freq(f.values()).entries()].sort((a,b)=>a[0]-b[0]);}
function labels(a){const m=new Map(),p=new Uint32Array(M);for(let i=0;i<M;i++){if(!m.has(a[i]))m.set(a[i],m.size);p[i]=m.get(a[i])}return p}
function obs(x,b){let y=0;for(let j=0;j<N;j+=b)y=y*(b+1)+pop((x>>j)&((1<<b)-1));return y}
function witness(a,b){let m=new Map();for(let i=0;i<M;i++){let old=m.get(a[i]);if(old===undefined)m.set(a[i],i);else if(b[i]!==b[old])return [old,i]}return null}
const results={},full={},partitions={};
for(const b of [2,4,8]){
 const Y=Uint32Array.from(states,x=>obs(x,b)),rad=(b+1)**(N/b),marg=freq(Y),H0=entropy(marg.values()),D=[],A=[],Yt=Uint32Array.from(states);
 full[b]=[];
 for(let t=0;t<=16;t++){const j=new Map();for(let x=0;x<M;x++){let k=Y[x]*rad+Y[Yt[x]];j.set(k,(j.get(k)||0)+1)}
 const late=Uint32Array.from(Yt,x=>Y[x]);const f=freq(late);if(f.size!==marg.size||[...marg].some(([k,v])=>f.get(k)!==v))throw Error("stationarity");
 const d=entropy(j.values())-H0,w=witness(Y,late);if((Math.abs(d)<1e-10)!==(w===null))throw Error("factor test");
 D.push({t,d,normalized:d/H0,joint_frequency_of_frequencies:ff(j),witness:w});full[b].push([...j.entries()].sort((a,b)=>a[0]-b[0]).map(([k,v])=>k.toString(36)+":"+v.toString(36)).join(","));
 for(let x=0;x<M;x++)Yt[x]=E[Yt[x]];
 }
 let p=labels(Y),closure=null;partitions[b]=[p];
 for(let t=0;t<=128;t++){let f=freq(p);A.push({t,H:entropy(f.values()),classes:f.size,class_size_histogram:ff(f)});
 if(t===128)break;let a=Uint32Array.from(states,x=>Y[x]*M+p[E[x]]),q=labels(a);
 if(witness(q,p)!==null)throw Error("not refinement");
 if(q.every((v,i)=>v===p[i])){closure=t;break;}
 p=q;partitions[b].push(p);
 }
 results[b]={b,rad,marginal:[...marg.entries()].sort((a,b)=>a[0]-b[0]),H0,D,A,closure,U:N-A.at(-1).H,residual_witness:witness(p,states)};
}
const nesting=[];const choose=n=>n*(n-1)/2;
for(const [a,b] of [[2,4],[4,8],[2,8]]){let ar=partitions[a],br=partitions[b];let rows=[];for(let t=0;t<=Math.max(ar.length,br.length)-1;t++){let p=ar[Math.min(t,ar.length-1)],q=br[Math.min(t,br.length-1)];if(witness(p,q)!==null)throw Error("nested refinement");let m=freq(Uint32Array.from(states,x=>p[x]*M+q[x]));let f=freq(p),g=freq(q),pairs=[...f.values()].reduce((s,k)=>s+choose(k),0)+[...g.values()].reduce((s,k)=>s+choose(k),0)-2*[...m.values()].reduce((s,k)=>s+choose(k),0);rows.push({t,pairs,witness:witness(q,p)})}nesting.push({a,b,rows})}
const interp=(v,t)=>{let k=Math.floor(t);return k===16?v[16]:v[k]+(v[k+1]-v[k])*(t-k)};
let d=Object.fromEntries([2,4,8].map(b=>[b,results[b].D.map(r=>r.normalized)]));
let fit=[];for(let z=0;z<=2;z+=.25){let train=0,test=0,short=0;for(let t=1;t<=16;t++){train+=Math.abs(d[4][t]-interp(d[2],t*(2/4)**z));let e=Math.abs(d[8][t]-(interp(d[2],t*(2/8)**z)+interp(d[4],t*(4/8)**z))/2);test+=e;if(t<=8)short+=e}fit.push({z,train:train/16,test:test/16,short:short/8})}let best=fit.reduce((a,b)=>b.train<a.train-1e-12?b:a);
return {summary:{N,origin:0,rule:"frozen nonlinear",permutation:true,nonlinear_witness:[E[1]^E[2],E[3]],nontransport_witness:{input:3,output:E[3],weights:[pop(3),pop(E[3])]},results,nesting,fit,best},full};
}
