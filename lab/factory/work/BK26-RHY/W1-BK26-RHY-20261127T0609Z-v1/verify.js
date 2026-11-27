function run(){
  const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
  const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b===0n)throw Error("zero denominator");if(b<0n){a=-a;b=-b};let g=gcd(a,b);return [a/g,b/g]};
  const add=([a,b],[c,d])=>Q(a*d+b*c,b*d),neg=([a,b])=>Q(-a,b),sub=(a,b)=>add(a,neg(b)),mul=([a,b],[c,d])=>Q(a*c,b*d),div=([a,b],[c,d])=>Q(a*d,b*c),cmp=(a,b)=>{let n=sub(a,b)[0];return n<0n?-1:n>0n?1:0},show=([a,b])=>`${a}/${b}`,mean=v=>div(v.reduce(add,Q(0)),Q(v.length)),sq=a=>mul(a,a);
  const assert=(condition,label)=>{if(!condition)throw Error(label);checks.push(label)};
  const checks=[];
  const endpoints=[Q(5,2),Q(3)],ratios=[endpoints[0],Q(8,3),Q(93,34),Q(14,5),endpoints[1]];
  function geometry(T,r){let s=div(T,add(Q(3),mul(Q(2),r))),intervals=[s,s,s,mul(s,r),mul(s,r)],onsets=[Q(0)];for(let i=0;i<4;i++)onsets.push(add(onsets[i],intervals[i]));return {s,intervals,onsets}}
  function align(x,y){let d=x.map((a,i)=>sub(a,y[i])),shift=neg(mean(d)),center=d.map(a=>add(a,shift)),mse=mean(center.map(sq));return {shift,center,mse}}
  function serial(a){return {shift:show(a.shift),center:a.center.map(show),mse:show(a.mse)}}
  let rows=[];
  for(let T of [Q(1),Q(2)]){
    let proto=endpoints.map(r=>geometry(T,r));for(let [i,r] of ratios.entries()){
      let x=geometry(T,r),a=proto.map(y=>align(x.onsets,y.onsets)),c=cmp(a[0].mse,a[1].mse),word=x.intervals.map(z=>cmp(z,x.s)===0?"S":"L").join("");
      assert(cmp(x.intervals.reduce(add,Q(0)),T)===0&&x.intervals.every(z=>cmp(z,Q(0))>0),`duration/positive ${show(T)} ${show(r)}`);
      assert(word==="SSSLL"&&cmp(x.intervals[3],x.s)>0,`ordinal ${show(T)} ${show(r)}`);
      assert(c===[-1,-1,0,1,1][i],`classification ${show(T)} ${show(r)}`);
      for(let [j,v] of a.entries()){
        assert(cmp(v.mse,sq(sub(x.s,proto[j].s)))===0,`coefficient identity ${show(T)} ${show(r)} ${j}`);
        assert(cmp(mean(v.center),Q(0))===0,`zero derivative ${show(T)} ${show(r)} ${j}`);
        for(let offset of [Q(-1,17),Q(1,17)])assert(cmp(mean(x.onsets.map((z,k)=>sq(add(sub(z,proto[j].onsets[k]),add(v.shift,offset))))),v.mse)>0,`strict offset ${show(T)} ${show(r)} ${j} ${show(offset)}`);
      }
      rows.push({T:show(T),r:show(r),s:show(x.s),intervals:x.intervals.map(show),onsets:x.onsets.map(show),ordinal:word,alignment_to_prototypes:a.map(serial),winner:c<0?"4/4-associated":c>0?"12/8-associated":"tie"});
    }
    let endpoint=align(proto[1].onsets,proto[0].onsets);
    assert(cmp(endpoint.shift,div(T,Q(48)))===0,`endpoint positive shift ${show(T)}`);
    assert(cmp(endpoint.mse,sq(div(T,Q(72))))===0,`endpoint RMS squared ${show(T)}`);
  }
  for(let i=0;i<5;i++){
    let a=rows[i],b=rows[i+5],parse=s=>Q(...s.split("/").map(BigInt));
    for(let j=0;j<2;j++){assert(cmp(parse(b.alignment_to_prototypes[j].mse),mul(Q(4),parse(a.alignment_to_prototypes[j].mse)))===0,`MSE scale ${i} ${j}`);assert(cmp(parse(b.alignment_to_prototypes[j].shift),mul(Q(2),parse(a.alignment_to_prototypes[j].shift)))===0,`shift scale ${i} ${j}`)}
    assert(a.winner===b.winner,`scale choice ${i}`);
  }
  const coef=[Q(0),Q(1),Q(2),Q(3),Q(3,2)],center=coef.map(a=>sub(a,mean(coef)));
  assert(cmp(mean(center.map(sq)),Q(1))===0,"centered coefficient variance one");
  return {checks_passed:checks.length,checks,coefficient_center:center.map(show),rows,witness:[rows[1],rows[3]].map(x=>({r:x.r,ordinal:x.ordinal,winner:x.winner})),scope:"frozen five r values at T=1,2 only; analytic proof separately"};
}
console.log(JSON.stringify(run(), null, 2));
