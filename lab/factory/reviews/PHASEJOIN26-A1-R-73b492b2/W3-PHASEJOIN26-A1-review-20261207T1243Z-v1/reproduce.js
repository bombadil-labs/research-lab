// Independent exact reproduction; node reproduce.js CENSUS.json
const fs=require('fs');
function reproduce(){
 const profiles={constant:[[5,0],[5,0],[5,0],[5,0]],alternating:[[5,0],[-5,0],[5,0],[-5,0]],quarter:[[5,0],[-5,0],[0,5],[0,-5]],rational:[[5,0],[-5,0],[3,4],[-3,-4]]};
 const partitions={"12|34":[[0,1],[2,3]],"13|24":[[0,2],[1,3]]}, rows=[];
 for(const [profile,z] of Object.entries(profiles))for(const [partition,blocks] of Object.entries(partitions)){
 let lossy=new Map(),rich=new Map(),witnesses={},globalFailures=0,localFailures=0,triangleStrict=0,triangleEqual=0,triangleFailures=0,rank=0;
 for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++){
 let g=[a,b,c,d]; const stats=ix=>{let P=0,S=0,x=0,y=0;for(const i of ix){P+=Math.max(g[i],0);S+=g[i];x+=z[i][0]*g[i];y+=z[i][1]*g[i]}return {P,S,x,y,Q:x*x+y*y}};
 let A=stats(blocks[0]),B=stats(blocks[1]),T=stats([0,1,2,3]),v={g,A,B,P:T.P,S:T.S,Q:T.Q,rank:rank++};
 const fail=t=>2*t.P-t.S<0||t.Q>25*(2*t.P-t.S)**2;
 globalFailures+=Number(fail(T));localFailures+=Number(fail(A))+Number(fail(B));
 // Independent classification via Cauchy-Schwarz dot product; equality requires aligned nonzero vectors or zero.
 let dot=A.x*B.x+A.y*B.y,cross=A.x*B.y-A.y*B.x;
 if(dot>0&&dot*dot>A.Q*B.Q)triangleFailures++;
 else if(!A.Q||!B.Q||(cross===0&&dot>0))triangleEqual++;
 else triangleStrict++;
 let lk=JSON.stringify([A.P,A.S,A.Q,B.P,B.S,B.Q]),rk=JSON.stringify([A.P,A.S,A.x,A.y,B.P,B.S,B.x,B.y]);
 if(!lossy.has(lk))lossy.set(lk,[]);lossy.get(lk).push(v);
 if(!rich.has(rk))rich.set(rk,new Set());rich.get(rk).add(T.Q);
 let flags={zero_block:!A.Q||!B.Q,aligned:!!A.Q&&!!B.Q&&cross===0&&dot>0,opposite:!!A.Q&&!!B.Q&&cross===0&&dot<0,orthogonal:!!A.Q&&!!B.Q&&dot===0,all_positive:g.every(n=>n>0),mixed_sign:g.some(n=>n>0)&&g.some(n=>n<0)};
 for(const [k,on] of Object.entries(flags))if(on&&!(k in witnesses))witnesses[k]=v;
 }
 let pairs=[];for(const xs of lossy.values()){let y=xs.find(x=>x.Q!==xs[0].Q);if(y)pairs.push([xs[0],y])}pairs.sort((a,b)=>a[0].rank-b[0].rank||a[1].rank-b[1].rank);
 rows.push({profile,partition,records:rank,globalFailures,localFailures,triangleStrict,triangleEqual,triangleFailures,richFailures:[...rich.values()].filter(s=>s.size>1).length,lossyKeys:lossy.size,collisionFibres:pairs.length,richKeys:rich.size,firstCollision:pairs[0]||null,witnesses});
 }return rows;
}
const stable=v=>v===null||typeof v!=="object"?JSON.stringify(v):Array.isArray(v)?"["+v.map(stable).join(",")+"]":"{"+Object.keys(v).sort().map(k=>JSON.stringify(k)+":"+stable(v[k])).join(",")+"}";
const rows=reproduce();const input=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const differences=[];for(let i=0;i<rows.length;i++)for(let k of Object.keys(rows[i]))if(stable(rows[i][k])!==stable(input.rows[i][k]))differences.push({i,k,actual:rows[i][k],expected:input.rows[i][k]});console.log(JSON.stringify({differences,rows},null,2));process.exitCode=Number(differences.length>0);
