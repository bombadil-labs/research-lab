function census(){
const profiles={constant:[[5,0],[5,0],[5,0],[5,0]],alternating:[[5,0],[-5,0],[5,0],[-5,0]],quarter:[[5,0],[-5,0],[0,5],[0,-5]],rational:[[5,0],[-5,0],[3,4],[-3,-4]]};
const partitions={"12|34":[[0,1],[2,3]],"13|24":[[0,2],[1,3]]};const rows=[];
function block(g,z,ids){let P=0,S=0,x=0,y=0;for(const j of ids){P+=Math.max(0,g[j]);S+=g[j];x+=z[j][0]*g[j];y+=z[j][1]*g[j]}return {P,S,x,y,Q:x*x+y*y}}
function pass(P,S,Q){let t=5*(2*P-S);return t>=0&&Q<=t*t}
for(const [profile,z] of Object.entries(profiles))for(const [partition,ids] of Object.entries(partitions)){
let groups=new Map(),rich=new Map(),witnesses={},counts={records:0,globalFailures:0,localFailures:0,triangleStrict:0,triangleEqual:0,triangleFailures:0,richFailures:0};let rank=0;
for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++){
let g=[a,b,c,d],A=block(g,z,ids[0]),B=block(g,z,ids[1]),P=A.P+B.P,S=A.S+B.S,x=A.x+B.x,y=A.y+B.y,Q=x*x+y*y;
let dot=A.x*B.x+A.y*B.y,cross=A.x*B.y-A.y*B.x,delta=Q-A.Q-B.Q,product=4*A.Q*B.Q;
let eq=delta>=0&&delta*delta===product,ok=delta<=0||delta*delta<=product;
let rec={g,A,B,P,S,Q,rank:rank++};counts.records++;counts.globalFailures+=!pass(P,S,Q);counts.localFailures+=!pass(A.P,A.S,A.Q)+!pass(B.P,B.S,B.Q);counts.triangleFailures+=!ok;counts.triangleEqual+=eq;counts.triangleStrict+=ok&&!eq;
let key=JSON.stringify([A.P,A.S,A.Q,B.P,B.S,B.Q]),rk=JSON.stringify([A.P,A.S,A.x,A.y,B.P,B.S,B.x,B.y]);let group=groups.get(key);if(!group){group={first:rec,answers:new Set(),pair:null};groups.set(key,group)}group.answers.add(Q);if(Q!==group.first.Q&&!group.pair)group.pair=[group.first,rec];
let old=rich.get(rk);if(old!==undefined&&old!==Q)counts.richFailures++;rich.set(rk,Q);let nonzero=A.Q>0&&B.Q>0;
for(const [k,test] of Object.entries({zero_block:!nonzero,aligned:nonzero&&cross===0&&dot>0,opposite:nonzero&&cross===0&&dot<0,orthogonal:nonzero&&dot===0,all_positive:g.every(v=>v>0),mixed_sign:g.some(v=>v>0)&&g.some(v=>v<0)}))if(test&&!witnesses[k])witnesses[k]=rec;
}
let collisions=[...groups.values()].filter(v=>v.answers.size>1).sort((a,b)=>a.pair[0].rank-b.pair[0].rank||a.pair[1].rank-b.pair[1].rank);
rows.push({profile,partition,...counts,lossyKeys:groups.size,collisionFibres:collisions.length,richKeys:rich.size,firstCollision:collisions[0]?.pair??null,witnesses})
}
return {scale:"x,y are 5 Re/Im Z; Q is 25 |Z|^2; P,S unscaled",domain:"[-2,-1,0,1,2]^4; weights 1; four profiles; two labelled partitions",records:rows.reduce((s,r)=>s+r.records,0),rows}
}
console.log(JSON.stringify(census(),null,2));
