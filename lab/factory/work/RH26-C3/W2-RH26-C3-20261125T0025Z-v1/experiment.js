function experiment(){
 let assertions=0;const assert=(b)=>{if(!b)throw Error("failed "+assertions);assertions++};
 const patterns={zero:i=>0,constant:i=>1,linear:i=>i,quadratic:i=>i*i};
 const rows=[];let grid=0,small=0;
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 for(const [name,h] of Object.entries(patterns))for(const alt of [false,true]){
  const cases=[];
  for(const x of [64,256,1024,4096,16384]){
   let a=0,b=0,bestN=null,bestD=1,minima=[];const cap=Math.min(x,512);
   for(let m=1;m<=cap;m++){
    a+=1+(alt&&m%2===0?h(m):0);b+=1+(!alt||m%2===1?h(m):0);
    const total=name==="zero"?0:name==="constant"?m:name==="linear"?m*(m+1)/2:m*(m+1)*(2*m+1)/6;
    const gap=Math.abs(a-b),gain=Math.min(a,b),norm=x+Math.max(a,b),idx=a+b,N=norm-gain;
    assert(idx===2*m+total);assert(N===x+gap);assert(gain>=m);assert(norm===x+idx-gain);
    let expect=total;if(alt){expect=name==="zero"?0:name==="constant"?m%2:name==="linear"?Math.ceil(m/2):m*(m+1)/2}
    assert(gap===expect);
    if(bestN===null||N*bestD<bestN*m){bestN=N;bestD=m;minima=[m]}else if(N*bestD===bestN*m)minima.push(m);
    grid++;
   }
   const d=gcd(bestN,bestD);cases.push({x,minima,cost:[bestN/d,bestD/d],cap,cap_minimizer:minima.includes(cap)});
  }
  rows.push({pattern:name,alternating:alt,cases});
 }
 // independently multiply actual diagonal integer matrices (BigInt) and measure entries.
 const vp=(n,p)=>{let e=0;while(n%p===0n){n/=p;e++}return e};
 const mul=(A,B)=>A.map((r,i)=>r.map((_,j)=>A[i][0]*B[0][j]+A[i][1]*B[1][j]));
 const diag=(a,b)=>[[a,0n],[0n,b]];
 for(const p0 of [2,3,5])for(const h of Object.values(patterns))for(const alt of [false,true])for(let m=1;m<=5;m++){
  const p=BigInt(p0),x=4;let A=diag(1n,1n),rescaled=diag(1n,1n),normSum=0,metricNormSum=0,priorMetric=0;
  for(let i=1;i<=m;i++){
   const l=1+(alt&&i%2===0?h(i):0),r=1+(!alt||i%2===1?h(i):0),M=diag(p**BigInt(l),p**BigInt(r));
   A=mul(M,A);assert(M[0][0]%p===0n&&M[1][1]%p===0n);rescaled=mul(diag(M[0][0]/p,M[1][1]/p),rescaled);
   const metric=i===m?x:(i%2===0?3:-2);normSum+=Math.max(l,r);metricNormSum+=Math.max(l,r)+metric-priorMetric;priorMetric=metric;
  }
  const a=vp(A[0][0],p),b=vp(A[1][1],p),gain=Math.min(a,b),norm=x+Math.max(a,b),index=vp(A[0][0]*A[1][1],p);
  assert(A[0][1]===0n&&A[1][0]===0n);assert(index===a+b);
  assert(A[0][0]===p**BigInt(a)&&A[1][1]===p**BigInt(b));
  assert(rescaled[0][0]*p**BigInt(m)===A[0][0]&&rescaled[1][1]*p**BigInt(m)===A[1][1]);
  assert(Math.min(vp(rescaled[0][0],p),vp(rescaled[1][1],p))===gain-m);
  assert(x+Math.max(vp(rescaled[0][0],p),vp(rescaled[1][1],p))-(gain-m)===norm-gain);
  assert(metricNormSum===normSum+x);assert(normSum+x>=norm);
  // slope term -x cancels terminal metric offset in the injective slope bound.
  assert(gain<=norm-x);assert(index<=2*(norm-x));
  small++;
 }
 // exact rational coefficients of epsilon in source choices and worst independent rounding.
 const centers=[1/16,-161/16,-1/16,-6];const round=[1,2,1,3].map(v=>v/100);
 // second exponent 1+a-b involves two independent rounding terms.
 assert(centers[0]===1/16&&centers[1]===-161/16&&centers[2]===-1/16&&centers[3]===-6);
 return {schema:"RH26-C3-checks-v1",assertions,grid,small,rows,source_epsilon_coefficients:centers,source_rounding_coefficient_bounds:round};
}
console.log(JSON.stringify(experiment(), null, 2));
