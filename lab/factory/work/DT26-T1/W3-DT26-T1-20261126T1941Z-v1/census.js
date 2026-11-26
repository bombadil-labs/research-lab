function census(){
  const rules=[0,30,90,110,204], ns=[6,8], summary=[], full=[];
  const word=(x,n)=>x.toString(2).padStart(n,"0");
  const bits=(x,n)=>word(x,n).split("").map(Number);
  const encode=a=>a.reduce((v,b)=>2*v+b,0);
  function evolve(x,r,n){const b=bits(x,n);return encode(b.map((c,i)=>(r>>(4*b[(i+n-1)%n]+2*c+b[(i+1)%n]))&1));}
  function derivative(x,n){const b=bits(x,n);return encode(b.map((c,i)=>c^b[(i+1)%n]));}
  function cross(x,r,n){const mask=(1<<n)-1,L=(x>>>1)|((x&1)<<(n-1)),R=((x<<1)&mask)|(x>>>(n-1));switch(r){case 0:return 0;case 30:return L^(x|R);case 90:return L^R;case 110:return ((x|R)&~(L&x&R))&mask;case 204:return x;default:throw Error("rule");}}
  const require=(ok,msg)=>{if(!ok)throw Error(msg)};
  for(const r of rules)for(const n of ns){
    const N=1<<n, mask=N-1, states=Array.from({length:N},(_,i)=>i);
    const E=states.map(x=>evolve(x,r,n)), E2=states.map(x=>cross(x,r,n));
    require(E.every((z,i)=>z===E2[i]),"E cross");
    const D=states.map(x=>derivative(x,n));require(D.every((v,x)=>v===(x^(((x<<1)&mask)|(x>>>(n-1))))),"D cross");
    const pred=Array.from({length:N},()=>[]);E.forEach((y,x)=>pred[y].push(x));
    const pred2=states.map(y=>states.filter(x=>E2[x]===y));
    require(JSON.stringify(pred)===JSON.stringify(pred2),"predecessor cross");
    const U=pred.map(a=>a.length===1?a[0]:null), gate=U.map(v=>v!==null);
    const tag=(x,label)=>U[x]===null?"undefined":"defined:"+label(U[x]);
    const labels={D:x=>String(D[x]),DG:x=>`${D[x]}:${+gate[x]}`,X:x=>String(x)};
    function group(label){const map=new Map();for(const x of states){const k=label(x);if(!map.has(k))map.set(k,[]);map.get(k).push(x);}return map;}
    const groups=group(labels.D);
    require(groups.size===N/2&&[...groups.values()].every(a=>a.length===2&&(a[0]^a[1])===mask),"D fibers");
    const counts={both_undefined:0,mixed:0,both_defined:0,defined_equal:0,defined_unequal:0},multiplicity={zero:0,one:0,multiple:0},pairs=[],multiplicity_pairs={};
    let first_domain=null,first_output=null,first_enriched_output=null;
    for(const [d,[a,b]] of groups){
      const cls=x=>pred[x].length===0?"zero":pred[x].length===1?"one":"multiple";
      multiplicity[cls(a)]++;multiplicity[cls(b)]++;const key=cls(a)+"/"+cls(b);multiplicity_pairs[key]=(multiplicity_pairs[key]||0)+1;
      const cat=gate[a]&&gate[b]?"both_defined":gate[a]||gate[b]?"mixed":"both_undefined";counts[cat]++;
      const out=cat==="both_defined"?D[U[a]]===D[U[b]]:null;
      const row={d:word(+d,n),states:[word(a,n),word(b,n)],multiplicities:[pred[a].length,pred[b].length],predecessors:[pred[a].map(x=>word(x,n)),pred[b].map(x=>word(x,n))],category:cat,derivative_outputs:[U[a]===null?null:word(D[U[a]],n),U[b]===null?null:word(D[U[b]],n)],successor_gate:[U[a]===null?null:gate[U[a]],U[b]===null?null:gate[U[b]]]};
      pairs.push(row);
      if(cat==="mixed"&&!first_domain)first_domain=row;
      if(cat==="both_defined"){counts[out?"defined_equal":"defined_unequal"]++;if(!out&&!first_output)first_output=row;if((!out||gate[U[a]]!==gate[U[b]])&&!first_enriched_output)first_enriched_output=row;}
    }
    function factor(input,output){const gr=group(input),answer=new Map();let direct=true,saturated=true,consistent=true,dom_conflicts=0,out_conflicts=0;
      for(const x of states){const k=input(x),v=tag(x,output);if(answer.has(k)&&answer.get(k)!==v)direct=false;else if(!answer.has(k))answer.set(k,v);}
      for(const block of gr.values()){const def=block.filter(x=>gate[x]);if(def.length&&def.length!==block.length){saturated=false;dom_conflicts++;}if(new Set(def.map(x=>output(U[x]))).size>1){consistent=false;out_conflicts++;}}
      require(direct===(saturated&&consistent),"criterion equivalence");
      if(direct)for(const x of states)require(answer.get(input(x))===tag(x,output),"factor table");
      return {labels:gr.size,direct_factorization:direct,domain_saturated:saturated,output_consistent:consistent,mixed_fibers:dom_conflicts,output_conflict_fibers:out_conflicts};
    }
    const d=factor(labels.D,labels.D),dg_to_d=factor(labels.DG,labels.D),dg=factor(labels.DG,labels.DG),x=factor(labels.X,labels.X);
    require(x.direct_factorization&&dg.domain_saturated&&dg_to_d.domain_saturated,"full/gate controls");
    require(counts.mixed===d.mixed_fibers&&counts.defined_unequal===d.output_conflict_fibers,"fiber tally");
    require(dg_to_d.labels===N/2+counts.mixed,"gate occupancy");
    if(r===204)require(multiplicity.one===N&&d.direct_factorization&&counts.defined_equal===N/2,"identity");
    if(r===0||r===90)require(multiplicity.one===0&&d.direct_factorization&&counts.both_undefined===N/2,"empty");
    const row={r,n,N,derivative_fibers:groups.size,multiplicity,multiplicity_pairs,counts,first_domain,first_output,first_enriched_output,safe_fibers:counts.defined_equal,safe_microstates:2*counts.defined_equal,defined_microstates:multiplicity.one,safe_defined_fraction:multiplicity.one?`${2*counts.defined_equal}/${multiplicity.one}`:null,full_state:x,D:d,D_gate_to_D:dg_to_d,D_gate_to_D_gate:dg,sidecar_extra_labels:counts.mixed};
    summary.push(row);full.push({r,n,pairs});
  }
  return {summary,full,checks:"All transition/derivative/predecessor cross-checks, exact factorization criterion, full-state, identity, constant and linear complement controls passed."};
}
console.log(JSON.stringify(census(),null,2));
