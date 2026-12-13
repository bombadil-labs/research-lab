// Standalone ECMAScript 2020. Run with node check.js. No dependencies.
// Independent rational check for CLOCKLSTM26-A1, using backward observation.
function run() {
  const gcd=(a,b)=> b===0n ? (a<0n?-a:a) : gcd(b,a%b);
  function rat(n,d=1n) {
    n=BigInt(n);d=BigInt(d);
    if(!d) throw Error("zero denominator");
    const g=gcd(n,d)*(d<0?-1n:1n);
    return [n/g,d/g];
  }
  const plus=([a,b],[c,d])=>rat(a*d+b*c,b*d);
  const times=([a,b],[c,d])=>rat(a*c,b*d);
  const over=([a,b],[c,d])=>rat(a*d,b*c);
  const minus=(a,b)=>plus(a,times(rat(-1),b));
  const fmt=([a,b])=>String(a)+(b===1n?'':'/'+b);
  const out=A=>A.map(r=>r.map(fmt));
  const grid=(r,c,f)=>Array.from({length:r},(_,i)=>Array.from({length:c},(_,j)=>f(i,j)));
  const ident=m=>grid(m,m,(i,j)=>rat(i===j?1:0));
  const inp=(a,d=1)=>a.map(r=>r.map(x=>rat(x,d)));
  const sub=(A,B)=>grid(A.length,A[0].length,(i,j)=>minus(A[i][j],B[i][j]));
  const join=(A,B)=>A.map((r,i)=>r.concat(B[i]));
  const mul=(A,B,...rest)=>{
    const C=grid(A.length,B[0].length,(i,j)=>A[i].reduce((s,x,k)=>plus(s,times(x,B[k][j])),rat(0)));
    return rest.length ? mul(C,...rest):C;
  };
  function inv(A){
    const n=A.length, a=join(A,ident(n));
    for(let i=0;i<n;i++) {
      const k=a.findIndex((r,k)=>k>=i&&r[i][0]!==0n);
      if(k<0)throw Error("singular");
      [a[i],a[k]]=[a[k],a[i]];
      const p=a[i][i]; a[i]=a[i].map(x=>over(x,p));
      for(let j=0;j<n;j++) if(i!==j) a[j]=a[j].map((x,k)=>minus(x,times(a[j][i],a[i][k])));
    }
    return a.map(r=>r.slice(n));
  }
  const eq=(a,b)=>JSON.stringify(out(a))===JSON.stringify(out(b));
  const assert=(ok)=>{if(!ok)throw Error("check failed")};
  const det2=M=>minus(times(M[0][0],M[1][1]),times(M[0][1],M[1][0]));
  function step(B,F,D) {
    const I=ident(B.length),bottom=join(B,F);
    const L=join(I,sub(I,I)), Z=sub(L,L);
    return sub(L,sub(Z,mul(D,bottom))).concat(bottom);
  }
  function analyze(M,D) {
    const N=mul(M,M),m=D.length;
    const L=ident(2*m).slice(0,m);
    const H=L.concat(mul(inv(D),sub(L,mul(L,inv(N)))));
    const C=mul(H,N,inv(H));
    const lower=C.slice(m);
    const B=lower.map(r=>r.slice(0,m)), G=lower.map(r=>r.slice(m));
    const E=mul(D,G,inv(D));
    assert(eq(C,step(B,G,D)));
    assert(eq(mul(H,N),mul(step(B,G,D),H)));
    return {N:out(N),H:out(H),B:out(B),G:out(G),E:out(E),
            unscaled_E_works:eq(mul(H,N),mul(step(B,E,D),H)),
            rescaled_G_works:true};
  }
  const damped=analyze(step(inp([[-1]],2),inp([[1]],2),inp([[1]],2)),ident(1));
  const alias=step(inp([[-3]]),inp([[1]],2),inp([[1]],2));
  assert(eq(mul(alias,alias),inp([[-1,0],[0,-1]],2)));
  const B=inp([[-2,1],[1,-2]],4), D=inp([[1,0],[0,1]],2), F=inp([[3,0],[0,2]],6);
  const M=step(B,F,D);
  const Q=mul(M,M).slice(0,2).map(r=>r.slice(2));
  const coupled=analyze(M,ident(2));
  const distinct=analyze(M,inp([[2,0],[0,1]],2));
  const decoupled=analyze(step(inp([[-1,0],[0,-1]],2),F,D),ident(2));
  const uniform=analyze(step(B,D,D),ident(2));
  assert(!distinct.unscaled_E_works&&coupled.unscaled_E_works);
  assert(JSON.stringify(distinct.E)===JSON.stringify(coupled.E));
  return {damped,alias_square:out(mul(alias,alias)),det_Q:fmt(det2(Q)),
          coupled,distinct,decoupled_E:decoupled.E,uniform_E:uniform.E};
}
console.log(JSON.stringify(run(),null,2));
