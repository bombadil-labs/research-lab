// Replay: node review.js /path/to/target/CHECKS.json
function reconstruct(original) {
  const gcd=(a,b)=>{a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a};
  function show(a,b=1n){const g=gcd(a,b);return `${a/g}/${b/g}`}
  const ratios=[[5n,2n],[8n,3n],[93n,34n],[14n,5n],[3n,1n]], ends=[8n,9n], rows=[];
  let assertions=0;
  function check(x,m){if(!x)throw Error(m);assertions++}
  for(const T of [1n,2n])for(const [i,[p,q]] of ratios.entries()){
    const den=3n*q+2n*p, d=[q,q,q,p,p].map(x=>T*x);
    const x=[0n,d[0],d[0]+d[1],3n*d[0],3n*d[0]+d[3]];
    const fits=ends.map(k=>{
      const y=[0n,2n*T,4n*T,6n*T,T*(k+3n)];
      const z=x.map((a,j)=>2n*k*a-den*y[j]), L=2n*k*den;
      const sum=z.reduce((a,b)=>a+b,0n);
      let pair=0n;
      for(let j=0;j<5;j++)for(let l=j+1;l<5;l++)pair+=(z[j]-z[l])**2n;
      const denom=25n*L*L;
      check(pair*k*k*den*den===((T*q*k-T*den)**2n)*denom,"variance identity");
      const center=z.map(a=>5n*a-sum);
      check(center.reduce((a,b)=>a+b,0n)===0n,"stationarity");
      check(center.reduce((a,b)=>a+b*b,0n)===5n*pair,"pairwise identity");
      for(const n of [-1n,1n]){let ss=center.reduce((a,b)=>a+(17n*b+n*5n*L)**2n,0n);check(ss>5n*pair*289n,"strict offset");}
      return {shift:show(-sum,5n*L),center:center.map(a=>show(a,5n*L)),mse:show(pair,denom),num:pair,den:denom};
    });
    check(d.reduce((a,b)=>a+b,0n)===T*den&&d.every(a=>a>0n),"positive total");
    check(d[0]===d[1]&&d[1]===d[2]&&d[3]===d[4]&&d[3]>d[0],"ordinal");
    const delta=fits[0].num*fits[1].den-fits[1].num*fits[0].den;
    const winner=delta<0n?"4/4-associated":delta>0n?"12/8-associated":"tie";
    check(winner===["4/4-associated","4/4-associated","tie","12/8-associated","12/8-associated"][i],"choice");
    const row={T:show(T),r:show(p,q),s:show(T*q,den),intervals:d.map(a=>show(a,den)),onsets:x.map(a=>show(a,den)),ordinal:"SSSLL",alignment_to_prototypes:fits.map(({num,den,...f})=>f),winner};
    check(JSON.stringify(row)===JSON.stringify(original.rows[rows.length]),"target row mismatch");
    rows.push(row);
  }
  const coef=[0n,2n,4n,6n,3n].map(n=>show(n-3n,2n));
  check(JSON.stringify(coef)===JSON.stringify(original.coefficient_center),"coefficients");
  const witness=[rows[1],rows[3]].map(({r,ordinal,winner})=>({r,ordinal,winner}));
  check(JSON.stringify(witness)===JSON.stringify(original.witness),"witness");
  check(original.checks.length===140&&original.checks_passed===140&&new Set(original.checks).size===140,"target check labels");
  check(rows[4].alignment_to_prototypes[0].shift==="1/48"&&rows[4].alignment_to_prototypes[0].mse==="1/5184","endpoint");
  check(rows[9].alignment_to_prototypes[0].shift==="1/24"&&rows[9].alignment_to_prototypes[0].mse==="1/1296","scaled endpoint");
  return {assertions,matched_rows:rows.length,coefficient_center:coef,witness,rows};
}
console.log(JSON.stringify(reconstruct(JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'))),null,2));
