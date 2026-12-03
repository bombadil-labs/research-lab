// Independent set-incidence reconstruction, not W2's dot product implementation.
import assert from 'node:assert/strict';
import fs from 'node:fs';
const A=new Set([0,1]),B=new Set([1,2]);
const x=[[1,-1,1],[1,0,2],[0,1,0],[1,2,3]];
const U=v=>v.reduce((s,t,i)=>s+(A.has(i)||B.has(i)?t:0),0);
const M=v=>v.reduce((s,t,i)=>s+(Number(A.has(i))+Number(B.has(i)))*t,0);
const raw=v=>[...A].reduce((s,i)=>s+v[i],0)+[...B].reduce((s,i)=>s+v[i],0);
const half=v=>[...A].reduce((s,i)=>s+v[i]/(B.has(i)?2:1),0)+[...B].reduce((s,i)=>s+v[i]/(A.has(i)?2:1),0);
const corrected=v=>raw(v)-[...A].filter(i=>B.has(i)).reduce((s,i)=>s+v[i],0);
const basis=[[1,0,0],[0,1,0],[0,0,1]];
let rec={inputs:x,targets_twice:{unique:basis.map(v=>2*U(v)),multiplicity:basis.map(v=>2*M(v))},target_outputs:{unique:x.map(U),multiplicity:x.map(M)},results:{},pairs:[[2,2],[2,0],[0,2]].map((pair,i)=>({pair,label:i===0?'same-label/self-inverse toy':'distinct-label toy',a:2,S:pair.reduce((s,m)=>s+m,0)}))};
for(const [k,fn] of Object.entries({unweighted:raw,weighted:half,corrected})){
const rows=[basis.map(v=>2*[...A].reduce((s,i)=>s+v[i]/(k==='weighted'&&B.has(i)?2:1),0)),basis.map(v=>2*[...B].reduce((s,i)=>s+v[i]/(k==='weighted'&&A.has(i)?2:1),0))];
if(k==='corrected')rows.push(basis.map(v=>-2*[...A].filter(i=>B.has(i)).reduce((s,i)=>s+v[i],0)));
let c=basis.map(v=>2*fn(v));
rec.results[k]={rows_twice:rows,coefficient_twice:c,outputs:x.map(fn),matches:{unique:c.every((z,i)=>z===rec.targets_twice.unique[i]),multiplicity:c.every((z,i)=>z===rec.targets_twice.multiplicity[i])}};
}
if(process.argv[2])assert.deepStrictEqual(rec,JSON.parse(fs.readFileSync(process.argv[2],'utf8')));
console.log(JSON.stringify(rec,null,2));
