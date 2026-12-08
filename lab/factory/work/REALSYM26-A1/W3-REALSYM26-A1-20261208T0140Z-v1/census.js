// exact frozen five fixtures; run node census.js
function census(){
 const abs=x=>x<0n?-x:x;const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){let c=a%b;a=b;b=c}return a};
 const z=(a,b=0n,d=1n)=>{if(d===0n)throw Error("zero denominator");if(d<0n){a=-a;b=-b;d=-d}const g=gcd(gcd(a,b),d);return [a/g,b/g,d/g]};
 const add=(x,y)=>z(x[0]*y[2]+y[0]*x[2],x[1]*y[2]+y[1]*x[2],x[2]*y[2]);
 const neg=x=>z(-x[0],-x[1],x[2]);const bar=x=>z(x[0],-x[1],x[2]);
 const mul=(x,y)=>z(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0],x[2]*y[2]);
 const div=(x,y)=>mul(x,z(y[0]*y[2],-y[1]*y[2],y[0]*y[0]+y[1]*y[1]));
 const zero=x=>x[0]===0n&&x[1]===0n;const eq=(x,y)=>zero(add(x,neg(y)));
 const O=z(0n),I=z(1n),ii=z(0n,1n);
 const trim=p=>{while(p.length>1&&zero(p[p.length-1]))p.pop();return p};
 const pa=(p,q)=>trim(Array.from({length:Math.max(p.length,q.length)},(_,i)=>add(p[i]||O,q[i]||O)));
 const pm=(p,q)=>{const r=Array.from({length:p.length+q.length-1},()=>O);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)r[i+j]=add(r[i+j],mul(p[i],q[j]));return trim(r)};
 const ev=(p,x)=>p.reduceRight((a,b)=>add(mul(a,x),b),O);
 const deriv=p=>p.slice(1).map((v,i)=>mul(v,z(BigInt(i+1))));
 const prod=roots=>roots.reduce((a,r)=>pm(a,[neg(r),I]),[I]);
 const simple=terms=>{let roots=terms.map(t=>t[0]);return {roots,D:prod(roots),N:terms.reduce((a,t,i)=>pa(a,prod(roots.filter((_,j)=>j!==i)).map(v=>mul(v,t[1]))),[O])}};
 const p=z(1n,2n,2n),q=z(3n,0n,4n),c=z(2n,1n);
 const roots4=[p,z(1n,4n,2n),z(3n,4n,4n),z(3n,8n,4n)];
 const inputs=[simple([[p,c],[bar(p),bar(c)],[q,I]]),simple([[p,c],[bar(p),c],[q,I]]),simple([[p,c],[q,I]]),simple([[p,c],[bar(p),bar(c)],[q,neg(I)]]),{roots:roots4,D:prod(roots4),N:prod([z(3n),z(4n),z(5n)]).map(v=>mul(v,ii))}];
 const rat=(a,d)=>{let g=gcd(a,d);return `${a/g}/${d/g}`};
 const enc=x=>[rat(x[0],x[2]),rat(x[1],x[2])];
 return inputs.map(({roots,N,D},index)=>{
  const distinct=roots.every((x,i)=>roots.every((y,j)=>i===j||!eq(x,y)));
  const rootChecks=roots.map(r=>({root:enc(r),D:enc(ev(D,r)),N:enc(ev(N,r)),Dprime:enc(ev(deriv(D),r))}));
  if(!distinct||rootChecks.some(x=>x.D.some(y=>y!=="0/1")||x.N.every(y=>y==="0/1")||x.Dprime.every(y=>y==="0/1")))throw Error("root guard");
  const residues=roots.map(r=>div(ev(N,r),ev(deriv(D),r)));
  const lhs=pm(N,D.map(bar)),rhs=pm(N.map(bar),D),len=Math.max(lhs.length,rhs.length);
  const comparison=Array.from({length:len},(_,i)=>({degree:i,lhs:enc(lhs[i]||O),rhs:enc(rhs[i]||O),equal:eq(lhs[i]||O,rhs[i]||O)}));
  const pairChecks=roots.map((r,i)=>{let j=roots.findIndex(s=>eq(s,bar(r)));return {root:enc(r),residue:enc(residues[i]),partner:j<0?null:j,residueMatches:j<0?null:eq(residues[j],bar(residues[i]))}});
  const real=roots.map((r,i)=>r[1]===0n?i:-1).filter(i=>i>=0);
  const samples=[3,4,5,6].map(x=>{const X=z(BigInt(x));let v=div(ev(N,X),ev(D,X));return {x,value:enc(v),imag:rat(v[1],v[2])}});
  return {fixture:"F"+index,coefficientsAscending:{N:N.map(enc),D:D.map(enc)},distinct,rootChecks,comparison,reflection:comparison.every(x=>x.equal),pairChecks,supportPaired:pairChecks.every(x=>x.partner!==null),residuesPaired:pairChecks.every(x=>x.residueMatches===true),realResiduePositivity:real.length===0?"vacuous-no-real-poles":real.every(i=>residues[i][1]===0n&&residues[i][0]>0n),samples}
 })
}
console.log(JSON.stringify(census(),null,2));
