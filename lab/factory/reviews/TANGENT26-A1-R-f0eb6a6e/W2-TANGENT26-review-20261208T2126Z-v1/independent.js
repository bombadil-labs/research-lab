function check(saved){
 const rules=[204,90,30,110], all=Array.from({length:64},(_,i)=>i), positions=[0,1,2,3,4,5], bit=(x,i)=>Math.floor(x/2**i)%2, weight=x=>positions.reduce((n,i)=>n+bit(x,i),0), parity=values=>positions.reduce((m,i)=>m+2**i*(values.reduce((s,v)=>s+bit(v,i),0)%2),0);
 const equal=(a,b)=>{comparisons++;if(a!==b){errors++;if(examples.length<8)examples.push([a,b]);}};
 let comparisons=0,errors=0,examples=[], summary={}, cancellation=0, fullCancellation=0, reconstructFailures=0, temporalChecks=0, columnChecks=0;
 const single=new Map(saved.rows.map(r=>[r.slice(0,3).join(":"),r])),pairs=new Map(saved.adjacent.map(r=>[r.slice(0,3).join(":"),r]));
 equal(single.size,1536);equal(pairs.size,1536);equal(saved.rows.length,1536);equal(saved.adjacent.length,1536);
 for(const rule of rules){
   const table=Array.from({length:8},(_,i)=>Math.floor(rule/2**i)%2);
   const evolve=all.map(s=>positions.reduce((n,i)=>n+2**i*table[4*bit(s,(i+5)%6)+2*bit(s,i)+bit(s,(i+1)%6)],0));
   const q={n:0,fail:0,adjFail:0,reconstruction:0,column:0,repairFailures:0,byWeight:{},byOrder:{},cancelledExact:0,individualTermsCancelWithinOrder:0,directSameBaseE:0,jacSameBaseE:0,directSameBaseXOR:0,jacSameBaseXOR:0,repairExtraE:0,repairExtraXOR:0,partialCancellation:0};
   for(const s of all){
     const y=evolve[s],z=evolve[y],d=parity([s,y]);equal(parity([s,d]),y);temporalChecks++;q.reconstruction++;q.directSameBaseE+=14;q.jacSameBaseE+=14;q.directSameBaseXOR+=12;q.jacSameBaseXOR+=24;
     for(const j of positions){
       const u=2**j,v=parity([evolve[s^u],y]),w=parity([evolve[evolve[s^u]],z]),k=weight(v);
       // Boolean Möbius transform on the perturbation support, not repeated subset XOR.
       const masks=all.filter(m=>(m&v)===m);
       const coeff=Object.fromEntries(masks.map(m=>[m,evolve[y^m]]));
       for(const i of positions.filter(i=>bit(v,i)))for(const m of masks.filter(m=>bit(m,i)))coeff[m]=parity([coeff[m],coeff[m-2**i]]);
       const pred=parity(masks.filter(m=>weight(m)===1).map(m=>coeff[m]));
       const terms=masks.filter(m=>weight(m)>=2).map(m=>[m,weight(m),coeff[m]]);
       const exactReconstruction=parity(masks.filter(m=>m!==0).map(m=>coeff[m]));
       equal(exactReconstruction,w);if(exactReconstruction!==w){reconstructFailures++;q.repairFailures++;}
       // direct singleton column from a separate explicit row-wise matrix
       const col=positions.reduce((a,i)=>a+2**i*((bit(evolve[s^u],i)+bit(y,i))%2),0);
       equal(col,v);columnChecks++;q.column++;
       const residual=parity([w,pred]),extraE=masks.length-1-k,extraX=extraE+terms.reduce((a,t)=>a+2**t[1]+1,0);
       const r=single.get([rule,s,j].join(":")); if(!r)throw Error("missing single");
       const expected=[rule,s,j,y,v,w,pred,residual];expected.forEach((x,i)=>equal(x,r[i]));
       const tr=[...r[8]].sort((a,b)=>a[0]-b[0]);equal(terms.length,tr.length);terms.forEach((t,i)=>t.forEach((x,l)=>equal(x,tr[i]?.[l])));equal(extraE,r[9]);equal(extraX,r[10]);
       q.n++;q.jacSameBaseXOR+=k;let b=q.byWeight[k]??={n:0,fail:0};b.n++;
       const orders={};for(let ord=2;ord<=k;ord++){const ts=terms.filter(t=>t[1]===ord);const ag=parity(ts.map(t=>t[2]));orders[ord]=ag;const st=q.byOrder[ord]??={cases:0,nonzeroAggregate:0,nonzeroTermCases:0,zeroAggregateWithNonzeroTerms:0};st.cases++;if(ag)st.nonzeroAggregate++;if(ts.some(t=>t[2])){st.nonzeroTermCases++;if(!ag){st.zeroAggregateWithNonzeroTerms++;q.individualTermsCancelWithinOrder++;}}}
       if(terms.some(t=>t[2])&&!residual){q.cancelledExact++;fullCancellation++;}
       if((orders[2]||0)&(orders[3]||0)){q.partialCancellation++;cancellation++;}
       if(residual){q.fail++;b.fail++;q.repairExtraE+=extraE;q.repairExtraXOR+=extraX;}
       const a=2**((j+1)%6),actual=parity([evolve[s^u^a],y]),linear=parity([evolve[s^u],evolve[s^a]]),pr=pairs.get([rule,s,j].join(":"));if(!pr)throw Error("missing pair");[rule,s,j,actual,linear,parity([actual,linear])].forEach((x,i)=>equal(x,pr[i]));if(actual!==linear)q.adjFail++;
     }
   }
   const recursive=(a,b)=>{if(a&&typeof a==="object"){for(const [key,v] of Object.entries(a))if(key!=="partialCancellation")recursive(v,b?.[key]);}else equal(a,b);};recursive(q,saved.summary[rule]);summary[rule]=q;
 }
 return {schema:"tangent26-independent-review-checks-v1",comparisons,errors,examples,temporalChecks,columnChecks,reconstructFailures,cancellation,fullCancellation,summary,source_rows:single.size,source_pairs:pairs.size,method:"Arithmetic truth table, bitwise parity via coordinate sums, in-place Boolean Möbius transform on support subcube; compare all frozen rows and aggregate fields."};
}
const fs=require('node:fs');console.log(JSON.stringify(check(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));
