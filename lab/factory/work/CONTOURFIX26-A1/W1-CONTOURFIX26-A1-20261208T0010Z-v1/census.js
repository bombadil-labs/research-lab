function census(){
 const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
 const q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return [a/g,b/g]};
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]), cmp=(a,b)=>{let d=a[0]*b[1]-b[0]*a[1];return d<0n?-1:d>0n?1:0},abs=a=>q(a[0]<0n?-a[0]:a[0],a[1]),fmt=a=>a[1]===1n?String(a[0]):a.join("/");
 const anchor=[q(2087,4158),q(1)], sym=(b,g)=>[[b,g],[b,q(-g[0],g[1])]], A=[anchor,[anchor[0],q(-1)]];
 const s1=[[q(3,8),q(0)],...sym(q(3,4),q(261,2))],s2=[...sym(q(1,3),q(130)),...sym(q(2,5),q(131)),...sym(q(3,4),q(130))],s3=[...sym(q(1,8),q(261,2)),...sym(q(3,8),q(132))];
 const uniq=(arr,key)=>[...new Map(arr.map(a=>[key(a),a])).values()], key=p=>p.map(fmt).join(",");
 const cases=[[],s1,s2,s3,[...s1,...s2,...s3]].map((extra,i)=>{
 let all=uniq([...A,...extra],key),local=all.filter(([b,g])=>cmp(b,q(1,4))>=0&&cmp(b,q(3))<=0&&cmp(abs(g),q(131))<=0),n=local.length;
 let heights=uniq(local.map(p=>abs(p[1])),fmt).sort(cmp),reals=uniq(local.map(p=>p[0]),fmt).sort(cmp);
 function choose(values,candidates){let trials=[],comparisons=0;for(let c of candidates){let hit=false;for(let v of values){comparisons++;if(cmp(c,v)===0)hit=true;}trials.push({candidate:fmt(c),hit});if(!hit)return {value:c,trials,comparisons};}throw Error("no candidate")}
 let R=choose(heights,Array.from({length:n+1},(_,j)=>add(q(130),q(j,n)))),a=choose(reals,Array.from({length:n+1},(_,j)=>add(q(1,4),q(j+1,4*(n+2)))));
 function boundary(p,a,R){let [b,g]=p;g=abs(g);return ((cmp(b,a)===0||cmp(b,q(3))===0)&&cmp(g,R)<=0)||(cmp(g,R)===0&&cmp(b,a)>=0&&cmp(b,q(3))<=0)}
 const anchorInside=cmp(anchor[0],a.value)>0&&cmp(anchor[0],q(3))<0&&cmp(abs(anchor[1]),R.value)<0;
 const square=q(R.value[0]*R.value[0],R.value[1]*R.value[1]);
 return {fixture:"S"+i,all:all.map(key),local:local.map(key),excluded:all.filter(p=>!local.includes(p)).map(key),n,heights:heights.map(fmt),reals:reals.map(fmt),R:fmt(R.value),a:fmt(a.value),R_trials:R.trials,a_trials:a.trials,R_comparisons:R.comparisons,a_comparisons:a.comparisons,anchorInside,boundary:all.filter(p=>boundary(p,a.value,R.value)).map(key),R_gt_anchor:cmp(R.value,q(1))>0,R2_guard:cmp(square,q(16641))>=0,midpointBoundary:all.filter(p=>boundary(p,q(3,8),q(261,2))).map(key),midpointForbiddenHeight:heights.some(h=>cmp(h,q(261,2))===0),midpointForbiddenReal:reals.some(b=>cmp(b,q(3,8))===0)};
 });
 const proxy=Array.from({length:9},(_,i)=>{let k=i+4,den=2**k;return {k,rho:fmt(add(q(3,8),q(1,den))),clearance:fmt(q(1,den)),abs_value:String(den)}});
 return {theta:"1/2",d:1,A:"2079/4",R1:131,anchor:anchor.map(fmt),comparison_rule:"Full scan of sorted unique forbidden coordinates for each candidate, including successful candidate; no short circuit.",cases,proxy};
}
console.log(JSON.stringify(census(),null,2));
