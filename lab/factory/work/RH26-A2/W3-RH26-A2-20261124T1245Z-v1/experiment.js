function experiment(){
 const Nlist=[2,3,4,5,6,8,9,10,12,16,25], ps=[2,3,5]; const gcd=(a,b)=>b?gcd(b,a%b):a; const vp=(x,p)=>{if(x===0n)return Infinity;let v=0;while(x%BigInt(p)===0n){x/=BigInt(p);v++}return v}; const mod=(a,q)=>(a%q+q)%q;
 function inv(a,q){let b=q,x=1n,y=0n;while(b){let k=a/b;[a,b]=[b,a-k*b];[x,y]=[y,x-k*y]}if(a!==1n)throw Error("nonunit");return mod(x,q)}
 function coeff(N,m,a=1){let c=Array(N).fill(0n);c[0]=1n;for(let i=0;i<m;i++)c=c.map((x,j)=>c[(j-a+N)%N]-x);return c}
 function mat(c){let N=c.length;return Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>c[(i-j+N)%N]))}
 function local(A,p,total){let P=BigInt(p),q=P**BigInt(total+1),n=A.length;A=A.map(r=>r.map(x=>mod(x,q)));let vals=[];for(let k=0;k<n;k++){let v=Infinity,ri=k,cj=k;for(let i=k;i<n;i++)for(let j=k;j<n;j++){let w=vp(A[i][j],p);if(w<v){v=w;ri=i;cj=j}}if(v===Infinity)break;[A[k],A[ri]]=[A[ri],A[k]];for(let i=0;i<n;i++)[A[i][k],A[i][cj]]=[A[i][cj],A[i][k]];let d=P**BigInt(v),u=inv(A[k][k]/d,q);for(let j=k;j<n;j++)A[k][j]=mod(A[k][j]*u,q);if(A[k][k]!==d)throw Error("pivot");for(let i=k+1;i<n;i++){if(A[i][k]%d)throw Error("divisibility");let b=A[i][k]/d;for(let j=k;j<n;j++)A[i][j]=mod(A[i][j]-b*A[k][j],q)}vals.push(v)}return vals}
 function choose(n,k){if(k>n)return 0n;let r=1n;for(let i=1;i<=k;i++)r=r*BigInt(n-i+1)/BigInt(i);return r}
 function presentation(N,m){return Array.from({length:m-1},(_,i)=>Array.from({length:m-1},(_,j)=>i<j?0n:choose(N,i-j+1)))}
 const rows=[], examples=[], counts={rows:0,presentation_checks:0,rank_checks:0,generator_checks:0,coarse_checks:0,tiny_kernel_checks:0,primitive_checks:0,normalized_checks:0};
 function check(b,msg){if(!b)throw Error(msg)}
 for(let N of Nlist)for(let m=1;m<=Math.min(24,2*N);m++){
  const c=coeff(N,m), A=mat(c), valsByP={};
  for(let p of ps){let total=(m-1)*vp(BigInt(N),p),v=local(A,p,total);check(v.length===N-1&&v.reduce((a,b)=>a+b,0)===total,"rank/index");
   const u=local(presentation(N,m),p,total).filter(x=>x>0);check(JSON.stringify(u)===JSON.stringify(v.filter(x=>x>0)),"presentation");counts.presentation_checks++;
   let pp=1;while(N%(pp*p)===0)pp*=p;let rank=N-Math.min(m,pp);check(v.filter(x=>x===0).length===rank,"mod rank "+[N,m,p]);counts.rank_checks++;
   let e=Math.min(...c.map(x=>vp(x,p)));check(e===v[0],"entry valuation");
   const ker=[1,2,3,4].map(r=>r+v.reduce((a,b)=>a+Math.min(b,r),0));valsByP[p]=v;
   if(N<=3){for(let r=1;r<=2;r++){let q=p**r,k=0;for(let x=0;x<q**N;x++){let t=x,s=[];for(let i=0;i<N;i++){s.push(BigInt(t%q));t=Math.floor(t/q)}if(A.every(row=>row.reduce((a,b,i)=>a+b*s[i],0n)%BigInt(q)===0n))k++}check(BigInt(k)===BigInt(p)**BigInt(ker[r-1]),"tiny kernel");counts.tiny_kernel_checks++}}
   if(N===p){let predicted=Math.floor((m-1)/(p-1));check(e===predicted,"primitive entry");counts.primitive_checks++}
   if(m===p){let coarse=coeff(N,1,p%N), diff=c.map((x,i)=>x-coarse[i]);check(diff.every(x=>x%BigInt(p)===0n),"binomial coarse");counts.coarse_checks++;let cv=Math.min(...coarse.map(x=>vp(x,p)));examples.push({N,p,m,coarse_rank:N-gcd(N,p),fine_rank:N-1,coarse_min_v:Number.isFinite(cv)?cv:"infinity",fine_min_v:e})}
   const norm=c.map(x=>x/(BigInt(p)**BigInt(e)));check(Math.min(...norm.map(x=>vp(x,p)))===0,"normalization");counts.normalized_checks++;
   rows.push({N,m,p,entry:e,rankQ:N-1,rankFp:rank,valuations:v,kernel_log_p:ker,index_log_p:total,normalized_rankFp:v.filter(x=>x===e).length})
  }
  for(let a=1;a<N;a++){let d=gcd(a,N),c2=coeff(N,m,a),small=coeff(N/d,m);let b=1;while((b*(a/d))%(N/d)!==1)b++;check(c2.every((x,i)=>i%d!==0?x===0n:x===small[((i/d)*b)%(N/d)]),"cycle relabel");counts.generator_checks++}
  let snf=Array.from({length:N-1},(_,i)=>ps.reduce((a,p)=>a*BigInt(p)**BigInt(valsByP[p][i]),1n).toString());
  check(snf.reduce((a,b)=>a*BigInt(b),1n)===BigInt(N)**BigInt(m-1),"integer index");
  for(let row of rows.slice(-3))row.smith_nonzero=snf;
 }
 counts.rows=rows.length;return {counts,rows,examples};
}
console.log(JSON.stringify(experiment(),null,2));
