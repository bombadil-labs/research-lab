function pilot(){
 const features=["adjacent-parity","birth-mask","pair-product","two-step-change"],cases=[];
 for(const rule of [30,90,110,184])for(const n of [6,8,10]){
  const N=1<<n,mask=N-1,S=Array.from({length:N},(_,i)=>i);
  const E=x=>{let y=0;for(let i=0;i<n;i++){let j=4*((x>>((i+n-1)%n))&1)+2*((x>>i)&1)+((x>>((i+1)%n))&1);y|=((rule>>j)&1)<<i}return y};
  const e=S.map(E),d=S.map(x=>x^e[x]); 
  function strategy(name){let cost={E_table_calls:N,E_site_rule_lookups:N*n,word_boolean_ops:N,word_rotations:0,coordinate_lookups:0,observation_tuple_cells:0,verification_edges:0,verification_pair_checks:0,score_pair_checks:0,refinement_signatures:0,partition_equality_checks:0,peak_cached_word_entries:2*N};let cache=new Map([["D",d],["state",S],["constant",S.map(()=>0)]]);
   function get(k){if(cache.has(k))return cache.get(k);let a;
    if(k==="future1"||k==="future2"){let b=get(k==="future1"?"D":"future1");a=S.map(x=>b[e[x]]);cost.coordinate_lookups+=2*N}
    else if(k==="G"){let f=get("future1");a=S.map(x=>f[x]^e[d[x]]);cost.coordinate_lookups+=3*N;cost.word_boolean_ops+=N}
    else if(k==="adjacent-parity"||k==="pair-product"){a=S.map(x=>{let z=(x>>>1)|((x&1)<<(n-1));return k==="adjacent-parity"?x^z:x&z});cost.word_rotations+=N;cost.word_boolean_ops+=N}
    else if(k==="birth-mask"){a=S.map(x=>(mask^x)&e[x]);cost.word_boolean_ops+=2*N;cost.coordinate_lookups+=N}
    else if(k==="two-step-change"){a=S.map(x=>x^e[e[x]]);cost.word_boolean_ops+=N;cost.coordinate_lookups+=2*N}
    else throw Error(k);cache.set(k,a);cost.peak_cached_word_entries=Math.max(cost.peak_cached_word_entries,(cache.size+1)*N);return a}
   const stages=[];
   function assess(keys, label, custom=null){let arrays=custom?[custom]:keys.map(get),q=S.map(x=>arrays.map(a=>a[x]).join(","));cost.observation_tuple_cells+=N*arrays.length;let buckets=new Map(),violations=[],witness=null,seedPreserved=true,targets=new Map();
    for(let x of S){let k=q[x],t=q[e[x]];cost.verification_edges++;if(!buckets.has(k)){buckets.set(k,[]);targets.set(k,t)}else if(d[buckets.get(k)[0]]!==d[x])seedPreserved=false;buckets.get(k).push(x)}
    for(let xs of buckets.values())for(let i=0;i<xs.length;i++)for(let j=i+1;j<xs.length;j++){let x=xs[i],y=xs[j];cost.verification_pair_checks++;if(q[e[x]]!==q[e[y]]){violations.push([x,y]);if(!witness)witness={x,y,Q:q[x],Ex:e[x],Ey:e[y],QEx:q[e[x]],QEy:q[e[y]]}}}
    let K=buckets.size,bits=Math.ceil(Math.log2(K)),rawBits=custom?bits:keys.includes("constant")?0:keys.length*n;
    let radius=custom?null:Math.max(...keys.map(k=>({D:1,state:0,constant:0,future1:2,future2:3,G:2,"adjacent-parity":1,"birth-mask":1,"pair-product":1,"two-step-change":2})[k]));
    let lookahead=custom?null:Math.max(...keys.map(k=>({D:1,state:0,constant:0,future1:2,future2:3,G:2,"adjacent-parity":0,"birth-mask":1,"pair-product":0,"two-step-change":2})[k]));
    const st={label,keys,seed_preserved:seedPreserved,closed:!violations.length,violations:violations.length,witness,attained:K,information_bits:bits,raw_bits:rawBits,feature_radius:radius,temporal_lookahead:lookahead,quotient_table_entries:violations.length?null:K,quotient_table_bits:violations.length?null:K*bits,encoder_table_bits:custom?N*bits:null,cost:{...cost}};stages.push(st);return {st,q,violations};
   }
   let selected=[],last=null;
   if(name==="guided"||name==="fixed"){for(let i=0;i<=2;i++){last=assess(["D",...selected],`${name}-${i}`);if(last.st.closed||i===2)break;let unused=features.filter(k=>!selected.includes(k));if(name==="fixed"){selected.push(unused[0]);continue}let scores={};for(const k of unused){let a=get(k),s=0;for(const [x,y] of last.violations){cost.score_pair_checks++;if(a[x]!==a[y])s++}scores[k]=s}last.st.scores=scores;let best=unused.reduce((a,b)=>scores[b]>scores[a]?b:a);last.st.selected=scores[best]?best:null;if(!scores[best])break;selected.push(best)}}
   else if(name==="dictionary"){let subsets=[[],...features.map(k=>[k])];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)subsets.push([features[i],features[j]]);for(const s of subsets)assess(["D",...s],s.join("+")||"empty")}
   else if(name==="stable"){let a=d,passes=0;for(;;){let m=new Map(),b=S.map(x=>{let k=a[x]+","+a[e[x]];cost.refinement_signatures++;if(!m.has(k))m.set(k,m.size);return m.get(k)});passes++;let old=new Set(a).size;a=b;if(m.size===old)break;if(passes>N)throw Error("refinement bound")}last=assess(["stable-class"],"stable",a);last.st.refinement_passes=passes}
   else if(name==="future"){for(let i=0;i<=2;i++)assess(["D",...["future1","future2"].slice(0,i)],`future-${i}`)}
   else if(name==="raw-g"){last=assess(["D","G"],"raw-g");let f=get("future1"),g=get("G");let m=new Map(),m2=new Map();for(let x of S){let a=d[x]+","+g[x],b=d[x]+","+f[x];cost.partition_equality_checks++;if((m.has(a)&&m.get(a)!==b)||(m2.has(b)&&m2.get(b)!==a))throw Error("G partition");m.set(a,b);m2.set(b,a)}}
   else if(name==="seed")assess(["D"],"seed");
   else if(name==="full")assess(["state"],"full");
   else if(name==="constant")assess(["constant"],"constant");
   return {name,stages,total_cost:cost};
  }
  const strategies=["seed","guided","fixed","future","raw-g","stable","dictionary","full","constant"].map(strategy);
  // Pareto on shared measured dimensions; stable/full and feature encodings retain distinct access/storage costs.
  const candidates=strategies.flatMap(s=>s.stages.filter(t=>t.closed&&t.seed_preserved).map(t=>({strategy:s.name,label:t.label,vector:[t.attained,t.raw_bits,t.quotient_table_bits,t.encoder_table_bits??0,s.total_cost.E_site_rule_lookups,s.total_cost.word_boolean_ops,s.total_cost.word_rotations,s.total_cost.coordinate_lookups,s.total_cost.observation_tuple_cells,s.total_cost.verification_edges,s.total_cost.verification_pair_checks,s.total_cost.score_pair_checks,s.total_cost.refinement_signatures,s.total_cost.partition_equality_checks]})));
  const dominates=(a,b)=>a.vector.every((x,i)=>x<=b.vector[i])&&a.vector.some((x,i)=>x<b.vector[i]);
  const pareto=candidates.filter(b=>!candidates.some(a=>dominates(a,b))).map(({strategy,label})=>({strategy,label}));
  cases.push({rule,n,N,strategies,pareto});
 }
 return {schema:"ar26-pilot-data-v1",cost_model:"Per strategy explicit full E table once (N E calls, N*n rule lookups), D once, lazily cached feature arrays, shared expressions once, each tuple materialization and exhaustive edge and within-fiber pair check separately. Score scans current unordered violation pairs; baseline dictionary pays all 11 assessments, future all 3. Stable charges signature passes and dense encoder table. Raw bits are literal channels, information bits ceil(log2 attained) not free encoder. Quotient dense IDs require mapping cost not measured, quotient table bits are ideal packed payload excluding maps/overhead. Pareto uses common measured components only, missing locality and encoding overhead separately, no scalar score. Unmeasured wall time, bit-level map/lookup overhead, arbitrary-state local implementation/update cost are null; no cost advantage beyond this model.",pareto_dimensions:["attained","raw_bits","quotient_table_bits","encoder_table_bits (0 for non-table strategy)","E_site_rule_lookups","word_boolean_ops","word_rotations","coordinate_lookups","observation_tuple_cells","verification_edges","verification_pair_checks","score_pair_checks","refinement_signatures","partition_equality_checks"],cases};
}
console.log(JSON.stringify(pilot(),null,2));
