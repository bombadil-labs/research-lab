function independentReview(){
 const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b){let t=a%b;a=b;b=t}return a};
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1];
 const det=(a,b)=>a[0]*b[1]-a[1]*b[0];
 const vp=(x,p)=>{let e=0;while(x%p===0){e++;x/=p}return e};
 let assertions=0;const check=(x)=>{if(!x)throw Error("failed assertion");assertions++};
 function measure(vs,ws=vs.map(()=>1)){
  const norm=vs.map(v=>dot(v,v)),den=norm.reduce((a,b)=>a*b,1),n=ws.reduce((a,b)=>a+b,0);
  let frame=0,gram=[0,0,0],proj=[0,0,0],div=0,entry=0;
  for(let i=0;i<vs.length;i++){
   let [a,b]=vs[i],w=ws[i],k=den/norm[i];
   gram[0]+=a*a;gram[1]+=a*b;gram[2]+=b*b;
   proj[0]+=w*a*a*k;proj[1]+=w*a*b*k;proj[2]+=w*b*b*k;
   entry=gcd(entry,gcd(a,b));
   for(let j=0;j<vs.length;j++){
    frame+=ws[i]*ws[j]*dot(vs[i],vs[j])**2*(den/norm[i])*(den/norm[j]);
    div=gcd(div,det(vs[i],vs[j]));
    check(det(vs[i],vs[j])**2<=norm[i]*norm[j]);
   }
  }
  const rank=div?2:1,index=div||entry;
  check(proj[0]+proj[2]===n*den);
  check(frame===proj[0]**2+2*proj[1]**2+proj[2]**2);
  const deficit=4*frame-2*n*n*den*den; // delta=deficit/(n^2 den^2)
  check(deficit>=0);
  check(deficit>=(2-rank)*n*n*den*den);
  check(rank*frame>=n*n*den*den);
  check(rank===(proj[0]*proj[2]-proj[1]**2>0?2:1));
  return {rank,index,entry,proj:proj.map(x=>`${x/gcd(x,den)}/${den/gcd(x,den)}`),gram,deficit,den,n};
 }
 function imageSize(vs,q){
  let s=new Set([0]); const mod=x=>((x%q)+q)%q;
  for(const [a,b] of vs){
   const t=new Set();for(const k of s){const x=k%q,y=Math.floor(k/q);for(let j=0;j<q;j++)t.add(mod(x+j*a)+q*mod(y+j*b))}s=t;
  }return s.size;
 }
 let vec=[];for(let x=-2;x<=2;x++)for(let y=-2;y<=2;y++)if(x||y)vec.push([x,y]);
 let counts={pairs:0,triples:0,rank1:0,rank2:0,modular:0}; 
 function test(vs){
  const m=measure(vs);
  counts[m.rank===1?"rank1":"rank2"]++;
  for(const [p,q] of [[2,8],[3,9],[5,5]]){
   let e=vp(m.index,p);check(p**e<=q);
   check(e>=m.rank*vp(m.entry,p));
   check(imageSize(vs,q)===q**m.rank/p**e);counts.modular++;
  }
  const scaled=measure(vs.map(v=>v.map(x=>3*x)));
  check(JSON.stringify(m.proj)===JSON.stringify(scaled.proj));
  check(scaled.index===m.index*3**m.rank);
 }
 for(const v of vec)for(const w of vec){test([v,w]);counts.pairs++}
 for(let i=0;i<vec.length;i++)for(let j=i;j<vec.length;j++)for(let k=j;k<vec.length;k++){test([vec[i],vec[j],vec[k]]);counts.triples++}
 const A=[[1,0],[7,0],[0,1],[0,7]],B=[[5,0],[5,0],[0,5],[0,5]];
 const a=measure(A),b=measure(B);
 check(JSON.stringify(a.proj)===JSON.stringify(b.proj));check(JSON.stringify(a.gram)===JSON.stringify(b.gram));check(a.index===1&&b.index===25);
 check(imageSize(A,5)===25&&imageSize(B,5)===0+1);
 const weighted=measure([[1,0],[1,1]],[2,3]),weightedScale=measure([[7,0],[5,5]],[2,3]);
 check(JSON.stringify(weighted.proj)===JSON.stringify(weightedScale.proj));check(weighted.index===1&&weightedScale.index===35);
 return {assertions,counts,same_gram_witness:{A,B,normalized:a.proj,raw:a.gram,index_A:a.index,index_B:b.index,mod5_A:imageSize(A,5),mod5_B:imageSize(B,5)},weighted_control:{index_A:weighted.index,index_B:weightedScale.index}};
}
console.log(JSON.stringify(independentReview(),null,2));
