// Exact integer/BigInt enumeration of frozen IG26-A S3 packet, no external packages.
// Run: node s3_exact.js > s3_exact_stdout.json
const run = function exact_s3_experiment() {
  "use strict";
  const perms=[]; for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++) if(new Set([a,b,c]).size===3)perms.push([a,b,c]);
  const key=p=>p.join(""); const ix=Object.fromEntries(perms.map((p,i)=>[key(p),i]));
  const mul=perms.map(p=>perms.map(q=>ix[key(q.map(j=>p[j]))]));
  const inv=perms.map(p=>ix[key(p.map((_,i)=>p.indexOf(i)))]);const e=ix["012"];
  const parity=p=>{let n=0;for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)if(p[i]>p[j])n++;return n%2};
  const cls=perms.map((p,i)=>i===e?0:parity(p)?1:2);
  const chi=[2,0,-1],cid=[0,1,2];
  const conj=perms.map((_,h)=>perms.map((_,g)=>mul[mul[h][g]][inv[h]]));
  const bs=Array.from({length:36},(_,j)=>[Math.floor(j/6),j%6]); const bi=(x,y)=>6*x+y;
  const a=bs.map(([x,y])=>1+ +(x===e)+ +(y===e)+ +(x===y));
  const diff=bs.map(([x,y])=>mul[x][inv[y]]);
  const wB=(i,j)=>{const [x,y]=bs[i], [xx,yy]=bs[j];return 1+2*+(xx===x)+ +(yy===y)+ +(diff[j]===diff[i]);};
  const wC=(j,k)=>{const [x,y]=bs[j], [xx,yy]=bs[k];return 1+ +(xx===mul[x][y])+2*+(yy===mul[y][inv[x]])+ +(diff[k]===diff[j]);};
  const outY=i=>3*cls[bs[i][0]]+cls[bs[i][1]];
  const outZ=(i,j)=>{const [x,y]=bs[i],[xx,yy]=bs[j];return 3*cls[mul[x][inv[xx]]]+cls[mul[y][inv[yy]]];};
  let H={Y1:Array.from({length:36},()=>Array(9).fill(0n)),Z1:Array.from({length:36},()=>Array(9).fill(0n)),Y2:Array.from({length:36},()=>Array(9).fill(0n)),Z2:Array.from({length:36},()=>Array(9).fill(0n))};
  let prior1=Array(36).fill(0n),prior2=Array(36).fill(0n), ZAB=0n,ZABC=0n,ABcount=0,ABCcount=0;
  let reweightedAB=Array.from({length:36},()=>Array(36).fill(0n));
  for(let i=0;i<36;i++)for(let j=0;j<36;j++){
    const ab=BigInt(a[i]*wB(i,j));ABcount++;ZAB+=ab;prior1[i]+=ab;
    H.Y1[i][outY(j)]+=ab;H.Z1[i][outZ(i,j)]+=ab;
    for(let k=0;k<36;k++){
      const abc=ab*BigInt(wC(j,k));ABCcount++;ZABC+=abc;prior2[i]+=abc;
      reweightedAB[i][j]+=abc;
      H.Y2[i][outY(k)]+=abc;H.Z2[i][outZ(i,k)]+=abc;
    }
  }
  const assert=(p,msg)=>{if(!p)throw new Error(msg)};
  assert(ABcount===1296&&ABCcount===46656,"enumeration counts");
  assert(prior1.reduce((s,v)=>s+v,0n)===ZAB&&prior2.reduce((s,v)=>s+v,0n)===ZABC,"normalizers");
  for(let i=0;i<36;i++)for(let nm of ["Y1","Z1","Y2","Z2"])assert(H[nm][i].reduce((s,v)=>s+v,0n)===(nm.endsWith("1")?prior1[i]:prior2[i]),"hist totals");
  let gaugeChecks=0;
  for(let h=0;h<6;h++){
    const gb=i=>bi(conj[h][bs[i][0]],conj[h][bs[i][1]]);
    for(let i=0;i<36;i++) {
      let ii=gb(i);
      assert(a[i]===a[ii]&&diff[ii]===conj[h][diff[i]],"gauge prior/difference");
      for(const nm of ["Y1","Z1","Y2","Z2"])assert(H[nm][i].every((z,v)=>z===H[nm][ii][v]),"gauge conditional laws");
      for(let j=0;j<36;j++) {assert(wB(i,j)===wB(ii,gb(j))&&wC(i,j)===wC(ii,gb(j)),"gauge kernel");gaugeChecks++;}
    }
  }
  const orb=bs.map(([x,y])=>Math.min(...perms.map((_,h)=>bi(conj[h][x],conj[h][y]))));
  const maps={
    full:bs.map((_,i)=>String(i)),
    orbit:orb.map(v=>String(v)),
    sep:bs.map(([x,y])=>`${cls[x]}:${cls[y]}`),
    rel:bs.map(([x,y],i)=>`${cls[x]}:${cls[diff[i]]}`),
    joint:bs.map(([x,y],i)=>`${cls[x]}:${cls[y]}:${cls[diff[i]]}`),
    cx:bs.map(([x,y])=>String(cls[x])),
    cy:bs.map(([x,y])=>String(cls[y])),
    cd:bs.map((_,i)=>String(cls[diff[i]])),
    cxcy:bs.map(([x,y])=>`${cls[x]}:${cls[y]}`),
    cycd:bs.map(([x,y],i)=>`${cls[y]}:${cls[diff[i]]}`)
  };
  const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a||1n};
  const Q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);assert(d>0n,"positive fraction denominator");const g=gcd(n,d);return [n/g,d/g]};
  const add=(u,v)=>Q(u[0]*v[1]+v[0]*u[1],u[1]*v[1]);
  const cmp=(u,v)=>u[0]*v[1]-v[0]*u[1];
  const str=q=>q[1]===1n?String(q[0]):`${q[0]}/${q[1]}`;
  const TV=(p,dp,q,dq)=>Q(p.reduce((s,v,l)=>{const z=v*dq-q[l]*dp;return s+(z<0n?-z:z)},0n),2n*dp*dq);
  const results={}; const componentOrder=["Y1","Z1","Y2","Z2"];
  for(const [name,map] of Object.entries(maps)){
    const groups={};for(let i=0;i<36;i++)(groups[map[i]]??=[]).push(i);
    const entry={states:Object.keys(groups).length,errors:{},means:{}};
    for(const nm of componentOrder){
      const ps=nm.endsWith("1")?prior1:prior2;
      const z=nm.endsWith("1")?ZAB:ZABC;
      let max=Q(0n),avg=Q(0n);
      for(const members of Object.values(groups)){
        const d=members.reduce((s,i)=>s+ps[i],0n),hh=Array(9).fill(0n);
        for(const i of members)for(let j=0;j<9;j++)hh[j]+=H[nm][i][j];
        for(const i of members){
          const err=TV(H[nm][i],ps[i],hh,d);
          if(cmp(err,max)>0n)max=err;
          avg=add(avg,Q(err[0]*ps[i],err[1]*z));
        }
      }
      entry.errors[nm]=str(max);entry.means[nm]=str(avg);
    }
    results[name]=entry;
  }
  assert(results.orbit.states===11&&results.full.states===36,"group orbit count");
  for(const nm of componentOrder)assert(results.orbit.errors[nm]==="0"&&results.full.errors[nm]==="0","exact baseline");
  const comparison=["sep","rel","joint","cycd"];
  const witnesses={};
  for(const name of comparison){
    let best=null;
    const map=maps[name];
    for(let i=0;i<36;i++)for(let j=i+1;j<36;j++)if(map[i]===map[j]&&orb[i]!==orb[j]){
      const d=TV(H.Z2[i],prior2[i],H.Z2[j],prior2[j]);
      if(!best||cmp(d,best.frac)>0n)best={i,j,frac:d};
    }
    if(best){const fmt=i=>({index:i,x:perms[bs[i][0]].join(""),y:perms[bs[i][1]].join(""),orbit:orb[i],Z2_den:String(prior2[i]),Z2_counts:H.Z2[i].map(String)});
      witnesses[name]={b0:fmt(best.i),b0prime:fmt(best.j),tv_Z2:str(best.frac)};
    }
  }
  const pareto=[];
  const names=["sep","rel","joint","cycd","cx","cy","cd","orbit","full"];
  const errNumber=s=>{const [a,b]=s.split("/");return Number(a)/Number(b||1)};
  for(const name of names){const t=results[name],e1=Math.max(errNumber(t.errors.Y1),errNumber(t.errors.Z1)),e2=Math.max(errNumber(t.errors.Y2),errNumber(t.errors.Z2));
    if(!names.some(other=>{if(other===name)return false;const o=results[other],f1=Math.max(errNumber(o.errors.Y1),errNumber(o.errors.Z1)),f2=Math.max(errNumber(o.errors.Y2),errNumber(o.errors.Z2));return o.states<=t.states&&f1<=e1+1e-14&&f2<=e2+1e-14&&(o.states<t.states||f1<e1-1e-14||f2<e2-1e-14)}))pareto.push(name);}
  const abPrior=prior1.map(v=>String(v)),abcPrior=prior2.map(v=>String(v));
  const abToABCReweights=prior1.filter((d,i)=>d*ZABC!==prior2[i]*ZAB).length;
  return {
    schema:"ig26-a-s3-enumeration-v1",
    assumptions:{group:"S3 permutations on {0,1,2}",group_order:6,raw_boundaries:36,simultaneous_conjugacy_orbits:11,pair_configurations:ABcount,triple_configurations:ABCcount,weight_min:1,normalization:"global positive factor-graph normalizers, not Markov row kernels"},
    exact_normalizers:{Z_AB:String(ZAB),Z_ABC:String(ZABC)},
    checks:{all_6_conjugations_of_36_boundaries_and_36_neighbors:gaugeChecks,normalized_histograms:true,full_zero_exact:true,orbit_zero_exact:true,AB_and_ABC_initial_boundary_priors_differ:abToABCReweights>0,number_of_b0_with_different_prior_under_second_join:abToABCReweights},
    joint_outcomes:["(2,2)","(2,0)","(2,-1)","(0,2)","(0,0)","(0,-1)","(-1,2)","(-1,0)","(-1,-1)"],
    summaries:results,pareto_frontier:pareto,witnesses,
    interpretation_note:"Finite exact S3 toy only. Per-join conditioning uses separate globally normalized laws. No quantitative extrapolation, quantum code, or Yang-Mills claim."
  };
};
console.log(JSON.stringify(run(),null,2));
