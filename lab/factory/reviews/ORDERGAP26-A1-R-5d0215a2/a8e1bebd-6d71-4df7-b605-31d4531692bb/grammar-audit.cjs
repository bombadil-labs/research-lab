function audit() {
  const parity=x=>{let p=0;while(x){p^=1;x&=x-1}return p};
  const bit=(h,x)=>(h>>>x)&1;
  const tuples=(w,j)=>{let out=[];function rec(g){if(g.length<j){for(let v=0;v<w;v++)rec([...g,v]);return}let n=j+g.reduce((a,b)=>a+b,0);if(n<w)return;let key=g.join(",");for(let i=1;i<j;i++)if(g.slice(i).concat(g.slice(0,i)).join(",")<key)return;let sites=[0];for(let i=0;i<j-1;i++)sites.push(sites[i]+1+g[i]);out.push({j,n,sites,g});}rec([]);return out};
  let rows=[],directChecks=0,termTrials=0,productTerms=0,tableAccesses=0;
  for(let w=5;w<=8;w++){
    const ts=[1,2,3].flatMap(j=>tuples(w,j));const pLen=ts.filter(t=>t.j<=2).length;
    const cores=[[0,w-1],...Array.from({length:w-2},(_,i)=>[0,i+1,w-1])];
    const map=new Map();let raw=0;
    for(const C of cores){
      const m=C.length,L=1<<m;const A=Array.from({length:w},(_,i)=>i).filter(i=>!C.includes(i));
      const masks=ts.map(({j,n,sites})=>{
        let target=0;for(const s of sites)for(const a of A)target^=1<<((s+a)%n);
        let choices=sites.map(s=>Array.from({length:L},(_,u)=>C.reduce((v,c,i)=>v^(((u>>i)&1)<<((s+c)%n)),0)));
        let terms=[];function rec(i,x,us){if(i===j){termTrials++;if(x===target)terms.push(us);return;}for(let u=0;u<L;u++)rec(i+1,x^choices[i][u],[...us,u]);}rec(0,0,[]);return terms;
      });
      for(let h=0;h<1<<L;h++){
        if(!C.every((_,i)=>Array.from({length:L},(_,x)=>x).some(x=>bit(h,x)!==bit(h,x^(1<<i)))))continue;
        raw++;let table="",perm=false;
        for(let x=0;x<1<<w;x++){let core=C.reduce((u,c,i)=>u|(((x>>c)&1)<<i),0), lin=A.reduce((u,c)=>u^((x>>c)&1),0);table+=bit(h,core)^lin;tableAccesses++}
        if(map.has(table))continue;
        for(const i of [0,w-1]){let good=true;for(let x=0;x<1<<w;x++){tableAccesses+=2;if(table[x]===table[x^(1<<i)]){good=false;break}}if(good)perm=true;}
        const coeff=Array.from({length:L},(_,u)=>{let c=0;for(let x=0;x<L;x++)c+=(-1)**(bit(h,x)^parity(x&u));return c*8/L});
        let signature=masks.map(terms=>{let sum=0;for(const us of terms){productTerms++;sum+=us.reduce((p,u)=>p*coeff[u],1)}return sum});
        if(map.size<2){for(let i=0;i<ts.length;i++){let {j,n,sites}=ts[i];if(n>10)continue;let s=0;for(let x=0;x<1<<n;x++){let p=0;for(const k of sites){let u=0;for(let a=0;a<w;a++)u|=((x>>((a+k)%n))&1)<<a;p^=Number(table[u]);}s+=(-1)**p;}if(s*8**j!==signature[i]*2**n)throw Error("direct moment mismatch");directChecks++;}}
        map.set(table,{perm,signature});
      }
    }
    function group(n){let groups=new Map();for(const {perm,signature} of map.values()){let key=signature.slice(0,n).join(",");let g=groups.get(key)||[0,0];g[perm?0:1]++;groups.set(key,g)}let cross=[...groups.values()].filter(g=>g[0]&&g[1]);return {classes:groups.size,crossClasses:cross.length,crossCandidates:cross.reduce((s,g)=>s+g[1],0)}}
    let p=group(pLen),q=group(ts.length);rows.push({w,raw,unique:map.size,controls:[...map.values()].filter(x=>x.perm).length,order3Classes:q.classes,pairCrossClasses:p.crossClasses,pairCrossCandidates:p.crossCandidates,order3CrossClasses:q.crossClasses,order3CrossCandidates:q.crossCandidates,momentTuples:ts.length});
  }return {rows,directChecks,termTrials,productTerms,tableAccesses,notes:"Exact integer sign moments; rotation canonicalized gap tuples; independent exhaustive grammar; counters are partial, not full author cost accounting."};
}
console.log(JSON.stringify(audit(),null,2));
