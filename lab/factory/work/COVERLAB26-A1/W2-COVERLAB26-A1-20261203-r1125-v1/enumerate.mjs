// Exact doubled integer coefficients. No sweep or floating approximation.
const rows={"unweighted":[[2,2,0],[0,2,2]],"weighted":[[2,1,0],[0,1,2]],"corrected":[[2,2,0],[0,2,2],[0,-2,0]]};
const inputs=[[1,-1,1],[1,0,2],[0,1,0],[1,2,3]], targets={"unique":[2,2,2],"multiplicity":[2,4,2]};
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const results=Object.fromEntries(Object.entries(rows).map(([name,rs])=>{
const coefficient=rs.reduce((a,b)=>a.map((x,i)=>x+b[i]),[0,0,0]);
return [name,{rows_twice:rs,coefficient_twice:coefficient,outputs:inputs.map(p=>dot(coefficient,p)/2),matches:Object.fromEntries(Object.entries(targets).map(([k,v])=>[k,coefficient.every((x,i)=>x===v[i])]))}]}));
console.log(JSON.stringify({inputs,targets_twice:targets,results,target_outputs:Object.fromEntries(Object.entries(targets).map(([k,v])=>[k,inputs.map(p=>dot(v,p)/2)])),pairs:[[2,2],[2,0],[0,2]].map((p,i)=>({pair:p,label:i===0?"same-label/self-inverse toy":"distinct-label toy",a:2,S:p[0]+p[1]}))},null,2));
