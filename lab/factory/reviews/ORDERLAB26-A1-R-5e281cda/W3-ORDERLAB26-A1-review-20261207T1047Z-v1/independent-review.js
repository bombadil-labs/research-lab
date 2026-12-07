function independentReview(source){
 const profiles=[[[5,0],[5,0],[5,0],[5,0]],[[5,0],[-5,0],[5,0],[-5,0]],[[5,0],[0,5],[-5,0],[0,-5]],[[5,0],[3,4],[0,-5],[-5,0]],[[5,0],[10,0],[0,-5],[-5,0]]];
 const signals=Array.from({length:625},(_,n)=>[125,25,5,1].map(k=>Math.floor(n/k)%5-2));
 const pairs=[0,1,2,3,4].flatMap(a=>[2,3,4,5,6,8].map(b=>[a,b]));
 const canonical=o=>JSON.stringify(o,(_,v)=>v&&typeof v==="object"&&!Array.isArray(v)?Object.fromEntries(Object.entries(v).sort(([a],[b])=>a.localeCompare(b))):v);
 let errors=[], count=0, rays=0, controls=0;
 const eq=(a,b,label)=>{if(canonical(a)!==canonical(b))errors.push(label)};
 let summary=profiles.map((z,i)=>{
  const p=source.profiles[i]; eq(z,p.z5,`profile ${i}`);
  const obs=g=>{const v=g.map((x,j)=>x*(j+1));return {g,P:v.reduce((s,x)=>s+Math.max(0,x),0),S:v.reduce((s,x)=>s+x,0),X:v.reduce((s,x,j)=>s+x*z[j][0],0),Y:v.reduce((s,x,j)=>s+x*z[j][1],0)}};
  const pass=(o,a,b)=>{const bound=5n*(BigInt(b)*BigInt(o.P)-BigInt(a)*BigInt(o.S));return bound>=0n&&((2n*BigInt(o.X))**2n+(2n*BigInt(o.Y))**2n)<=bound**2n};
  const all=signals.map(obs);
  let valid=[], failAt04,failAt12;
  pairs.forEach(([a,b],j)=>{const bad=all.filter(o=>!pass(o,a,b));count+=all.length;eq({a2:a,b2:b,pass:625-bad.length,fail:bad.length,first_failure:bad[0]??null},p.rows[j],`${i}:${a}:${b}`);if(!bad.length)valid.push([a,b]);if(a===0&&b===8)failAt04=bad.length;if(a===2&&b===4)failAt12=bad.length});
  const checkFixture=(row,g,label)=>{const o=obs(g);eq({...o,pass_pairs:pairs.filter(([a,b])=>pass(o,a,b))},row,label)};
  let j=0;for(const m of [1,2,4,8])for(let k=0;k<4;k++)for(const sign of [-1,1]){checkFixture(p.rays[j++],Array.from({length:4},(_,l)=>l===k?m*sign:0),`ray ${i}:${j}`);rays++;}
  for(const [name,g] of Object.entries({zero:[0,0,0,0],positive:[1,1,1,1],negative:[-1,-1,-1,-1],mixed:[1,-1,1,-1],phase_aligned:[2,0,0,0],cancellation:[2,1,0,0]})){checkFixture(p.controls[name],g,`control ${i}:${name}`);controls++;}
  const cancel=all.find(o=>o.X===0&&o.Y===0&&(o.P>0||o.S!==0))??null;
  eq(cancel,p.first_nontrivial_exact_cancellation,`cancel ${i}`);eq(valid,p.valid_pairs,`valid ${i}`);eq([0,1,2,3,4].map(a=>[a,valid.find(([aa])=>aa===a)?.[1]??null]),p.min_b_by_a,`min ${i}`);eq(all.filter(o=>o.S>o.P).length,p.G_fail,`G ${i}`);
  return {i,valid,failAt04,failAt12,cancellation:cancel?.g??null};
 });
 eq(count,source.total_comparisons,"total");eq(signals.length,source.signals_per_profile,"signals");return {count,rays,controls,real_checks:profiles.length*signals.length,errors,summary};
}
const fs=require('node:fs'); console.log(JSON.stringify(independentReview(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));
