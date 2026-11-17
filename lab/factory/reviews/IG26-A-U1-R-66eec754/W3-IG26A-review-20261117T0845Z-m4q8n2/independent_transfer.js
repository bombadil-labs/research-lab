// Independently constructed exact two-transfer-matrix S3 review reproducer.
// Run: node independent_transfer.js > independent_checks.json
function independent_transfer_check() {
  const permutations=[];
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)
    if(i!==j&&j!==k&&i!==k) permutations.push([i,j,k]);
  const index=new Map(permutations.map((p,i)=>[p.join(""),i]));
  const multiply=(u,v)=>index.get(permutations[v].map(a=>permutations[u][a]).join(""));
  const inverse=u=>index.get([0,1,2].map(a=>permutations[u].indexOf(a)).join(""));
  const identity=index.get("012");
  const parity=u=>{const p=permutations[u];let v=0;for(let a=0;a<3;a++)for(let b=a+1;b<3;b++)v+=p[a]>p[b]?1:0;return v%2};
  const type=u=>u===identity?0:(parity(u)?1:2);
  const bs=Array.from({length:36},(_,n)=>[n/6|0,n%6]);
  const d=bs.map(([x,y])=>multiply(x,inverse(y)));
  const priorWeight=bs.map(([x,y])=>1+(x===identity)+(y===identity)+(x===y));
  const B=bs.map(([x,y],i)=>bs.map(([u,v],j)=>1+2*(u===x)+(v===y)+(d[j]===d[i])));
  const C=bs.map(([x,y],i)=>bs.map(([u,v],j)=>1+(u===multiply(x,y))+2*(v===multiply(y,inverse(x)))+(d[j]===d[i])));
  const rowB=B.map(r=>r.reduce((a,b)=>a+b,0)),rowC=C.map(r=>r.reduce((a,b)=>a+b,0));
  const M=B.map(row=>Array.from({length:36},(_,k)=>row.reduce((s,w,j)=>s+w*C[j][k],0)));
  const N1=priorWeight.map((a,i)=>a*rowB[i]);
  const N2=priorWeight.map((a,i)=>a*M[i].reduce((x,y)=>x+y,0));
  const Z1=N1.reduce((s,x)=>s+x,0),Z2=N2.reduce((s,x)=>s+x,0);
  const hist={Y1:[],Z1:[],Y2:[],Z2:[]};
  function outcomeY(k){const [x,y]=bs[k];return 3*type(x)+type(y)}
  function outcomeZ(i,k){const [x,y]=bs[i], [u,v]=bs[k];return 3*type(multiply(x,inverse(u)))+type(multiply(y,inverse(v)))}
  for(let i=0;i<36;i++){
    for(const [tag,matrix] of [["1",B],["2",M]]){
      const HY=Array(9).fill(0n),HZ=Array(9).fill(0n);
      for(let k=0;k<36;k++){
        const w=BigInt(priorWeight[i]*matrix[i][k]);
        HY[outcomeY(k)]+=w;HZ[outcomeZ(i,k)]+=w;
      }
      hist["Y"+tag][i]=HY;hist["Z"+tag][i]=HZ;
    }
  }
  const sum=v=>v.reduce((a,b)=>a+b,0n);
  function gcd(x,y){while(y!==0n){[x,y]=[y,x%y]}return x}
  function frac(p,q=1n){const g=gcd(p,q);return [p/g,q/g]}
  function add(u,v){return frac(u[0]*v[1]+v[0]*u[1],u[1]*v[1])}
  function cmp(u,v){const t=u[0]*v[1]-v[0]*u[1];return t>0n?1:t<0n?-1:0}
  function max(u,v){return cmp(u,v)>=0?u:v}
  const fmt=u=>u[1]===1n?u[0].toString():`${u[0]}/${u[1]}`;
  function tv(a,da,b,db){let t=0n;for(let k=0;k<a.length;k++){let z=a[k]*db-b[k]*da;t+=z>0n?z:-z}return frac(t,2n*da*db)}
  const orbit=bs.map(([x,y])=>Math.min(...permutations.map((_,h)=>{
    const t=u=>multiply(multiply(h,u),inverse(h));return t(x)*6+t(y)})));
  const groups={
    full:bs.map((_,i)=>String(i)),
    orbit:orbit.map(String),
    sep:bs.map(([x,y])=>`${type(x)}:${type(y)}`),
    rel:bs.map(([x,y],i)=>`${type(x)}:${type(d[i])}`),
    joint:bs.map(([x,y],i)=>`${type(x)}:${type(y)}:${type(d[i])}`),
    cx:bs.map(([x])=>String(type(x))),
    cy:bs.map(([x,y])=>String(type(y))),
    cd:bs.map((_,i)=>String(type(d[i]))),
    cxcy:bs.map(([x,y])=>`${type(x)}:${type(y)}`),
    cycd:bs.map(([x,y],i)=>`${type(y)}:${type(d[i])}`)
  };
  let values={};
  for(const [name,map] of Object.entries(groups)){
    const cells=new Map();
    for(let i=0;i<36;i++){const key=map[i];if(!cells.has(key))cells.set(key,[]);cells.get(key).push(i)}
    const errors={},means={};
    for(const nm of ["Y1","Z1","Y2","Z2"]){
      const ps=nm.endsWith("1")?N1:N2,Z=BigInt(nm.endsWith("1")?Z1:Z2);
      let worst=[0n,1n],weighted=[0n,1n];
      for(const members of cells.values()){
        const total=BigInt(members.reduce((v,i)=>v+ps[i],0));
        const mix=Array(9).fill(0n);
        for(const i of members)for(let h=0;h<9;h++)mix[h]+=hist[nm][i][h];
        for(const i of members){
          const v=tv(hist[nm][i],BigInt(ps[i]),mix,total);
          worst=max(worst,v);weighted=add(weighted,frac(v[0]*BigInt(ps[i]),v[1]*Z));
        }
      }
      errors[nm]=fmt(worst);means[nm]=fmt(weighted);
    }
    values[name]={states:cells.size,errors,means};
  }
  let gaugeChecks=0, histControls=0;
  for(let h=0;h<6;h++){
    const transform=(i)=>{const [x,y]=bs[i],conj=u=>multiply(multiply(h,u),inverse(h));return 6*conj(x)+conj(y)};
    for(let i=0;i<36;i++){
      const ii=transform(i);
      if(priorWeight[i]!==priorWeight[ii])throw Error("gauge prior");
      for(const nm of ["Y1","Z1","Y2","Z2"]){
        if(hist[nm][i].some((v,k)=>v!==hist[nm][ii][k]))throw Error("gauge hist");
        histControls++;
      }
      for(let j=0;j<36;j++){
        if(B[i][j]!==B[ii][transform(j)]||C[i][j]!==C[ii][transform(j)])throw Error("gauge transition");
        gaugeChecks++;
      }
    }
  }
  const checks={
    source_commit:"66eec7540fc167afd4424c956d320aae8b91b785",
    method:"Independent two-matrix transfer contraction (B*C), not source's triple-enumeration implementation",
    raw_boundaries:36,
    independent_burnside_orbit_count:new Set(orbit).size,
    sum_prior_weight:priorWeight.reduce((s,x)=>s+x,0),
    B_row_sums:[Math.min(...rowB),Math.max(...rowB)],
    C_row_sums:[Math.min(...rowC),Math.max(...rowC)],
    Z_AB:Z1,Z_ABC:Z2,
    initial_prior_unchanged_after_second_join:N1.every((v,i)=>BigInt(v)*BigInt(Z2)===BigInt(N2[i])*BigInt(Z1)),
    all_histograms_normalized:["Y1","Z1","Y2","Z2"].every(nm=>hist[nm].every((row,i)=>sum(row)===BigInt(nm.endsWith("1")?N1[i]:N2[i]))),
    gauge_transition_checks:gaugeChecks,
    gauge_hist_controls:histControls,
    exact_summary_metrics:values,
    second_join_rel_pair_TV:fmt(tv(hist.Z2[6],BigInt(N2[6]),hist.Z2[9],BigInt(N2[9]))),
    second_join_cycd_pair_TV:fmt(tv(hist.Z2[1],BigInt(N2[1]),hist.Z2[19],BigInt(N2[19]))),
    joint_same_partition_as_orbit:bs.every((_,i)=>bs.every((_,j)=>(groups.joint[i]===groups.joint[j])===(orbit[i]===orbit[j]))),
  };
  if(Z1!==3240||Z2!==194400||!checks.all_histograms_normalized||!checks.joint_same_partition_as_orbit)throw Error("basic independent check failed");
  const expected={
    sep:{states:9,errors:{Y1:"1/45",Z1:"0",Y2:"3/200",Z2:"0"}},
    rel:{states:9,errors:{Y1:"1/15",Z1:"0",Y2:"0",Z2:"1/300"}},
    orbit:{states:11,errors:{Y1:"0",Z1:"0",Y2:"0",Z2:"0"}},
    joint:{states:11,errors:{Y1:"0",Z1:"0",Y2:"0",Z2:"0"}},
    cx:{states:3,errors:{Y1:"17/210",Z1:"0",Y2:"19/1200",Z2:"1/160"}},
    cy:{states:3,errors:{Y1:"3/20",Z1:"0",Y2:"19/1200",Z2:"3/200"}},
    cd:{states:3,errors:{Y1:"5/28",Z1:"0",Y2:"0",Z2:"13/840"}},
    cycd:{states:9,errors:{Y1:"2/15",Z1:"0",Y2:"0",Z2:"1/75"}},
  };
  const mismatches=[];
  for(const [name,record] of Object.entries(expected)){
    if(values[name].states!==record.states)mismatches.push(name+" state count");
    for(const [q,v]of Object.entries(record.errors))if(values[name].errors[q]!==v)mismatches.push(`${name}.${q}`);
  }
  if(checks.second_join_rel_pair_TV!=="1/200"||checks.second_join_cycd_pair_TV!=="1/50")mismatches.push("witness TV");
  checks.verified_against_original=mismatches.length===0;
  checks.mismatches=mismatches;
  return checks;
}
console.log(JSON.stringify(independent_transfer_check(),null,2));
