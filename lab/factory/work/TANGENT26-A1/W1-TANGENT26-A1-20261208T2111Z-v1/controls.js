function run(){
const n=6, rules=[204,90,30,110], rows=[], adjacent=[], summary={};
const e=(r,s)=>{let out=0;for(let i=0;i<n;i++){let x=((s>>((i+n-1)%n)&1)<<2)|((s>>i&1)<<1)|(s>>((i+1)%n)&1);out|=((r>>x)&1)<<i}return out};
const xor=a=>a.reduce((x,y)=>x^y,0), pop=x=>x.toString(2).replace(/0/g,"").length;
const sub=m=>{let a=[];for(let t=m;;t=(t-1)&m){a.push(t);if(t===0)break}return a};
const bits=m=>Array.from({length:n},(_,j)=>1<<j).filter(b=>b&m);
for(const r of rules){let q={n:0,fail:0,adjFail:0,reconstruction:0,column:0,repairFailures:0,byWeight:{},byOrder:{},cancelledExact:0,individualTermsCancelWithinOrder:0,examples:[],directSameBaseE:0,jacSameBaseE:0,directSameBaseXOR:0,jacSameBaseXOR:0,repairExtraE:0,repairExtraXOR:0};
for(let s=0;s<64;s++){
let y=e(r,s),z=e(r,y),d=s^y;if((s^d)!==y)throw Error("D/I");q.reconstruction++;
let a=Array.from({length:n},(_,j)=>e(r,s^(1<<j))^y), b=Array.from({length:n},(_,j)=>e(r,y^(1<<j))^z);
q.directSameBaseE+=14;q.jacSameBaseE+=14;q.directSameBaseXOR+=12;q.jacSameBaseXOR+=24;
for(let j=0;j<n;j++){let u=1<<j,v=e(r,s^u)^y,w=e(r,e(r,s^u))^z,pred=xor(bits(v).map(bit=>b[Math.log2(bit)]));if(v!==a[j])throw Error("column");q.column++;q.n++;let k=pop(v),diff=w^pred;let bucket=q.byWeight[k]??={n:0,fail:0};bucket.n++;q.jacSameBaseXOR+=k;
let terms=[],orders={},cached={0:z};bits(v).forEach(t=>cached[t]=z^b[Math.log2(t)]);
for(const t of sub(v).filter(t=>pop(t)>=2))cached[t]=e(r,y^t);
let ex=2**k-1-k,rx=ex; // input XOR per extra oracle; cached singleton values already retained at construction, not recomputed in charged model
for(const t of sub(v).filter(t=>pop(t)>=2)){let order=pop(t), val=xor(sub(t).map(h=>cached[h]));terms.push([t,order,val]);orders[order]=(orders[order]??0)^val;rx+=2**order+1;}
let total=xor(terms.map(t=>t[2]));if((pred^total)!==w){q.repairFailures++;throw Error("repair");}
if(terms.some(t=>t[2]!==0)&&diff===0)q.cancelledExact++;
for(const [ord,val] of Object.entries(orders)){let stats=q.byOrder[ord]??={cases:0,nonzeroAggregate:0,nonzeroTermCases:0,zeroAggregateWithNonzeroTerms:0};stats.cases++;if(val)stats.nonzeroAggregate++;if(terms.some(t=>t[1]===Number(ord)&&t[2])){stats.nonzeroTermCases++;if(!val){stats.zeroAggregateWithNonzeroTerms++;q.individualTermsCancelWithinOrder++;}}}
if(diff){q.fail++;bucket.fail++;q.repairExtraE+=ex;q.repairExtraXOR+=rx;if(q.examples.length<3)q.examples.push({s,j,y,v,w,pred,diff,terms,orders});}
rows.push([r,s,j,y,v,w,pred,diff,terms,ex,rx]);
let u2=u|(1<<((j+1)%n)), exact=e(r,s^u2)^y, linear=a[j]^a[(j+1)%n];if(exact!==linear)q.adjFail++;adjacent.push([r,s,j,exact,linear,exact^linear]);
}
}
summary[r]=q;}
return {schema:"tangent26-exact-controls-v1",n,rules,columns:["rule","state","site","E(state)","v","exact_w","linear_w","residual","higher_terms [mask,order,value]","additional_oracle_calls","additional_vector_XOR"],adjacent_columns:["rule","state","site","exact","linear","residual"],rows,adjacent,summary,cost_conventions:{E:"one full synchronous six-site update",XOR:"one six-bit vector XOR, including accumulation from zero; input mask generation, indexing, loads, branches and local E internals not priced",direct_single:[4,2],jac_single:"9 E calls, 14 + popcount(v) XOR (2 for first intervention, 12 for six second-stage columns)",same_base:"all six input queries share y and z; direct 14 E, 12 XOR; tangent 14 E, 24 + sum popcount(v) XOR",repair:"using raw singleton E outputs retained during column construction; each extra support subset costs one E and one input XOR; per higher term XOR from zero over 2^order vertices and one XOR into prediction; totals shown for known failures only, not a predictive repair selector; detecting failures itself requires exact target or a guard"}};
}
console.log(JSON.stringify(run(),null,2));
