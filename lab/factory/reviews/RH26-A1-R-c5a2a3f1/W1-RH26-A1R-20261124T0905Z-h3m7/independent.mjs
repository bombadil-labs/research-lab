function reproduce(){
 const ps=[3,5,7,11,13,17,19,23,31],N=129;
 const add=(a,i,c)=>{if(i>=0&&c!==0n)a[i]=(a[i]??0n)+c};
 const second=a=>{let b=[]; for(let i=1;i<a.length;i++){let c=a[i]??0n;add(b,i-2,BigInt(i*(i-1))*c);add(b,i+2,-BigInt(i*(i+1))*c)}return b};
 const derivative=a=>{let b=[];for(let i=1;i<a.length;i++)add(b,i-1,BigInt(i)*(a[i]??0n));return b};
 const polys=[[0n,1n]];for(let k=1;k<=Math.ceil(N/2);k++)polys.push(second(polys[k-1]));
 const A=Array.from({length:N+1},(_,n)=>n%2?derivative(polys[(n-1)/2])[0]??0n:polys[n/2][0]??0n);
 const mod=(x,p)=>Number((x%BigInt(p)+BigInt(p))%BigInt(p));
 const equalMod=(a,b,p)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>mod((a[i]??0n)-(b[i]??0n),p)).every(x=>x===0);
 const vp=(a,p)=>{if(!a)return null;let v=0;while(a%BigInt(p)===0n){v++;a/=BigInt(p)}return v};
 const factorialVp=(n,p)=>{let v=0;while(n){n=Math.floor(n/p);v+=n}return v};
 const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
 assert(A.every((a,n)=>Boolean(a)===(n%4===1)),"support");
 assert(A.filter((a,n)=>n%4===1).every((a,k)=>a*(k%2?-1n:1n)>0n),"signs");
 const rows=[],summary=[];
 for(const p of ps){
  const c=mod(A[p],p);
  assert(equalMod(derivative(polys[(p-1)/2]),[BigInt(c)],p),"x generator "+p);
  assert(equalMod(polys[(p+1)/2],[0n,0n,0n,-2n*BigInt(c)],p),"y generator "+p);
  assert(Boolean(c)===(p%4===1),"inert split "+p);
  for(let n=1;n+p-1<=N;n++)assert(mod(A[n+p-1]-BigInt(c)*A[n],p)===0,"shift "+p+" "+n);
  const r=[];
  for(let n=1;n<=N;n+=4){const v=vp(A[n],p),b=Math.floor(n/p),h=Math.floor(n*p/(p*p-1));assert(p%4===3?v>=h&&h>=b:v===0,"valuation");r.push({n,p,v,first:b,height:h,factorial:factorialVp(n,p)})}
  rows.push(...r);summary.push({p,c,strict_first:r.filter(x=>x.v>x.first).length,strict_height:r.filter(x=>x.v>x.height).length,height_improves:r.filter(x=>x.height>x.first).length,max_extra:Math.max(...r.map(x=>x.v-x.height))});
 }
 return {summary,rows,first_coefficients:A.slice(0,18).map(String),coefficients:A.map(String),witnesses:rows.filter(r=>(r.p===3&&r.n===17)||(r.p===7&&r.n===69))};
}
console.log(JSON.stringify(reproduce(),null,2));
