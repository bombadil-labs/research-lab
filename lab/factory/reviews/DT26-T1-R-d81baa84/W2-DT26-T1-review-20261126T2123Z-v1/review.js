function reconstruct(){
 const result=[],ledger=[];
 for(const r of [0,30,90,110,204])for(const n of [6,8]){
  const N=2**n, words=Array.from({length:N},(_,i)=>i.toString(2).padStart(n,"0"));
  const rule=r.toString(2).padStart(8,"0").split("").reverse();
  const E=x=>Array.from({length:n},(_,i)=>rule[parseInt(x[(i+n-1)%n]+x[i]+x[(i+1)%n],2)]).join("");
  const D=x=>Array.from({length:n},(_,i)=>x[i]===x[(i+1)%n]?"0":"1").join("");
  const transitions=words.map(E), pred=new Map(words.map(y=>[y,words.filter((x,i)=>transitions[i]===y)]));
  const U=y=>pred.get(y).length===1?pred.get(y)[0]:null, gate=y=>U(y)!==null;
  const DG=y=>D(y)+":"+Number(gate(y));
  const full_state=y=>y;
  const classOf=y=>pred.get(y).length===0?"zero":gate(y)?"one":"multiple";
  const multiplicity={zero:0,one:0,multiple:0};for(const y of words)multiplicity[classOf(y)]++;
  const counts={both_undefined:0,mixed:0,both_defined:0,defined_equal:0,defined_unequal:0},multiplicity_pairs={},pairs=[];
  for(const a of words.slice(0,N/2)){
   const b=Array.from(a,s=>s==="0"?"1":"0").join("");
   if(D(a)!==D(b))throw Error("complement derivative mismatch");
   const states=[a,b],predecessors=states.map(y=>pred.get(y)),multiplicities=predecessors.map(p=>p.length);
   const values=states.map(U), derivative_outputs=values.map(y=>y===null?null:D(y)), successor_gate=values.map(y=>y===null?null:gate(y));
   const category=values.every(y=>y===null)?"both_undefined":values.every(y=>y!==null)?"both_defined":"mixed";
   counts[category]++;
   if(category==="both_defined")counts[derivative_outputs[0]===derivative_outputs[1]?"defined_equal":"defined_unequal"]++;
   const key=states.map(classOf).join("/");multiplicity_pairs[key]=(multiplicity_pairs[key]||0)+1;
   pairs.push({d:D(a),states,multiplicities,predecessors,category,derivative_outputs,successor_gate});
  }
  const labels=new Set(words.map(D));if(labels.size!==N/2)throw Error("D occupancy");
  function factor(s,t){
   const keys=[...new Set(words.map(s))];let m=0,o=0,direct=true;
   for(const k of keys){
    const block=words.filter(y=>s(y)===k), defined=block.filter(gate);
    if(defined.length>0&&defined.length<block.length)m++;
    if(new Set(defined.map(y=>t(U(y)))).size>1)o++;
    const answers=new Set(block.map(y=>gate(y)?JSON.stringify(["defined",t(U(y))]):JSON.stringify(["undefined"])));
    if(answers.size>1)direct=false;
   }
   if(direct!==(m===0&&o===0))throw Error("criterion");
   return {labels:keys.length,direct_factorization:direct,domain_saturated:m===0,output_consistent:o===0,mixed_fibers:m,output_conflict_fibers:o};
  }
  const first_domain=pairs.find(p=>p.category==="mixed")??null;
  const first_output=pairs.find(p=>p.category==="both_defined"&&p.derivative_outputs[0]!==p.derivative_outputs[1])??null;
  const first_enriched_output=pairs.find(p=>p.category==="both_defined"&&(p.derivative_outputs[0]!==p.derivative_outputs[1]||p.successor_gate[0]!==p.successor_gate[1]))??null;
  const x=factor(full_state,full_state),d=factor(D,D),dg=factor(DG,D),dgg=factor(DG,DG);
  if(!x.direct_factorization||!dg.domain_saturated||!dgg.domain_saturated||dg.labels!==N/2+counts.mixed)throw Error("gate/full control");
  if(r===204&&(!d.direct_factorization||multiplicity.one!==N||counts.defined_equal!==N/2))throw Error("identity");
  if((r===0||r===90)&&(multiplicity.one!==0||!d.direct_factorization||counts.both_undefined!==N/2))throw Error("empty control");
  result.push({r,n,N,derivative_fibers:labels.size,multiplicity,multiplicity_pairs,counts,first_domain,first_output,first_enriched_output,safe_fibers:counts.defined_equal,safe_microstates:2*counts.defined_equal,defined_microstates:multiplicity.one,safe_defined_fraction:multiplicity.one?`${2*counts.defined_equal}/${multiplicity.one}`:null,full_state:x,D:d,D_gate_to_D:dg,D_gate_to_D_gate:dgg,sidecar_extra_labels:counts.mixed});
  ledger.push({r,n,pairs});
 }
 return {summary:result,full:ledger};
}
function canonical(x){return x===null||typeof x!=="object"?JSON.stringify(x):Array.isArray(x)?"["+x.map(canonical).join(",")+"]":"{"+Object.keys(x).sort().map(k=>JSON.stringify(k)+":"+canonical(x[k])).join(",")+"}"}
function compare(actual,summary,ledger){
 if(canonical(actual.summary)!==canonical(summary))throw Error("summary mismatch");
 if(canonical(actual.full)!==canonical(ledger))throw Error("fiber ledger mismatch");
 return {all_summary_fields_equal:true,all_fiber_rows_equal:true,case_count:actual.summary.length,fiber_count:actual.full.reduce((s,x)=>s+x.pairs.length,0),microstate_count:actual.full.reduce((s,x)=>s+2*x.pairs.length,0),cases:actual.summary.map(x=>({r:x.r,n:x.n,multiplicity:x.multiplicity,counts:x.counts,DG_labels:x.D_gate_to_D.labels,DG_output_conflicts:x.D_gate_to_D_gate.output_conflict_fibers,safe_fraction:x.safe_defined_fraction,first_domain:x.first_domain,first_output:x.first_output}))};
}
// Run: node review.js TARGET_SUMMARY.json TARGET_FIBERS.json
const fs=require('node:fs'); const [s,l]=process.argv.slice(2); console.log(JSON.stringify(compare(reconstruct(),JSON.parse(fs.readFileSync(s,'utf8')).summary,JSON.parse(fs.readFileSync(l,'utf8'))),null,2));
