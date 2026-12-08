function reproduce(target) {
 const z=[0n,0n],one=[1n,0n],I=[0n,1n],g=(a,b=0)=>[BigInt(a),BigInt(b)],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],cj=a=>[a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
 const abs=x=>x<0n?-x:x,gcd=(a,b)=>b===0n?abs(a):gcd(b,a%b),frac=(a,b)=>{if(b===0n)throw Error("zero denominator");if(b<0n){a=-a;b=-b}let d=gcd(a,b);return `${a/d}/${b/d}`},enc=(a,b=1n)=>a.map(x=>frac(x,b)),div=(a,b)=>enc(mul(a,cj(b)),mul(b,cj(b))[0]);
 const pa=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>add(a[i]||z,b[i]||z)),pm=(a,b)=>{let c=Array.from({length:a.length+b.length-1},()=>z);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=add(c[i+j],mul(a[i],b[j]));return c},prod=roots=>roots.reduce((p,r)=>pm(p,[neg(r),one]),[one]),ev=(p,x)=>p.reduceRight((v,a)=>add(mul(v,x),a),z),der=p=>p.slice(1).map((a,i)=>mul(a,g(i+1)));
 const p=g(2,4),q=g(3),c=g(2,1),fixtures=[
 [[p,cj(p),q],[c,cj(c),one]],
 [[p,cj(p),q],[c,c,one]],
 [[p,q],[c,one]],
 [[p,cj(p),q],[c,cj(c),neg(one)]],
 [[p,g(2,8),g(3,4),g(3,8)],null]
 ];
 const actual=fixtures.map(([roots,res],i)=>{
  let n=roots.length,D=prod(roots),N=res?roots.reduce((a,_,j)=>pa(a,prod(roots.filter((_,k)=>j!==k)).map(x=>mul(x,res[j]))),[z]):prod([g(12),g(16),g(20)]).map(x=>mul(x,I));
  const pow=k=>4n**BigInt(k),nc=N.map((a,j)=>enc(a,pow(n-1-j))),dc=D.map((a,j)=>enc(a,pow(n-j))),dp=der(D),rootChecks=roots.map(r=>({root:enc(r,4n),D:enc(ev(D,r),pow(n)),N:enc(ev(N,r),pow(n-1)),Dprime:enc(ev(dp,r),pow(n-1))}));
  const lhs=pm(N,D.map(cj)),rhs=pm(N.map(cj),D),comparison=lhs.map((a,j)=>({degree:j,lhs:enc(a,pow(2*n-1-j)),rhs:enc(rhs[j],pow(2*n-1-j)),equal:eq(a,rhs[j])}));
  const residues=roots.map(r=>div(ev(N,r),ev(dp,r))),pairChecks=roots.map((r,j)=>{const k=roots.findIndex(t=>eq(t,cj(r)));return {root:enc(r,4n),residue:residues[j],partner:k<0?null:k,residueMatches:k<0?null:eq(mul(ev(N,roots[k]),cj(ev(dp,r))),mul(cj(ev(N,r)),ev(dp,roots[k])))}}),real=roots.map((r,j)=>[r,j]).filter(([r])=>r[1]===0n),pos=real.length?real.every(([r,j])=>residues[j][1]==="0/1"&&!residues[j][0].startsWith("-")&&residues[j][0]!=="0/1"):"vacuous-no-real-poles",samples=[3,4,5,6].map(x=>{let value=div(mul(g(4),ev(N,g(4*x))),ev(D,g(4*x)));return {x,value,imag:value[1]}});
  return {fixture:"F"+i,coefficientsAscending:{N:nc,D:dc},distinct:roots.every((r,j)=>roots.findIndex(t=>eq(t,r))===j),rootChecks,comparison,reflection:comparison.every(x=>x.equal),pairChecks,supportPaired:pairChecks.every(x=>x.partner!==null),residuesPaired:pairChecks.every(x=>x.residueMatches===true),realResiduePositivity:pos,samples};
 });
 let count=0,errors=[];function compare(a,b,path){if(a!==null&&typeof a==="object"){if(!b||typeof b!=="object"){errors.push({path,a,b});return}if(Object.keys(a).length!==Object.keys(b).length)errors.push({path,keysA:Object.keys(a),keysB:Object.keys(b)});for(const k of Object.keys(a))compare(a[k],b[k],path+"."+k)}else{count++;if(a!==b)errors.push({path,a,b})}}compare(actual,target.fixtures,"fixtures");return {count,errors,fixtures:actual};
}
const fs=require('node:fs'); const result=reproduce(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))); console.log(JSON.stringify(result,null,2)); if(result.errors.length)process.exitCode=1;
