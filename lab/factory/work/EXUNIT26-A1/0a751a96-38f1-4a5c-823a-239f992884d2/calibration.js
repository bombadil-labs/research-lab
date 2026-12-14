function calibration(){
 const cases=[[1,0],[1,1],[2,1],[1,6]],cap=100000,results=[];
 const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y),key=x=>JSON.stringify(x),assert=(ok,msg)=>{if(!ok)throw Error(msg)};
 for(const [m,k] of cases)for(const obstruction of [false,true]){
  const N=2**k,M=m*N,H=Array.from({length:N},(_,i)=>i);
  // Route IDs: integer r means r's k-bit private diamond choices to h, then
  // the positive edge into h, then the edge to the sink indicated by p.
  // D is the private diagonal edge, A the extra two-edge diagonal route
  // of source 1, C the private cross edge. All route prefixes are disjoint.
  const hub=x=>Number.isInteger(x);
  const choices=(i,p)=>[...(p?(obstruction?["C"]:[]):(obstruction&&i===0?["D","A"]:["D"])),...H];
  const block=[];for(const p of [0,1])for(const a of choices(0,p))for(const b of choices(1,p))block.push([p,a,b]);
  const raw=block.length**m;assert(raw*4<=cap,"cap");
  const unit=Array.from({length:m},()=>[0,"D","D"]);
  const sign=s=>s.reduce((x,b)=>x*(b[0]?-1:1),1);
  const grade=s=>s.reduce((x,b)=>[x[0]+Number(hub(b[1])),x[1]+Number(hub(b[2]))],[0,0]);
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1]];
  const normal=s=>{const j=s.findIndex(b=>hub(b[1])&&hub(b[2]));if(j<0)return s;return s.map((b,i)=>i===j?[1-b[0],b[1],b[2]]:b)};
  const all=[];function expand(s){if(s.length===m){all.push(s);return}for(const b of block)expand([...s,b])}expand([]);
  const members=new Set(all.map(key)),fixed=all.filter(s=>eq(normal(s),s)),fixedMembers=new Set(fixed.map(key));
  let zeroPos=0,zeroNeg=0;for(const s of fixed)if(eq(grade(s),[0,0]))sign(s)>0?zeroPos++:zeroNeg++;
  for(const s of all){let z=normal(s);assert(members.has(key(z))&&eq(normal(z),s)&&eq(grade(z),grade(s)),"local membership/involution/grade");if(!eq(z,s))assert(sign(z)===-sign(s),"local sign")}
  const tgrade=t=>[t>>1,0],tsign=t=>t%2?-1:1;
  const qatom=i=>unit.map((b,j)=>j===Math.floor((i-1)/N)?[0,(i-1)%N,"D"]:b);
  const qindex=s=>{if(!eq(grade(s),[1,0]))return -1;const j=s.findIndex(b=>hub(b[1]));return j*N+s[j][1]+1};
  // G is the supplied ST involution. Only the special total q grade
  // is coupled; outside it flip the T sign. On eliminated S objects
  // use the normalizer alone. No expanded lookup is used by G.
  const G=(s,t)=>{
   let z=normal(s);if(!eq(z,s))return [z,t];
   if(obstruction)return [s,t^1]; // negative control has no exposed unit
   let i=eq(s,unit)&&t>=2?0:t<2?qindex(s):-1;
   if(i<0)return [s,t^1];
   let j=(i+(t%2?-1:1)+M+1)%(M+1);
   return [j===0?unit:qatom(j),(j===0?2:0)+(1-t%2)];
  };
  const buckets=new Map();let cross=0;
  for(const s of all)for(let t=0;t<4;t++){
   const [z,u]=G(s,t);assert(members.has(key(z))&&u>=0&&u<4,"G membership");
   assert(eq(G(z,u),[s,t]),"G involutive");
   assert(sign(s)*tsign(t)===-sign(z)*tsign(u),"G sign");
   const w=add(grade(s),tgrade(t));assert(eq(w,add(grade(z),tgrade(u))),"G grade");
   if(!eq(s,z)&&t!==u)cross++;
   let x=buckets.get(key(w))||[0,0];x[sign(s)*tsign(t)>0?0:1]++;buckets.set(key(w),x);
  }
  assert([...buckets.values()].every(([p,n])=>p===n),"bucket balance");
  const ledger={m,k,obstruction,N,M,vertices:m*(6*k+5+(obstruction?1:0)),edges:m*(8*k+6+(obstruction?4:0)),raw,raw_id_json_bytes:all.reduce((s,x)=>s+key(x).length,0),fixed:fixed.length,zeroPos,zeroNeg,raw_ST:raw*4,ST_coupled_inputs:cross,raw_ST_weight_buckets:buckets.size,raw_ST_weight_bucket_pairs:raw*2,explicit_T_baseline_pairs:2,exposed:zeroPos===1&&zeroNeg===0};
  assert(ledger.exposed===!obstruction,"guard");
  if(!obstruction){
   // I: inverse word stores H=- (fixed S minus unit), so each letter
   // contributes a sign -1. G acts only on the live (s,t).
   const walk=t0=>{
    let word=[],s=unit,t=t0,gcalls=0,icalls=0,maxword=0;
    const stateGrade=()=>word.reduce((w,z)=>add(w,grade(z)),add(grade(s),tgrade(t)));
    const stateSign=()=>((-1)**word.length)*sign(s)*tsign(t);
    const start=tgrade(t0);
    while(true){
     let z=stateSign();[s,t]=G(s,t);gcalls++;
     assert(fixedMembers.has(key(s))&&eq(stateGrade(),start)&&stateSign()===-z,"G lifted");
     if(eq(s,unit)&&word.length===0)return {t,gcalls,icalls,maxword};
     z=stateSign();
     if(eq(s,unit))s=word.pop();else{word.push(s);s=unit}
     icalls++;maxword=Math.max(maxword,word.length);
     assert(eq(stateGrade(),start)&&stateSign()===-z,"I lifted");
     assert(gcalls<=2*M+2,"walk cap");
    }
   };
   const w=Array.from({length:4},(_,t)=>walk(t));
   for(let t=0;t<4;t++){assert(w[w[t].t].t===t&&w[t].t!==t&&tgrade(t)[0]===tgrade(w[t].t)[0]&&tsign(t)===-tsign(w[t].t),"T witness")}
   assert(w[2].gcalls===2*M+1&&w[3].gcalls===2*M+1,"long walk");
   ledger.walks=w;ledger.max_G_calls=Math.max(...w.map(x=>x.gcalls));ledger.max_I_calls=Math.max(...w.map(x=>x.icalls));ledger.max_word=Math.max(...w.map(x=>x.maxword));
  }
  results.push(ledger);
 }
 return {schema:"EXUNIT26-A1-calibration-v1",cases,cap,results};
}
console.log(JSON.stringify(calibration(),null,2));
