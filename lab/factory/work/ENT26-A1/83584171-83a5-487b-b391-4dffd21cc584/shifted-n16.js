function shiftedExperiment(){
 const N=16,M=1<<N,origin=1,S=Array.from({length:M},(_,i)=>i),E=new Uint32Array(M);
 const pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 function step(x){for(const o of [0,2]){let mask=0;for(let i=0;i<N;i+=4){let a=(i+o)%N,b=(i+o+1)%N,c=(i+o+2)%N;if((x>>a&1)&&(x>>b&1))mask|=1<<c}x^=mask}return x}
 for(let x=0;x<M;x++)E[x]=step(x);if(new Set(E).size!==M)throw Error("nonpermutation");
 const H=counts=>N-Array.from(counts).reduce((s,k)=>s+k*Math.log2(k),0)/M;
 function freq(a){const m=new Map();for(const x of a)m.set(x,(m.get(x)||0)+1);return m}
 function hist(m){return [...freq(m.values())].sort((a,b)=>a[0]-b[0])}
 function labels(a){const m=new Map(),r=new Uint32Array(M);for(let x=0;x<M;x++){if(!m.has(a[x]))m.set(a[x],m.size);r[x]=m.get(a[x])}return r}
 function witness(a,b){const m=new Map();for(let x=0;x<M;x++){if(!m.has(a[x]))m.set(a[x],x);else if(b[m.get(a[x])]!==b[x])return [m.get(a[x]),x]}return null}
 function sensor(x,b){let y=0;for(let j=0;j<N;j+=b){let k=0;for(let i=0;i<b;i++)k+=(x>>((origin+j+i)%N))&1;y=y*(b+1)+k}return y}
 const results={},raw={},P={},Y={};
 for(const b of [2,4,8]){
  const rad=(b+1)**(N/b),y=Uint32Array.from(S,x=>sensor(x,b));Y[b]=y;
  const marg=freq(y),h0=H(marg.values()),D=[],A=[],moving=Uint32Array.from(S);raw[b]=[];
  for(let t=0;t<=16;t++){
   const late=Uint32Array.from(moving,x=>y[x]),m=freq(late);if(m.size!==marg.size||[...marg].some(([k,v])=>m.get(k)!==v))throw Error("nonstationary");
   const j=freq(Uint32Array.from(S,x=>y[x]*rad+late[x]));if([...j.values()].reduce((a,b)=>a+b,0)!==M)throw Error("count total");
   const d=H(j.values())-h0,w=witness(y,late);if((Math.abs(d)<1e-10)!==(w===null))throw Error("factor");
   D.push({t,d,normalized:d/h0,joint_frequency_of_frequencies:hist(j),witness:w});
   raw[b].push([...j].sort((a,b)=>a[0]-b[0]).map(([k,v])=>k.toString(36)+":"+v.toString(36)).join(","));
   for(let x=0;x<M;x++)moving[x]=E[moving[x]];
  }
  let p=labels(y),closure=null;P[b]=[p];
  for(let t=0;t<=128;t++){
   const f=freq(p);A.push({t,H:H(f.values()),classes:f.size,class_size_histogram:hist(f)});
   if(t===128)break;
   const q=labels(Uint32Array.from(S,x=>y[x]*M+p[E[x]]));
   if(witness(q,p)!==null)throw Error("not refinement");
   if(q.every((v,i)=>v===p[i])){closure=t;break}
   p=q;P[b].push(p)
  }
  results[b]={b,rad,marginal:[...marg].sort((a,b)=>a[0]-b[0]),H0:h0,D,A,closure,U:N-A.at(-1).H,U_is_upper_bound:closure===null,residual_witness:witness(p,S)};
 }
 const nesting=[],choose=n=>n*(n-1)/2;
 for(const [a,b] of [[2,4],[4,8],[2,8]]){
  if(witness(Y[a],Y[b])!==null)throw Error("sensor not nested");
  const rows=[];for(let t=0;t<Math.max(P[a].length,P[b].length);t++){
   const p=P[a][Math.min(t,P[a].length-1)],q=P[b][Math.min(t,P[b].length-1)];
   if(witness(p,q)!==null)throw Error("history not nested");
   const h=freq(Uint32Array.from(S,x=>p[x]*M+q[x])),f=freq(p),g=freq(q);
   const sum=m=>[...m.values()].reduce((s,k)=>s+choose(k),0);
   rows.push({t,pairs:sum(f)+sum(g)-2*sum(h),witness:witness(q,p)})
  }nesting.push({a,b,rows})
 }
 const d=Object.fromEntries([2,4,8].map(b=>[b,results[b].D.map(r=>r.normalized)]));
 const interp=(v,t)=>{const k=Math.floor(t);return k===16?v[16]:v[k]+(v[k+1]-v[k])*(t-k)};
 const fits=[0,1].map(z=>{let train=0,test=0,short=0;for(let t=1;t<=16;t++){train+=Math.abs(d[4][t]-interp(d[2],t*(2/4)**z));const e=Math.abs(d[8][t]-(interp(d[2],t*(2/8)**z)+interp(d[4],t*(4/8)**z))/2);test+=e;if(t<=8)short+=e}return {z,train:train/16,test:test/16,short:short/8}});
 return {summary:{N,origin,rule:"frozen nonlinear",permutation:true,nonlinear_witness:[E[1]^E[2],E[3]],nontransport_witness:{input:3,output:E[3],weights:[pop(3),pop(E[3])]},results,nesting,fits,selected_primary_z:0,no_refit:true},raw}
}
