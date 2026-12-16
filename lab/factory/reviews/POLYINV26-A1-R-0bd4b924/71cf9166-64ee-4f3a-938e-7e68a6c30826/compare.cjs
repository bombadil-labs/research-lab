// Independent truth-table composition / Mobius / truth-vector elimination.
// Input: exact author checks.json at b7dc1df7b0673958791836b5dd42aec7047d768d.
function compare(raw){
const add=(a,b)=>a.split(",").map((x,i)=>+x + +b.split(",")[i]).join(",");
const mon=(a)=>a.split("|"), uniq=a=>[...new Set(a)].sort(), setkey=a=>a.slice().sort().join("|");
const check=(p,msg)=>{if(!p)throw Error(msg)};
let rows=[], assignments=0,rankTotal=0,topFail=0,truthColumns=0, hullTests=0;
for(const [i,c] of raw.cases.entries()){
 const S=uniq(c.D.flatMap(mon).flatMap(a=>c.P.map(b=>add(a,b)))), index=new Map(S.map((s,i)=>[s,i])), m=S.length;
 const bits=(a)=>a.reduce((z,s)=>z|(1<<index.get(s)),0), pop=x=>{let n=0;while(x){x&=x-1;n++}return n};
 const vec=(D)=>{const compiled=D.map(mon).map(a=>({de:a.map(s=>c.P.map(t=>1<<index.get(add(s,t)))),ed:c.P.map(t=>bits(a.map(s=>add(s,t))))}));let V=0n,truth=new Uint8Array(1<<m);for(let x=0;x<truth.length;x++){let y=0;for(const d of compiled){let a=1;for(const terms of d.de){let parity=0;for(const t of terms)parity^=+(!!(x&t));a&=parity}y^=a;for(const k of d.ed)y^=+((x&k)===k)}truth[x]=y;if(y)V|=1n<<BigInt(x)}return {V,truth}};
 const target=(H)=>{let z=0n;for(let x=0;x<1<<m;x++){let y=0;for(const a of H.map(mon)) {const k=bits(a);y^=+((x&k)===k)}if(y)z|=1n<<BigInt(x)}return z};
 const val=vec(c.D);check(val.V===target(c.H),"truth "+i);assignments+=val.truth.length;check(val.truth.length===c.direct.assignments,"direct count");
 const coeff=val.truth.slice();for(let j=0;j<m;j++)for(let k=0;k<coeff.length;k++)if(k&(1<<j))coeff[k]^=coeff[k^(1<<j)];
 const H=Array.from(coeff.entries()).filter(([k,a])=>a).map(([k])=>setkey(S.filter((_,j)=>k&(1<<j))));check(JSON.stringify(H.sort())===JSON.stringify(c.H.slice().sort()),"ANF "+i);
 if(c.inverse){const d=c.d,B=c.inverse.B;let cols=[];for(let k=1;k<(1<<B.length);k++)if(pop(k)>=2&&pop(k)<=d)cols.push(setkey(B.filter((_,j)=>k&(1<<j))));const piv=new Map();
 const reduce=(v,w)=>{while(v){let b=v.toString(2).length-1;let p=piv.get(b);if(!p)break;v^=p.v;w^=p.w}return {v,w}};
 for(const [j,col] of cols.entries()){const x=reduce(vec([col]).V,1n<<BigInt(j));if(x.v)piv.set(x.v.toString(2).length-1,x);truthColumns++}
 check(cols.length===c.inverse.columns&&piv.size===c.inverse.rank,"rank "+i);rankTotal+=piv.size;
 const x=reduce(val.V,0n);check(!x.v,"inverse "+i);const sol=cols.filter((_,j)=>x.w&(1n<<BigInt(j))).sort();check(JSON.stringify(sol)===JSON.stringify(c.inverse.solution.slice().sort()),"solution "+i);
 if(c.topOnlyInverse){const top=H.filter(a=>mon(a).length===d);check(reduce(target(top),0n).v!==0n,"top only "+i);topFail++}
 // Check directional hull equality (finite selected directions, not proof).
 const u=uniq(c.D.filter(a=>mon(a).length>1).flatMap(mon)),h=uniq(H.flatMap(mon));
 const dirs=u[0].includes(",")?[[1,0],[0,1],[1,1],[1,-1],[2,1],[1,2],[-1,2],[2,-1]]:[[1]];
 for(const a of dirs){const ext=(s)=>{const q=s.map(v=>v.split(",").reduce((z,x,j)=>z+ +x*a[j],0));return [Math.min(...q),Math.max(...q)]};const x=ext(u),p=ext(c.P),y=ext(h);check(x[0]+p[0]===y[0]&&x[1]+p[1]===y[1],"hull "+i);hullTests++}
 rows.push({i,assignments:val.truth.length,columns:cols.length,rank:piv.size,topOnlyRejected:!!c.topOnlyInverse});
 }else rows.push({i,assignments:val.truth.length,pureShiftZero:val.V===0n});
}
return {rows,assignments,rankTotal,topFail,truthColumns,hullTests};
}
if(require.main===module) console.log(JSON.stringify(compare(JSON.parse(require("fs").readFileSync(process.argv[2],"utf8"))),null,2));
