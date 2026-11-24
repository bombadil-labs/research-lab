function independent(){
  const N=256, bs=[2,3,5,7], fac=n=>{let a=[];for(let p=2;p<=n;p++)while(n%p===0){a.push(p);n/=p}return a};
  const fs=Array.from({length:N+1},(_,n)=>n?fac(n):[]), mu=n=>new Set(fs[n]).size!==fs[n].length?0:(-1)**fs[n].length;
  const primes=Array.from({length:N-1},(_,i)=>i+2).filter(p=>fs[p].length===1);
  const v=(p,n)=>fs[n].filter(q=>q===p).length, lam=(p,n)=>n>1&&fs[n].every(q=>q===p)?1:0;
  let counts={mobius:0,prime_coefficients:0,riesz:0,cutoff:0,hidden_signal:0,centering:0};
  const check=(k,a,b)=>{if(a!==b)throw Error(`${k}: ${a} != ${b}`);counts[k]++};
  for(let n=1;n<=N;n++){
    const ds=Array.from({length:n},(_,i)=>i+1).filter(d=>n%d===0);
    check("mobius",ds.reduce((s,d)=>s+mu(d),0),+(n===1));
    for(const p of primes){
      check("prime_coefficients",ds.reduce((s,d)=>s+lam(p,d),0),v(p,n));
      check("prime_coefficients",ds.reduce((s,d)=>s+mu(d)*v(p,n/d),0),lam(p,n));
    }
  }
  const signals=[n=>1,n=>+(n===1),n=>+(n===6),mu,n=>(-1)**n*(n%5-2),...primes.filter(p=>p<=100).map(p=>n=>lam(p,n))];
  // Common denominator 2*100!, sufficient for half-integral X and all n<=100.
  let D=2n;for(let i=1n;i<=100n;i++)D*=i;
  for(const f of signals)for(const X2 of [2,4,6,12,7,46,200,99,1])for(const b of bs){
    let direct=0n,reciprocal=0n,mass=0n;
    for(let n=1;2*n<=X2;n++)if(n%b===0)direct+=BigInt(f(n/b))*(BigInt(X2)*D/BigInt(2*n)-D);
    for(let m=1;2*b*m<=X2;m++){reciprocal+=BigInt(f(m))*D/BigInt(2*b*m);mass+=BigInt(f(m));}
    check("riesz",direct,BigInt(X2)*reciprocal-D*mass);
  }
  for(const f of signals)for(const b of bs)for(const M of [12,31])for(let n=1;n<=b*M;n++){
    const left=n<=M&&n%b===0?f(n/b):0,right=n%b===0&&n/b<=M?f(n/b):0;
    check("cutoff",left-right,n>M?-right:0);
  }
  // Signed signal supported at 1,2,3 with both mass and reciprocal mass zero.
  const h=n=>[0,1,-4,3][n]??0;
  for(let X2=6;X2<=200;X2++){let r=0n;for(let n=1;n<=3;n++)r+=BigInt(h(n))*(BigInt(X2)*D/BigInt(2*n)-D);check("hidden_signal",r,0n);}
  check("hidden_signal",BigInt(h(1))*D,D); // R_2 h = 1.
  // Laplace test of boundary distribution at s=2..10; multiply by s-1.
  // rational c represented by c=7/3; multiply both expressions by 3.
  for(let s=2;s<=10;s++){
    const lhs=-3*s+7*s*(s-1),rhs=-3+7*s*(s-1)-3*(s-1);
    check("centering",lhs,rhs);
  }
  return {counts,total:Object.values(counts).reduce((a,b)=>a+b,0),failures:0};
}
console.log(JSON.stringify(independent(),null,2));
