// RH26-C2 frozen grid, diagnostic only. Run: node checks.js
const {cos, sin, exp, PI, sqrt} = Math;
const signals = {
 periodic:t=>cos(t), harmonic:t=>cos(t)+cos(2*t+PI/3),
 irrational:t=>cos(t)+cos(sqrt(2)*t),
 near_cancel:t=>cos(t)-cos(t+.001), tiny:t=>cos(t/10000),
 negative_dc:t=>cos(t)-2, zero:t=>cos(t)-cos(t),
 mixed_lower:t=>cos(t)+exp(-t/8)*cos(3*t),
 mixed_higher:t=>cos(t)-2*exp(t/8)
};
const grid=Array.from({length:10001},(_,i)=>i/50);
const rows=Object.entries(signals).map(([name,p])=>{
 const y=grid.map(p);
 return {name,min:Math.min(...y),max:Math.max(...y),
 positive:y.filter(v=>v>1e-12).length,
 windows:[2,10,30,100].map(U=>{
 const vals=grid.filter(t=>t>=U&&t<=1.5*U).map(t=>[p(t),p(t)-exp(-t/8)]);
 return {U,max_normalized:Math.max(...vals.map(x=>x[0])),max_margin:Math.max(...vals.map(x=>x[1]))};
 })};
});
// These checks illustrate analytically certified witnesses, not proofs by floating point.
const assert=(condition)=>{if(!condition)throw Error("diagnostic check failed")};
assert(cos(0)+cos(PI/3)>1.49);
assert(Math.abs((cos(3*PI/2-.0005)-cos(3*PI/2+.0005))+2*sin(.0005))<1e-12);
assert(Math.abs((cos(PI/2-.0005)-cos(PI/2+.0005))-2*sin(.0005))<1e-12);
assert(cos(2.5)<0&&cos(3.75)<0);
assert(cos(PI-.05)<0&&cos(PI+.05)<0);
assert(rows.find(r=>r.name==="negative_dc").max<=-1);
assert(rows.find(r=>r.name==="zero").max===0);
assert(rows.find(r=>r.name==="mixed_higher").max<=-1);
console.log(JSON.stringify({grid:"0..200 step 1/50; positive threshold 1e-12; binary64 diagnostic",beta:.75,theta:.625,rows},null,2));
