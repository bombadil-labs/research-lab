function controls(){
 const key=a=>[...new Set(a)].sort((a,b)=>a-b).join(",");
 const arr=k=>k.split(",").map(Number);
 const toggle=(s,k)=>s.has(k)?s.delete(k):s.add(k);
 const xor=(a,b)=>{let s=new Set(a);for(let k of b)toggle(s,k);return s;};
 const poly=(a)=>new Set(a.map(key));
 const canon=s=>[...s].sort();
 const equal=(a,b)=>JSON.stringify(canon(a))===JSON.stringify(canon(b));
 function defect(d,shifts=[-1,1]){
  let s=new Set();
  for(let k of d){let a=arr(k);for(let m=0;m<(1<<a.length);m++){
    if(shifts.length===1&&m>0)break;
    toggle(s,key(a.map((i,j)=>i+shifts[(m>>j)&1])));
  }
  for(let q of shifts)toggle(s,key(a.map(i=>i+q)));
  }return s;
 }
 function inverse(f){
  let rem=new Set(f),d=new Set();
  while(true){
   let L=Math.max(0,...[...rem].map(k=>{let a=arr(k);if(a.length>2)throw Error("outside domain");return a.length===2?a[1]-a[0]:0;}));
   if(L<3)break;
   let batch=new Set([...rem].filter(k=>{let a=arr(k);return a.length===2&&a[1]-a[0]===L;}).map(k=>{let [a,b]=arr(k);return key([a+1,b-1]);}));
   d=xor(d,batch);rem=xor(rem,defect(batch));
  }
  return {ok:rem.size===0,d,residual:rem};
 }
 function evaluate(p,x){let v=0;for(let k of p){let a=arr(k);v^=a.reduce((z,i)=>z&x(i),1);}return v;}
 function check(name,ds,fs,shifts=[-1,1]){
  let d=poly(ds),f=poly(fs),computed=defect(d,shifts);
  if(!equal(computed,f))throw Error(name+" coefficient mismatch");
  let sites=[...d].flatMap(k=>arr(k).flatMap(i=>shifts.map(s=>i+s))).concat([...f].flatMap(arr));
  let lo=Math.min(...sites),hi=Math.max(...sites),n=hi-lo+1;
  if(n>10)throw Error("control too wide");
  for(let w=0;w<2**n;w++){
    const x=i=>(w>>(i-lo))&1;
    const de=evaluate(d,i=>shifts.reduce((z,s)=>z^x(i+s),0));
    const ed=shifts.reduce((z,s)=>z^evaluate(d,i=>x(i+s)),0);
    if((de^ed)!==evaluate(f,x))throw Error(name+" truth-table mismatch");
  }
  let inv=shifts.length===2&&[...d].every(k=>arr(k).length<=2)?inverse(f):null;
  if(inv&&(!inv.ok||!equal(inv.d,new Set([...d].filter(k=>arr(k).length===2)))))throw Error(name+" inverse mismatch");
  return {name,observer:canon(d),target:canon(f),lo,hi,assignments:2**n,inverse_checked:!!inv};
 }
 let positive=[
 check("neighbor",[[0,1]],[[-1,2],[0,1]]),
 check("collision",[[0,2]],[[-1,3],[1]]),
 check("distance-three",[[0,3]],[[-1,4],[1,2]]),
 check("additive-kernel",[[0],[1]],[]),
 check("shift-base",[[0,1]],[],[1]),
 check("cubic-degree",[[0,1,2]],[[-1,0,3],[-1,2,3],[-1,1,2],[0,1,3],[0,1],[1,2]])
 ];
 let negative=[["identity",[[0]]],["evolution",[[-1],[1]]],["neighbor target",[[0,1]]],["missing collision",[[-1,3]]]].map(([name,fs])=>{let q=inverse(poly(fs));if(q.ok)throw Error(name+" unexpectedly realizable");return {name,residual:canon(q.residual)};});
 return {positive,negative,total_assignments:positive.reduce((a,b)=>a+b.assignments,0)};
}
console.log(JSON.stringify(controls(),null,2));
