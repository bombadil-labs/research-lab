function runCONT() {
  const start=Date.now(), rows=[], failures=[], counts={};let nchecks=0;
  const check=(name,yes,ctx)=>{nchecks++;counts[name]=(counts[name]||0)+1;if(!yes)failures.push({name,ctx});};
  const prod=(xs)=>xs.reduce((a,b)=>a*b,1);
  const sum=xs=>xs.reduce((a,b)=>a+b,0);
  const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  const histories=n=>{let h=[[]];for(let i=0;i<n;i++)h=h.flatMap(x=>[0,1,2].flatMap(a=>[-1,1].map(b=>[...x,[a,b]])));return h;};
  const summarize=h=>{let n=[0,0,0],s=[0,0,0];for(let [a,b] of h){n[a]++;s[a]+=b;}return [n,s];};
  const distance2=(a,b)=>sum(a.map((x,i)=>Math.abs(x-b[i])));
  const fixedR=[[[12,12],[12,12],[12,12]],[[6,18],[8,16],[9,15]]]; // emission numerators /24, - then +
  for(const N of [1,2,3])for(const e of [0,1,2]){
    const K=(a,b)=>2-e+3*e*(a===b); // /6; eta=e/2
    const axes=a=>[0,1,2].map(b=>K(a,b));
    const weights=histories(N).map(h=>({h,last:h[N-1][0],T:summarize(h),Q:prod(h.slice(1).map(([a],i)=>K(h[i][0],a)))})).filter(x=>x.Q>0);
    const fibers=new Map();for(const x of weights){const k=JSON.stringify(x.T);if(!fibers.has(k))fibers.set(k,[]);fibers.get(k).push(x);}
    check("supported-count",weights.length===(N===1?6:N===2?(e===2?12:36):(e===2?24:216)),{N,e});
    const qden=3*6**(N-1),pden=qden*24**N;
    for(let ri=0;ri<fixedR.length;ri++){
      const R=fixedR[ri], joint=a=>axes(a).flatMap((p,b)=>R[b].map(x=>p*x)); // /144
      let total=0, maxRadiusNumerator=0, maxRadiusDenominator=1, collisions=0, augmentedCollisions=0,maxLast=0;
      let maxWitness=null;
      for(const [key,f] of fibers){
        const [n,s]=f[0].T;const L=prod(n.map((v,a)=>R[a][1]**((v+s[a])/2)*R[a][0]**((v-s[a])/2)));
        const Qsum=sum(f.map(x=>x.Q));let Psum=0;
        for(const x of f){x.P=x.Q*prod(x.h.map(([a,b])=>R[a][b===1?1:0]));Psum+=x.P;total+=x.P;
          check("factorization",x.P===x.Q*L,{N,e,ri,h:x.h});
        }
        for(const x of f)check("recovery-kernel",x.P*Qsum===x.Q*Psum,{N,e,ri,h:x.h});
        const last=[...new Set(f.map(x=>x.last))].sort(),m=last.length;
        maxLast=Math.max(maxLast,m);
        const A=last.map(axes),J=last.map(joint);
        const ac=A[0].map((_,i)=>sum(A.map(v=>v[i]))),jc=J[0].map((_,i)=>sum(J.map(v=>v[i])));
        check("center-normalized",sum(ac)===6*m&&sum(jc)===144*m,{N,e,ri,key});
        for(let i=0;i<m;i++){
          check("next-normalized",sum(A[i])===6&&sum(J[i])===144,{N,e,ri,key,i});
          const dA=distance2(A[i].map(x=>x*m),ac),dJ=distance2(J[i].map(x=>x*m),jc);
          // TV=dA/(12m); theoretical e(m-1)/(2m)
          check("center-radius-axis",dA===6*e*(m-1),{N,e,ri,key,i});
          check("center-radius-joint",dJ===24*dA,{N,e,ri,key,i});
          for(let j=0;j<i;j++){
            const d=distance2(A[i],A[j]),dj=distance2(J[i],J[j]);
            check("pairwise-joint-TV",dj===24*d&&d===6*e,{N,e,ri,key,i,j});
          }
        }
        const uniq=new Set(f.map(x=>JSON.stringify(joint(x.last))));if(uniq.size>1)collisions++;
        const byLast=new Map();for(const x of f){const a=x.last,k=JSON.stringify(joint(a));if(byLast.has(a)&&byLast.get(a)!==k)augmentedCollisions++;byLast.set(a,k);}
        const num=e*(m-1),den=2*m;
        if(num*maxRadiusDenominator>maxRadiusNumerator*den){maxRadiusNumerator=num;maxRadiusDenominator=den;maxWitness={summary:f[0].T,lastAxes:last,historyExamples:last.map(a=>f.find(x=>x.last===a).h),centerNumerators:ac,centerDenominator:6*m};}
      }
      check("total-normalization",total===pden,{N,e,ri});
      check("last-axis-repair",augmentedCollisions===0,{N,e,ri});
      const expectedN=e===1?(N===2?1:N===3?1:0):0, expectedD=N===2?4:N===3?3:1;
      check("worst-radius",maxRadiusNumerator*expectedD===expectedN*maxRadiusDenominator,{N,e,ri});
      let ratio=null,explicit=null;
      const find=as=>weights.find(x=>eq(x.h,as.map(a=>[a,1])));
      if(N===3&&e===1){const a=find([0,0,1]),b=find([0,1,0]);check("unequal-history-ratio",eq(a.T,b.T)&&a.P===4*b.P,{ri});ratio=[a.P,b.P];}
      if(N===2&&e===1){const a=find([0,1]),b=find([1,0]);check("explicit-collision",eq(a.T,b.T)&&eq(axes(a.last),[1,4,1])&&eq(axes(b.last),[4,1,1])&&distance2(axes(a.last),axes(b.last))===6,{ri});explicit={a:a.h,b:b.h,axisNumerators:[axes(a.last),axes(b.last)],denominator:6};}
      rows.push({N,eta:`${e}/2`,rIndex:ri,supportedHistories:weights.length,fibers:fibers.size,maxLast,collisions,augmentedCollisions,totalNumerator:total,totalDenominator:pden,worstRadius:[maxRadiusNumerator,maxRadiusDenominator],maxWitness,ratio,explicit});
    }
  }
  return {schema:"bk26-cont-exact-checks-v1",arithmetic:"Exact safe integers: all probability numerators have common denominators; largest cross products below 2^53",checkCount:nchecks,counts,failures,rows,elapsed_ms:Date.now()-start};
}
console.log(JSON.stringify(runCONT(),null,2));
