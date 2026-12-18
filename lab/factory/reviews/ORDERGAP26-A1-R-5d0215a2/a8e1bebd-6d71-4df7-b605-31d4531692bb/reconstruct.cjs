function reconstruct(){
  const w=4,d=1<<(w-1),mask=d-1;
  const sensors=[765,1995,27030,38505,0,43690];
  const zero=()=>Array.from({length:d},()=>Array(d).fill(0));
  const I=zero();for(let i=0;i<d;i++)I[i][i]=1;
  const mul=(A,B)=>{const C=zero();for(let i=0;i<d;i++)for(let k=0;k<d;k++)if(A[i][k])for(let j=0;j<d;j++)if(B[k][j])C[i][j]+=A[i][k]*B[k][j];return C};
  const trace=A=>A.reduce((a,row,i)=>a+row[i],0);
  const adj=zero(),mat={};
  for(const f of sensors)mat[f]=[zero(),zero()];
  for(let s=0;s<d;s++)for(let b=0;b<2;b++){
    const edge=s|(b<<(w-1)),dest=(edge>>1)&mask;
    adj[s][dest]++;
    for(const f of sensors)mat[f][(f>>edge)&1][s][dest]++;
  }
  const pow=[I];for(let g=1;g<=12;g++)pow.push(mul(pow[g-1],adj));
  const hist=(f,gaps)=>Array.from({length:1<<gaps.length},(_,word)=>{
    let M=I;
    for(let j=0;j<gaps.length;j++)M=mul(mul(M,mat[f][(word>>j)&1]),pow[gaps[j]]);
    return trace(M)
  });
  const sample=(N,times)=>times.map((t,i)=>((i+1<times.length?times[i+1]:N)-t-1));
  function choose(N,j){const out=[];function go(xs,next){if(xs.length===j){out.push(xs);return;}for(let i=next;i<N;i++)go([...xs,i],i+1)}go([0],1);return out;}
  const stats={width:w,sensors,normalization:[],rank_one:pow[w-1].every(row=>row.every(x=>x===1)),direct_cases:0,direct_histograms:0,direct_entries:0,direct_mismatches:[],clip_mismatches:[],certificate:{},aliases:{},controls:{},witness:null};
  for(let N=1;N<=12;N++){
    stats.normalization.push([N,trace(pow[N]),2**N]);
    const outs={};for(const f of sensors)outs[f]=Array.from({length:1<<N},(_,x)=>{
      let y=0;for(let t=0;t<N;t++){let edge=0;for(let j=0;j<w;j++)edge|=((x>>((t+j)%N))&1)<<j;y|=((f>>edge)&1)<<t}return y
    });
    for(let j=1;j<=Math.min(3,N);j++)for(const times of choose(N,j)){
      const gaps=sample(N,times),clipped=gaps.map(g=>Math.min(g,w-1)),delta=gaps.reduce((a,b)=>a+b,0)-clipped.reduce((a,b)=>a+b,0);const H={};
      stats.direct_cases++;
      for(const f of sensors){
        let h=Array(1<<j).fill(0);for(const y of outs[f]){let z=0;for(let i=0;i<j;i++)z|=((y>>times[i])&1)<<i;h[z]++}
        const q=hist(f,gaps),c=hist(f,clipped);
        stats.direct_histograms++;stats.direct_entries+=h.length;
        if(h.some((v,i)=>v!==q[i]))stats.direct_mismatches.push({N,times,f,h,q});
        if(q.some((v,i)=>v!==c[i]*2**delta))stats.clip_mismatches.push({N,times,f,q,c,delta});
        H[f]=h;
      }
      if(N<=3&&j<=2)stats.aliases[`${N}:${times.join(",")}`]={f:H[765],g:H[1995]};
      if(N===6&&times.join(",")==="0,3")stats.controls.N6lag3={f:H[765],g:H[1995],parity:H[27030],complement:H[38505]};
    }
  }
  function tuples(j){const r=[];function go(a){if(a.length===j){if(j+a.reduce((x,y)=>x+y,0)>=w)r.push(a);return;}for(let i=0;i<w;i++)go([...a,i])}go([]);return r;}
  for(let j=1;j<=3;j++){
    const g=tuples(j);let mismatch=0,controlMismatch=0,constantMismatch=0,singleMismatch=0;
    for(const a of g){
      let h=hist(765,a),k=hist(1995,a),p=hist(27030,a),q=hist(38505,a);
      if(h.some((v,i)=>v!==k[i])){mismatch++;if(!stats.witness)stats.witness={order:j,gaps:a,N:j+a.reduce((x,y)=>x+y,0),f:h,g:k};}
      if(p.some((v,i)=>v!==q[i]))controlMismatch++;
      if(h.some((v,i)=>v!==hist(0,a)[i]))constantMismatch++;
      if(h.some((v,i)=>v!==hist(43690,a)[i]))singleMismatch++;
    }
    stats.certificate[j]={tuples:g.length,entries:g.length*(1<<j),pair_mismatches:mismatch,parity_complement_mismatches:controlMismatch,constant_mismatches:constantMismatch,single_coordinate_mismatches:singleMismatch}
  }
  return stats
}
console.log(JSON.stringify(reconstruct(),null,2));
