function audit(){
 const rows=[];
 for(const future of [4,7])for(const [name,d,label] of [["K4-a",3,4],["circle-a",4,4],["circle-u",4,8],["circle-mixed",4,12]]){
  const all=Array.from({length:1<<d},(_,i)=>i);
  const spans=[[0,1,2,3],[0,2],[0,2,future,2^future]];
  const rep=(i,x)=>Math.min(...spans[i].map(b=>b^x));
  const spaces=spans.map((_,i)=>[...new Set(all.map(x=>rep(i,x)))]);
  const x0=rep(0,label);
  const lin=spaces.map((sp,i)=>{let fs=[];for(let m=0;m<1<<(sp.length-1);m++){
    const f=x=>{let j=sp.indexOf(x);return j===0?0:(m>>(j-1))&1};
    if(sp.every(x=>sp.every(y=>f(rep(i,x^y))===(f(x)^f(y)))))fs.push(f);
  }return fs;});
  let retractions=0;
  for(const l of lin[0])if(l(x0)===1)for(const m of lin[1])for(const rr of lin[2])if(spaces[1].every(x=>m(x)===l(rep(0,x))&&m(x)===rr(rep(2,x))))retractions++;
  const lifts=spaces[1].filter(x=>rep(0,x)===x0);
  const paths=lifts.filter(x=>x!==0&&rep(2,x)!==0);
  const chains=all.filter(z=>rep(0,z)===x0);
  const fixed=chains.filter(z=>spaces.every((_,i)=>rep(i,z)!==0));
  const expected=name==="circle-u"||name==="circle-mixed";
  if((retractions>0)!==expected||paths.length!==(expected?2:1)||fixed.length!==(expected?4:2))throw Error("control mismatch");
  rows.push({future:future===4?"a":"b",name,dimensions:spaces.map(s=>Math.log2(s.length)),retractions,lifts:lifts.length,nonzero_paths:paths.length,initial_chains:chains.length,nonzero_fixed_chains:fixed.length,split_fixed_chains:retractions?fixed.length:0,union_span_member:!expected});
 }
 return rows;
}
console.log(JSON.stringify(audit(), null, 2));
