function independentCheck(){
 const cases=[["F11 split",11,1,[0],[0,1,2,3,4,5],11],["F8 split",2,3,[1,1,0],[0,1,2,3,4,5],8],["F11 nonsplit",11,2,[9,0],[11,110,12,111,13,112],11],["F8 nonsplit",2,6,[1,1,0,0,0,0],[2,12,26,20,13,3],8]];
 return cases.map(([label,p,d,mod,roots,q])=>{
 const Q=p**d,N=6,digit=x=>Array.from({length:d},(_,i)=>Math.floor(x/p**i)%p),reduce=x=>((x%p)+p)%p,pack=v=>v.reduce((a,x,i)=>a+reduce(x)*p**i,0);
 const add=(a,b)=>pack(digit(a).map((x,i)=>x+digit(b)[i])),neg=a=>pack(digit(a).map(x=>-x)),sub=(a,b)=>add(a,neg(b));
 const mul=(a,b)=>{const v=Array(2*d-1).fill(0),x=digit(a),y=digit(b);for(let i=0;i<d;i++)for(let j=0;j<d;j++)v[i+j]+=x[i]*y[j];for(let i=v.length-1;i>=d;i--)for(let j=0;j<d;j++)v[i-d+j]-=reduce(v[i])*mod[j];return pack(v.slice(0,d))};
 const pow=(a,b)=>{let z=1;for(;b;b=Math.floor(b/2),a=mul(a,a))if(b%2)z=mul(z,a);return z};
 const inv=a=>{if(a===0)throw Error("zero");const z=pow(a,Q-2);if(mul(a,z)!==1)throw Error("not a field inverse");return z};
 const sum=a=>a.reduce(add,0),mat=(n,m,fn)=>Array.from({length:n},(_,i)=>Array.from({length:m},(_,j)=>fn(i,j))),mult=(A,B)=>mat(A.length,B[0].length,(i,j)=>sum(A[i].map((a,k)=>mul(a,B[k][j]))));
 function eliminate(A,rhs){let a=A.map((r,i)=>rhs?r.concat(rhs[i]):r.slice()),m=A.length,n=A[0].length,k=0,det=1;for(let j=0;j<n;j++){let h=k;while(h<m&&!a[h][j])h++;if(h===m)continue;if(h!==k){[a[h],a[k]]=[a[k],a[h]];det=neg(det)}let z=a[k][j];det=mul(det,z);let u=inv(z);for(let l=j;l<a[k].length;l++)a[k][l]=mul(a[k][l],u);for(let i=0;i<m;i++)if(i!==k&&a[i][j]){let v=a[i][j];for(let l=j;l<a[i].length;l++)a[i][l]=sub(a[i][l],mul(v,a[k][l]))}k++}return {rank:k,det:k===n&&m===n?det:0,solution:rhs&&k===n?a.slice(0,n).map(r=>r[n]):null}}
 function cp(A){let n=A.length,points=Array.from({length:n+1},(_,i)=>i);return eliminate(mat(n+1,n+1,(i,j)=>pow(points[i],j)),points.map(t=>eliminate(mat(n,n,(i,j)=>sub(i===j?t:0,A[i][j]))).det)).solution}
 const M=mat(N,N,(i,j)=>i===j?0:mul(roots[j],inv(sub(roots[i],roots[j]))));
 const g=cp(M),f=cp(mat(N,N,(i,j)=>i===j?roots[i]:0));let P=mat(N,N,(i,j)=>i===j?1:0),b=[],cols=[];for(let k=0;k<N;k++){cols.push(P.map(sum));if(k%2===0)b.push(sum(roots.map((x,i)=>mul(x,P[i][i]))));P=mult(P,M)}
 const T=mat(N,N,(i,j)=>j===N-1?neg(g[i]):i===j+1?1:0);
 const op=mat(N*N,N*N,(r,s)=>{let i=Math.floor(r/N),j=r%N,k=Math.floor(s/N),l=s%N;return add(sub(i===k?T[l][j]:0,l===j?T[i][k]:0),r===s?1:0)});
 const sol=eliminate(op,Array.from({length:N*N},(_,r)=>Math.floor(r/N)===0&&r%2===0?b[r/2]:0));
 const reconstructed=sol.solution?cp(mat(N,N,(i,j)=>sol.solution[i*N+j])):null;
 const frob=roots.map(x=>roots.indexOf(pow(x,q)));
 const parity=frob.reduce((s,x,i)=>s+frob.slice(i+1).filter(y=>y<x).length,0)%2;
 function pf(ids){if(!ids.length)return 1;return sum(ids.slice(1).map((j,k)=>{let i=ids[0],v=mul(mul(add(roots[i],roots[j]),inv(sub(roots[i],roots[j]))),pf(ids.filter(z=>z!==i&&z!==j)));return k%2?neg(v):v}))}
 let orient=p===2?sum(roots.flatMap((x,i)=>roots.slice(i+1).map(y=>mul(y,inv(sub(x,y)))))):mul(sub(pf([0,1,2,3,4,5]),1),inv(2));
 return {label,f,g,b,p:orient,cyclicRank:eliminate(cols).rank,sylvesterRank:sol.rank,orientationSeparated:add(add(orient,orient),1)!==0,baseDescent:[...f,...g,...b].every(x=>pow(x,q)===x),frob,parity,orientationConjugation:pow(orient,q)===neg(add(1,orient)),inverse:reconstructed,roundTrip:reconstructed?JSON.stringify(reconstructed)===JSON.stringify(f):null};
 })
}
console.log(JSON.stringify(independentCheck(),null,2));
