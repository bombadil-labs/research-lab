function reconstruct(input) {
 const ph=[[0,0,0,0],[0,0,1,3],[0,0,1,1],[0,1,2,3]], bas=[[0,0],[2,0],[0,2],[3,4]], dev=[[[0,0],[0,0],[0,0],[0,0]],[[1,0],[-1,0],[1,0],[-1,0]],[[0,1],[0,-1],[0,1],[0,-1]],[[1,0],[1,0],[1,0],[1,0]]];
 const rot=([x,y],k)=>[[x,y],[-y,x],[-x,-y],[y,-x]][k],sq=([x,y])=>x*x+y*y,mag=v=>{const z=Math.sqrt(sq(v));if(!Number.isInteger(z))throw Error("non-integral fixture magnitude");return z},sum=vs=>[vs.reduce((s,v)=>s+v[0],0),vs.reduce((s,v)=>s+v[1],0)],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],eq=(a,b)=>sq(sub(a,b))===0;
 const rows=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++){
 const z=bas[j],d=dev[k],w=i===0?1:0.5,phases=ph[i].map(q=>rot([1,0],q)),target=z.map(x=>4*w*x),D=sum(d.map((v,t)=>rot(v,ph[i][t]))),H=sub(sum(phases),[4*w,0]),Hz=sub(sum(ph[i].map(q=>rot(z,q))),target),S=sum(d.map((v,t)=>rot(sum([v,z]),ph[i][t]))),error=sub(S,target),localBudget=d.reduce((a,v)=>a+mag(v),0),phaseBudget=mag(H)*mag(z),B=localBudget+phaseBudget,retainedLower=target[0]-B,omittedLower=-4*mag(z)-localBudget;
 rows.push({key:[i,j,k],phases,z,d,n:4,w,S,target,H,D,Hz,error,squared:{S:sq(S),target:sq(target),H:sq(H),D:sq(D),Hz:sq(Hz),error:sq(error)},localBudget,phaseBudget,B,retainedLower,omittedLower,identity:eq(error,sum([D,Hz])),triangle:sq(error)<=B*B,retained:S[0]>=retainedLower,omitted:S[0]>=omittedLower,triangleEquality:sq(error)===B*B,retainedEquality:S[0]===retainedLower,omittedEquality:S[0]===omittedLower,cancellation:sq(error)===0&&sq(D)>0&&sq(Hz)>0,zeroAmplitude:sq(z)===0,zeroMismatch:sq(H)===0,zeroEvaluation:sq(D)===0,zeroPhaseContribution:sq(Hz)===0})
 }
 const counts=Object.fromEntries(["identity","triangle","retained","omitted","triangleEquality","retainedEquality","omittedEquality","cancellation","zeroAmplitude","zeroMismatch","zeroEvaluation","zeroPhaseContribution"].map(k=>[k,rows.filter(r=>r[k]).length]));
 const oneChannel={evaluationOnly:rows.filter(r=>!r.zeroEvaluation&&r.zeroPhaseContribution).length,phaseOnly:rows.filter(r=>r.zeroEvaluation&&!r.zeroPhaseContribution).length,both:rows.filter(r=>!r.zeroEvaluation&&!r.zeroPhaseContribution).length,neither:rows.filter(r=>r.zeroEvaluation&&r.zeroPhaseContribution).length};
 let comparisons=0;const discrepancies=[];function compare(a,b,p){if(a!==null&&typeof a==="object"){if(!b||typeof b!=="object"||Object.keys(a).length!==Object.keys(b).length){discrepancies.push({p,a,b});return}for(const k of Object.keys(a))compare(a[k],b[k],p+"."+k)}else{comparisons++;if(a!==b)discrepancies.push({p,a,b})}}
 const map=new Map(input.rows.map(r=>[r.key.join(","),r]));if(map.size!==64||input.rows.length!==64)throw Error("bad keys");
 rows.forEach(row=>compare(row,map.get(row.key.join(",")),"row."+row.key.join(",")));compare(counts,input.counts,"counts");compare(oneChannel,input.oneChannel,"oneChannel");compare(rows.length,input.row_count,"row_count");
 return {comparisons,discrepancies,counts,oneChannel,rows};
}
const fs=require('node:fs');
console.log(JSON.stringify(reconstruct(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));
