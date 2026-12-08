function census(){
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sub=(a,b)=>[a[0]-b[0],a[1]-b[1]], mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]], scale=(a,n)=>a.map(x=>x*n), sq=a=>a[0]**2+a[1]**2, mag=a=>{let v=Math.sqrt(sq(a));if(!Number.isInteger(v))throw Error("noninteger modulus");return v}, sum=a=>a.reduce(add,[0,0]),eq=(a,b)=>a.every((v,i)=>v===b[i]);
 const p=[[[1,0],[1,0],[1,0],[1,0]],[[1,0],[1,0],[0,1],[0,-1]],[[1,0],[1,0],[0,1],[0,1]],[[1,0],[0,1],[-1,0],[0,-1]]],zs=[[0,0],[2,0],[0,2],[3,4]],ds=[[[0,0],[0,0],[0,0],[0,0]],[[1,0],[-1,0],[1,0],[-1,0]],[[0,1],[0,-1],[0,1],[0,-1]],[[1,0],[1,0],[1,0],[1,0]]];
 const rows=[];
 for(let pi=0;pi<4;pi++)for(let zi=0;zi<4;zi++)for(let di=0;di<4;di++){
  let phases=p[pi],z=zs[zi],d=ds[di],w=pi===0?1:.5,n=4;
  let S=sum(phases.map((v,i)=>mul(v,add(z,d[i])))),target=scale(z,n*w),H=sub(sum(phases),[n*w,0]),D=sum(phases.map((v,i)=>mul(v,d[i]))),Hz=mul(H,z),error=sub(S,target),localBudget=d.reduce((s,v)=>s+mag(v),0),phaseBudget=mag(H)*mag(z),B=localBudget+phaseBudget,omittedLower=-n*mag(z)-localBudget,retainedLower=target[0]-B;
  let identity=eq(error,add(D,Hz)),triangle=sq(error)<=B*B,retained=S[0]>=retainedLower,omitted=S[0]>=omittedLower;
  if(!(identity&&triangle&&retained&&omitted))throw Error("check failure");
  rows.push({key:[pi,zi,di],phases,z,d,n,w,S,target,H,D,Hz,error,squared:{S:sq(S),target:sq(target),H:sq(H),D:sq(D),Hz:sq(Hz),error:sq(error)},localBudget,phaseBudget,B,retainedLower,omittedLower,identity,triangle,retained,omitted,triangleEquality:sq(error)===B*B,retainedEquality:S[0]===retainedLower,omittedEquality:S[0]===omittedLower,cancellation:sq(error)===0&&sq(D)>0&&sq(Hz)>0,zeroAmplitude:sq(z)===0,zeroMismatch:sq(H)===0,zeroEvaluation:sq(D)===0,zeroPhaseContribution:sq(Hz)===0});
 }
 const count=k=>rows.filter(r=>r[k]).length;return {schema:"pointavg26-exact-controls-v1",row_count:rows.length,counts:Object.fromEntries(["identity","triangle","retained","omitted","triangleEquality","retainedEquality","omittedEquality","cancellation","zeroAmplitude","zeroMismatch","zeroEvaluation","zeroPhaseContribution"].map(k=>[k,count(k)])),oneChannel:{evaluationOnly:rows.filter(r=>!r.zeroEvaluation&&r.zeroPhaseContribution).length,phaseOnly:rows.filter(r=>r.zeroEvaluation&&!r.zeroPhaseContribution).length,both:rows.filter(r=>!r.zeroEvaluation&&!r.zeroPhaseContribution).length,neither:rows.filter(r=>r.zeroEvaluation&&r.zeroPhaseContribution).length},rows};
}
console.log(JSON.stringify(census(),null,2));
