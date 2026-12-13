function pilot() {
  const bit=(x,i)=>(x>>i)&1;
  const ruleAt=(r,n,x,i)=>(r>>(4*bit(x,(i+n-1)%n)+2*bit(x,i)+bit(x,(i+1)%n)))&1;
  const E=(r,n,x)=>{let y=0;for(let i=0;i<n;i++)y|=ruleAt(r,n,x,i)<<i;return y};
  const label=(q,i)=>2*bit(q[0],i)+bit(q[1],i);
  const assert=(b,m)=>{if(!b)throw Error(m)};
  assert(Array.from({length:8},(_,j)=>((204>>j)&1)===((j>>1)&1)).every(Boolean),"rule 204");
  let cases=[];
  for(const r of [204,90,110])for(const n of [4,6]){
    const N=2**n, rows=[];
    for(let x=0;x<N;x++){
      const e=E(r,n,x),e2=E(r,n,e),d=x^e,f=e^e2,ed=E(r,n,d),g=f^ed;
      const QG=[d,g],QF=[d,f];
      for(const [old,next] of [[QG,QF],[QF,QG]]){
        assert(old[0]===next[0]&&(old[1]^E(r,n,old[0]))===next[1],"co-location");
        for(let i=0;i<n;i++)assert((bit(old[1],i)^ruleAt(r,n,old[0],i))===bit(next[1],i),"one hop");
      }
      rows.push({x,e,e2,d,f,ed,g,QG,QF});
    }
    if(r===204)assert(rows.every(a=>a.e===a.x&&a.d===0&&a.g===0&&a.f===0),"identity state control");
    const pairsEqual=(a,b)=>a[0]===b[0]&&a[1]===b[1];
    for(let a=0;a<N;a++)for(let b=a+1;b<N;b++)assert(pairsEqual(rows[a].QG,rows[b].QG)===pairsEqual(rows[a].QF,rows[b].QF),"global partition");
    let directions={};
    for(const [src,dst] of [["QG","QF"],["QF","QG"]]){
      let sites=[],comparisons=0,verification=0;
      for(let i=0;i<n;i++){
        const attained=Array.from({length:4},()=>new Set());
        for(const row of rows)attained[label(row[src],i)].add(label(row[dst],i));
        let witness=null;
        for(let a=0;a<N;a++)for(let b=a+1;b<N;b++){
          comparisons++;
          let s=label(rows[a][src],i),s2=label(rows[b][src],i),t=label(rows[a][dst],i),t2=label(rows[b][dst],i);
          if(s===s2&&t!==t2&&!witness)witness={site:i,a,b,source_label:s,target_a:t,target_b:t2};
        }
        const targets=attained.map(v=>[...v].sort((a,b)=>a-b));
        assert(Boolean(witness)===targets.some(v=>v.length>1),"fiber check");
        let map=null;
        if(!witness){
          map=targets.map(v=>v[0]??0);
          for(const row of rows){verification++;assert(map[label(row[src],i)]===label(row[dst],i),"basis map")}
        }
        sites.push({site:i,attained_targets:targets,witness,basis_map:map});
      }
      let first=sites.find(s=>s.witness)?.witness??null;
      directions[`${src}_to_${dst}`]={radius_zero:first===null,minimal_observation_radius:first===null?0:1,first_witness:first,sites,pair_comparisons:comparisons,basis_map_state_site_verifications:verification};
    }
    cases.push({rule:r,n,N,attained_global_labels:new Set(rows.map(a=>a.QG.join(","))).size,global_partition_verified:true,co_location_verified_both_directions:true,one_hop_state_site_direction_checks:2*N*n,directions,rows});
  }
  return {schema:"et26-six-case-pilot-v1",label_encoding:"2*d_i+z_i",unused_label_default:0,cases};
}
console.log(JSON.stringify(pilot(),null,2));
