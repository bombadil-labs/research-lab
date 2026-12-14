// ZIGCERT26-A1: exact F2 chain checks; node replay.js
const assert=(p,m)=>{if(!p)throw Error(m)};
const edge=(a,b)=>[a,b].sort((x,y)=>x-y).join(",");
const bd=t=>[edge(t[0],t[1]),edge(t[0],t[2]),edge(t[1],t[2])];
const sum=(...xs)=>{let s=new Set;for(let x of xs)for(let e of x)s.has(e)?s.delete(e):s.add(e);return s};
const eq=(a,b)=>sum(a,b).size===0;
const cyc=s=>{let v=new Set;for(let e of s)for(let x of e.split(","))v.has(x)?v.delete(x):v.add(x);return v.size===0};
const span=ts=>Array.from({length:2**ts.length},(_,k)=>sum(...ts.filter((_,j)=>k>>j&1).map(bd)));
const contains=(arr,s)=>arr.some(z=>eq(z,s));
const rows=[];
for(let n of [1,2,4,8]){
 let ts=Array.from({length:n},(_,i)=>[0,i+1,i+2]), rem=ts.slice(1), C=new Set(bd([0,n+2,n+3])), P=Array.from({length:n-1},(_,i)=>edge(0,i+2));
 let edges=new Set([...ts.flatMap(bd),...C]), verts=new Set([...edges].flatMap(e=>e.split(",")));
 let before=span(ts),after=span(rem),d=new Set(bd(ts[0])),boundary=sum(...ts.map(bd));
 assert(verts.size===n+4&&edges.size===2*n+4,"counts");
 assert(before.length===new Set(before.map(s=>[...s].sort().join(";"))).size,"B2 injective");
 assert(edges.size-verts.size+1-ts.length===1 && edges.size-verts.size+1-rem.length===2,"H1 dimensions");
 assert(!contains(before,C)&&contains(before,d)&&!contains(after,d)&&!contains(after,C)&&!contains(after,sum(C,d)),"class independence");
 let lifts=after.map(a=>sum(C,d,a));let protectedLifts=lifts.filter(z=>P.every(e=>!z.has(e)));
 assert(lifts.every(z=>cyc(z)&&[...z].every(e=>edges.has(e))&&contains(before,sum(z,C))),"cycle/arrow");
 assert(protectedLifts.length===1&&eq(protectedLifts[0],sum(C,boundary)),"forced boundary");
 let min=Math.min(...lifts.map(z=>sum(z,C).size)), cost=sum(protectedLifts[0],C).size;
 assert(min===3&&cost===n+2&&P.every(e=>!C.has(e)),"cost");
 assert(contains(before,sum(C,C))&&contains(after,sum(C,C)),"no edit");
 let alternate=after.map(a=>sum(C,a)).filter(z=>P.every(e=>!z.has(e)));
 assert(alternate.some(z=>eq(z,C)),"alternate lift");
 rows.push({n,edges:edges.size,vertices:verts.size,protected:P.length,enumerated:lifts.length,protectedSolutions:protectedLifts.length,protectedRecourse:cost,unprotectedRecourse:min,alternateRecourse:0,arrowWitnessTriangles:n});
}
// Unique surviving chosen class under forward filling of a second circle.
let C=new Set(bd([0,1,2])),D=new Set(bd([0,3,4]));
assert(cyc(C)&&cyc(D)&&!contains(span([[0,3,4]]),C),"surviving class");
rows.push({control:"two circles wedge, fill second",h1Before:2,h1After:1,recourse:0,protectedReadout:"C unchanged"});
console.log(JSON.stringify(rows,null,2));
