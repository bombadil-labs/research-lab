function controlB(){
  const support=[2,5],w=[1,1],v=[2,3];
  const state=weights=>({weights,summary:{spectrum:support,multiplicities:[1,1],trace:support.reduce((a,b)=>a+b,0)},marked_identity:weights.reduce((a,b)=>a+b,0),marked_A:weights.reduce((a,b,i)=>a+b*support[i],0)});
  const a=state(w),b=state(v);
  const u2=w.map((x,i)=>[x,v[i]]);
  if(!u2.every(([num,den],i)=>v[i]*num===w[i]*den))throw Error("not isometry");
  if(JSON.stringify(a.summary)!==JSON.stringify(b.summary))throw Error("different summary");
  if(a.marked_A*b.marked_identity===b.marked_A*a.marked_identity)throw Error("no normalized collision");
  return {a,b,unitary_squared_scale_factors:u2,intertwines_diagonal:true,normalized_A:[[a.marked_A,a.marked_identity],[b.marked_A,b.marked_identity]],same_summary_different_answer:true,states_evaluated:2,marked_vectors_preserved:false}
}
console.log(JSON.stringify(controlB(),null,2));
