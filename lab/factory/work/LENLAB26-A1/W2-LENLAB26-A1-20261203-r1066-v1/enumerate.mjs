function enumerate() {
  const R=Array.from({length:16},(_,i)=>i), H=[0,4,8,12], zero=[0];
  const add=(a,b)=>4*((Math.floor(a/4)+Math.floor(b/4))%4)+(a%4+b%4)%4;
  const unique=a=>[...new Set(a)].sort((a,b)=>a-b);
  const sum=(a,b)=>unique(a.flatMap(x=>b.map(y=>add(x,y))));
  const subset=(a,b)=>a.every(x=>b.includes(x));
  const same=(a,b)=>subset(a,b)&&subset(b,a);
  const cosets=(X,Y)=>{if(!subset(Y,X))throw Error("bad submodule");const result=[];for(const x of X){if(!result.some(c=>c.includes(x)))result.push(unique(Y.map(y=>add(x,y))));}return result;};
  const len=n=>{const l=Math.log2(n);if(!Number.isInteger(l))throw Error("nonpower");return l;};
  const matrices=[[[0,0],[0,0]],[[0,1],[0,0]],[[2,0],[0,0]],[[2,0],[0,0]],[[0,0],[1,0]],[[0,0],[0,0]]];
  return matrices.map((m,k)=>{
    const i=k+1, P=i<=3?zero:[0,8];
    const pi=x=>4*((m[0][0]*Math.floor(x/4)+m[0][1]*(x%4))%4)+(m[1][0]*Math.floor(x/4)+m[1][1]*(x%4))%4;
    const im=unique(R.map(pi)), imH=unique(H.map(pi)), A=sum(P,im), D=sum(H,im), K=sum(P,imH).filter(x=>H.includes(x));
    const stability=subset(imH,H), inclusion=subset(P,H);
    const out={case:i,matrix:m,R,H,P,im,imH,A,D,K,guards:{inclusion,stability},cosets:{R_A:cosets(R,A),R_D:cosets(R,D),H_K:cosets(H,K),D_A:cosets(D,A)}};
    if(i===5){out.guards.exact_kernel=null;out.guards.intertwining=null;out.guards.finite_B=null;out.N=null;out.L=null;out.reason="unstable H; auxiliary data not specified";return out;}
    const B=i===6?[[0]]:cosets(H,P);
    const j=x=>i===6?0:B.findIndex(c=>c.includes(x));
    const piB=b=>i===6?0:j(pi(B[b][0]));
    const N=unique(H.map(j)), L=unique(N.map(piB)), kerJ=H.filter(x=>j(x)===0), kerB=B.map((_,b)=>b).filter(b=>piB(b)===0);
    const addB=(a,b)=>i===6?0:j(add(B[a][0],B[b][0]));
    const nCosets=[];for(const n of N){if(!nCosets.some(c=>c.includes(n)))nCosets.push(unique(L.map(l=>addB(n,l))));}
    out.B=B;out.N=N;out.L=L;out.kerJ=kerJ;out.kerPiB=kerB;out.piB_table=B.map((_,b)=>piB(b));out.j_table=H.map(x=>[x,j(x)]);out.cosets.N_L=nCosets;
    out.guards={...out.guards,finite_B:true,exact_kernel:same(kerJ,P),intertwining:H.every(x=>j(pi(x))===piB(j(x))),well_defined:B.every((c,b)=>i===6||c.every(x=>j(pi(x))===piB(b))),range_stability:subset(L,N)};
    out.valid=Object.values(out.guards).every(Boolean);
    if(out.valid){const c=out.cosets;out.lengths={R_A:len(c.R_A.length),R_D:len(c.R_D.length),H_K:len(c.H_K.length),kerPiB:len(kerB.length),N_L:len(c.N_L.length),D_A:len(c.D_A.length)};
      const t=out.lengths; if(t.R_A!==t.R_D+t.D_A||!(t.D_A<=t.H_K&&t.H_K<=t.N_L&&t.N_L<=t.kerPiB))throw Error("ledger mismatch");}
    return out;
  });
}
console.log(JSON.stringify(enumerate(),null,2));
