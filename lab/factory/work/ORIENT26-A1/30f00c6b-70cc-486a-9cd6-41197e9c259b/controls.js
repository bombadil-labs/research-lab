function runControls(){
 const field=(p,d,mod)=>{
   let counts={add:0,mul:0,inv:0};const Q=p**d, digits=x=>Array.from({length:d},(_,i)=>Math.floor(x/p**i)%p),pack=a=>a.reduce((s,v,i)=>s+((v%p+p)%p)*p**i,0);
   function add(x,y){counts.add++;return pack(digits(x).map((v,i)=>v+digits(y)[i]))}
   function neg(x){return pack(digits(x).map(v=>-v))}
   function sub(x,y){return add(x,neg(y))}
   function mul(x,y){counts.mul++;let a=digits(x),b=digits(y),c=Array(2*d-1).fill(0);for(let i=0;i<d;i++)for(let j=0;j<d;j++)c[i+j]+=a[i]*b[j];for(let i=2*d-2;i>=d;i--){let k=(c[i]%p+p)%p;for(let j=0;j<d;j++)c[i-d+j]-=k*mod[j]}return pack(c.slice(0,d))}
   function pow(x,n){let a=1;while(n){if(n%2)a=mul(a,x);x=mul(x,x);n=Math.floor(n/2)}return a}
   function inv(x){if(!x)throw Error("zero inverse");counts.inv++;return pow(x,Q-2)}
   return {p,d,Q,add,neg,sub,mul,pow,inv,div:(x,y)=>mul(x,inv(y)),snap:()=>({...counts}),reset:()=>{counts={add:0,mul:0,inv:0}}}
 };
 const calc=(F,roots,q,label)=>{
   const {add,neg,sub,mul,pow,inv,div}=F,n=roots.length,zero=()=>Array.from({length:n},()=>Array(n).fill(0)),I=zero();for(let i=0;i<n;i++)I[i][i]=1;
   const mm=(A,B)=>A.map(row=>B[0].map((_,j)=>row.reduce((s,x,k)=>add(s,mul(x,B[k][j])),0)));
   const transpose=A=>A[0].map((_,j)=>A.map(row=>row[j]));
   function rankSolve(A,B){let a=A.map((r,i)=>r.concat(B?[B[i]]:[])),m=A.length,k=A[0].length,r=0,piv=[];for(let j=0;j<k&&r<m;j++){let i=a.findIndex((v,i)=>i>=r&&v[j]);if(i<0)continue;[a[i],a[r]]=[a[r],a[i]];let z=inv(a[r][j]);a[r]=a[r].map(x=>mul(x,z));for(let i=0;i<m;i++)if(i!==r&&a[i][j]){let z=a[i][j];a[i]=a[i].map((x,l)=>sub(x,mul(z,a[r][l])))}piv.push(j);r++}return {rank:r,solution:B&&r===k?a.slice(0,k).map(x=>x[k]):null}}
   function polyMul(A,B){let c=Array(A.length+B.length-1).fill(0);for(let i=0;i<A.length;i++)for(let j=0;j<B.length;j++)c[i+j]=add(c[i+j],mul(A[i],B[j]));return c}
   function charpoly(A){let out=Array(n+1).fill(0);function rec(i,used,s,poly){if(i===n){for(let j=0;j<poly.length;j++)out[j]=add(out[j],s?neg(poly[j]):poly[j]);return}for(let j=0;j<n;j++)if(!(used&(1<<j))){let k=0;for(let l=j+1;l<n;l++)if(used&(1<<l))k++;rec(i+1,used|(1<<j),s^(k%2),polyMul(poly,i===j?[neg(A[i][j]),1]:[neg(A[i][j])]))}}rec(0,0,0,[1]);return out}
   function pf(A){if(!A.length)return 1;let s=0;for(let j=1;j<A.length;j++){let B=A.filter((_,i)=>i!==0&&i!==j).map(r=>r.filter((_,i)=>i!==0&&i!==j));let v=mul(A[0][j],pf(B));s=add(s,j%2?v:neg(v))}return s}
   if(new Set(roots).size!==n)return {label,distinct:false};
   F.reset();
   const D=zero(),L=zero();roots.forEach((x,i)=>{D[i][i]=x;roots.forEach((y,j)=>{if(i!==j)L[i][j]=inv(sub(x,y))})});const M=mm(L,D),g=charpoly(M),f=charpoly(D);
   let P=I,b=[],columns=[];for(let i=0;i<n;i++){columns.push(P.map(row=>row.reduce(add,0)));if(i%2===0)b.push(mm(D,P).reduce((s,r,j)=>add(s,r[j]),0));P=mm(P,M)}
   const cyc=rankSolve(transpose(columns)).rank;
   const S=roots.map((x,i)=>roots.map((y,j)=>i===j?0:div(add(x,y),sub(x,y))));
   let p;if(F.p===2){p=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)p=add(p,div(roots[j],sub(roots[i],roots[j])))}else p=div(sub(pf(S),1),2);
   let c=[g[4],g[2],g[0]],rhs=0;for(let j=0;j<c.length;j++)rhs=add(rhs,mul(F.p===2?(j===0?1:0):pow(4%F.p,j),c[j]));
   const pIdentity=add(mul(p,p),p)===rhs;
   const delta=roots.reduce((s,x,i)=>roots.slice(0,i).reduce((t,y)=>mul(t,sub(x,y)),s),1);
   const V=roots.map(x=>Array.from({length:n},(_,i)=>pow(x,i)));
   const pfCovariance=F.p===2?null:pf(mm(mm(transpose(V),S),V))===mul(delta,pf(S));
   const descent=[...f,...g,...b].every(x=>pow(x,q)===x);
   const orientationConjugation=pow(p,q)===neg(add(1,p));
   const orientationFixed=pow(p,q)===p;
   const sep=add(add(p,p),1)!==0;
   const forwardCost=F.snap();F.reset();
   const T=zero();for(let j=0;j<n-1;j++)T[j+1][j]=1;for(let i=0;i<n;i++)T[i][n-1]=neg(g[i]);
   const A=Array.from({length:n*n},()=>Array(n*n).fill(0)),B=Array(n*n).fill(0);
   for(let i=0;i<n;i++)for(let j=0;j<n;j++){let r=i*n+j;for(let k=0;k<n;k++){A[r][i*n+k]=add(A[r][i*n+k],T[k][j]);A[r][k*n+j]=sub(A[r][k*n+j],T[i][k])}A[r][r]=add(A[r][r],1);if(i===0&&j%2===0)B[r]=b[j/2]}
   const solved=rankSolve(A,B),inverse=solved.solution?charpoly(Array.from({length:n},(_,i)=>solved.solution.slice(i*n,(i+1)*n))):null;
   const inverseCost=F.snap();
   const frob=roots.map(x=>roots.indexOf(pow(x,q)));let parity=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(frob[i]>frob[j])parity^=1;
   return {label,roots,base:q,f,g,b,p,pIdentity,cyclicRank:cyc,sylvesterRank:solved.rank,orientationSeparated:sep,pCovariance:pfCovariance,baseDescent:descent,frob,parity,orientationConjugation,orientationFixed,inverse,roundTrip:inverse?JSON.stringify(inverse)===JSON.stringify(f):null,forwardCost,inverseCost};
 };
 const F11=field(11,1,[0]),F8=field(2,3,[1,1,0]),F121=field(11,2,[9,0]),F64=field(2,6,[1,1,0,0,0,0]);
 let a=F64.pow(2,9), beta8=F64.pow(2,8),r64=[0,a,F64.mul(a,a)].flatMap(j=>[F64.add(2,j),F64.add(beta8,j)]);
 let r121=[0,1,2].flatMap(j=>[F121.add(11,j),F121.add(F121.neg(11),j)]);
 return {fieldEncoding:"base-p digits, modulus monic; F8 x^3+x+1; F121 x^2-2; F64 x^6+x+1; multiplication counter includes inverse exponentiation; no wall-time benchmark",controls:[calc(F11,[0,1,2,3,4,5],11,"F11 split"),calc(F8,[0,1,2,3,4,5],8,"F8 split"),calc(F121,r121,11,"F11 nonsplit in F121"),calc(F64,r64,8,"F8 nonsplit in F64"),calc(F11,[0,1,2,3,4,4],11,"repeated root")]}
}
console.log(JSON.stringify(runControls(),null,2));
