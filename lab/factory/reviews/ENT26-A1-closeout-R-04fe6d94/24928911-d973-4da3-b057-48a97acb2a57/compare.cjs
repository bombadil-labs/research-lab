// Input order: [["f474c88b8dc372e62a1d69ec19b997ddce755685","lab/factory/work/ENT26-A1/W1-ENT26-A1-recovery-r2312-20261217/checkpoint-1-evidence.json"],["c08b22be44afd0a48ec681a9e7d9350869d90974","lab/factory/work/ENT26-A1/83584171-83a5-487b-b391-4dffd21cc584/primary-n16-summary.json"],["ac38ef21a7ecea0b1a2401eafb2a9195551f0b8b","lab/factory/work/ENT26-A1/83584171-83a5-487b-b391-4dffd21cc584/shifted-n16-summary.json"],["04fe6d941c28adad06436aebe7c2a425f8ad46e4","lab/factory/work/ENT26-A1-closeout/ef96d609-f32c-40d1-a8f6-6e8e8b8fe49a/RESULT-v2.json"]]
// Node: node compare.cjs n8.json primary.json shifted.json closeout.json
function compare([a8,a16,a16s,fin]) {
 const failures=[], tally={}, max={}, cells=[], partitions=new Map(), data=new Map();
 const chk=(tag,ok,loc)=>{tally[tag]=(tally[tag]||0)+1;if(!ok)failures.push([tag,loc]);};
 const eq=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
 const near=(tag,a,b,loc)=>{let d=Math.abs(a-b);max[tag]=Math.max(max[tag]||0,d);chk(tag,Number.isFinite(d)&&d<1e-10,loc);};
 const mapEq=(a,b)=>a.size===b.size&&[...a].every(([k,v])=>b.get(k)===v);
 const hist=(v)=>{let m=new Map();for(const k of v)m.set(k,(m.get(k)||0)+1);return m;};
 const fo=(m)=>hist(m.values());
 const H=(counts,M)=>{let sum=0;for(const c of counts)if(c)sum-=c/M*Math.log2(c/M);return sum;};
 const pairs=(n)=>n*(n-1)/2;
 const pairSum=(m)=>[...m.values()].reduce((s,x)=>s+pairs(x),0);
 const intern=(arr)=>{let m=new Map(), labels=new Int32Array(arr.length);for(let i=0;i<arr.length;i++){let k=arr[i];if(!m.has(k))m.set(k,m.size);labels[i]=m.get(k);}return labels;};
 const toMap=(arr)=>new Map(arr.map(([k,v])=>[Number(k),v]));
 const toDigits=(s,b,n)=>{let d=0;for(let i=0;i<n/b;i++)d=d*(b+1)+Number(s.split(",")[i]);return d;};
 const evolve=(x,n,rule)=>{if(rule==="rotation")return ((x<<1)&((1<<n)-1))|(x>>(n-1));for(let o of [0,2]){let y=x;for(let j=0;j<n;j+=4){let a=(o+j)%n,b=(a+1)%n,c=(a+2)%n;if((x>>a&1)&&(x>>b&1))y^=1<<c;}x=y;}return x;};
 const sensor=(x,n,b,o)=>{let y=0;for(let j=0;j<n;j+=b){let c=0;for(let k=0;k<b;k++)c+=x>>((o+j+k)%n)&1;y=y*(b+1)+c;}return y;};
 const full=(n,rule,o,b)=>{
   const M=1<<n, e=Array.from({length:M},(_,x)=>evolve(x,n,rule)), y=Array.from({length:M},(_,x)=>sensor(x,n,b,o)), Y=(b+1)**(n/b), mh=hist(y), h=H(mh.values(),M);
   let orbit=Array.from({length:M},(_,x)=>x), lag=[];
   for(let t=0;t<=16;t++){let j=hist(orbit.map((v,i)=>y[i]*Y+y[v]));let d=H(j.values(),M)-h;lag.push({j,d,norm:d/h});orbit=orbit.map(v=>e[v]);}
   let p=intern(y), ps=[p], hs=[hist(p)], closed=-1;
   for(let t=0;t<128;t++){let q=intern(y.map((v,x)=>v*M+p[e[x]]));if(eq(p,q)){closed=t;break;}p=q;ps.push(p);hs.push(hist(p));}
   let U=n-H(hs.at(-1).values(),M);
   const key=`${n}/${rule}/${o}/${b}`;
   partitions.set(key,ps);data.set(key,{lag,U,closed,classes:hs.at(-1).size});
   return {M,Y,mh,h,lag,ps,hs,closed,U,key,y,e};
 };
 for(const author of a8.cells){
   let c=full(8,author.name,author.o,author.b), b=author.b, loc=c.key;
   let am=new Map(Object.entries(author.marginal).map(([s,k])=>[toDigits(s,b,8),k]));
   chk("N8_marginal_maps",mapEq(am,c.mh),loc);near("H0",c.h,author.H0,loc);
   for(let row of author.lag){
    let j=new Map(Object.entries(row.joint).map(([s,k])=>{let [a,z]=s.split("|");return [toDigits(a,b,8)*c.Y+toDigits(z,b,8),k];}));
    chk("N8_joint_maps",mapEq(j,c.lag[row.t].j),loc+"/"+row.t);near("D",c.lag[row.t].d,row.D,loc+"/"+row.t);near("normalized_D",c.lag[row.t].norm,row.normalized,loc+"/"+row.t);
    if(row.collision){let [u,v]=row.collision;for(let i=0;i<row.t;i++){u=c.e[u];v=c.e[v];}chk("N8_factor_witness",c.y[row.collision[0]]===c.y[row.collision[1]]&&c.y[u]!==c.y[v],loc+"/"+row.t);}
   }
   for(let row of author.history){let h=c.hs[row.t];chk("N8_history_size_maps",mapEq(fo(h),new Map(Object.entries(row.class_size_histogram).map(([k,v])=>[+k,v]))),loc+"/"+row.t);chk("history_classes",h.size===row.classes,loc+"/"+row.t);near("history_entropy",H(h.values(),c.M),row.A,loc+"/"+row.t);}
   chk("closure",c.closed===author.closure_t,loc);near("residual",c.U,author.U,loc);chk("N8_final_labels",eq(Array.from(c.ps.at(-1)),author.final_labels),loc);
   cells.push({key:loc,U:c.U,classes:c.hs.at(-1).size,closure:c.closed});
 }
 for(let a of [a16,a16s]){
   for(let b of [2,4,8]){
     let x=a.results[b], c=full(16,"nonlinear",a.origin,b), loc=c.key;
     chk("N16_marginal_maps",mapEq(c.mh,toMap(x.marginal)),loc);near("H0",c.h,x.H0,loc);
     for(let row of x.D){chk("N16_joint_size_maps",mapEq(fo(c.lag[row.t].j),toMap(row.joint_frequency_of_frequencies)),loc+"/"+row.t);near("D",c.lag[row.t].d,row.d,loc+"/"+row.t);near("normalized_D",c.lag[row.t].norm,row.normalized,loc+"/"+row.t);
       if(row.witness){let [u,v]=row.witness;for(let i=0;i<row.t;i++){u=c.e[u];v=c.e[v];}chk("N16_factor_witness",c.y[row.witness[0]]===c.y[row.witness[1]]&&c.y[u]!==c.y[v],loc+"/"+row.t);}}
     for(let row of x.A){let h=c.hs[row.t];chk("N16_history_size_maps",mapEq(fo(h),toMap(row.class_size_histogram)),loc+"/"+row.t);chk("history_classes",h.size===row.classes,loc+"/"+row.t);near("history_entropy",H(h.values(),c.M),row.H,loc+"/"+row.t);}
     chk("closure",c.closed===x.closure,loc);near("residual",c.U,x.U,loc);if(x.residual_witness){let [u,v]=x.residual_witness;chk("N16_residual_witness",u!==v&&c.ps.at(-1)[u]===c.ps.at(-1)[v],loc);}
     cells.push({key:loc,U:c.U,classes:c.hs.at(-1).size,closure:c.closed});
   }
 }
 function disagree(f,g){let n=f.length, j=hist(Array.from(f,(x,i)=>x*n+g[i]));return pairSum(hist(f))+pairSum(hist(g))-2*pairSum(j);}
 for(let row of a8.comparisons){let a=partitions.get(`8/${row.name}/${row.o}/${row.b}`),b=partitions.get(`8/${row.name}/${row.o}/${2*row.b}`);let f=a[Math.min(row.t,a.length-1)],g=b[Math.min(row.t,b.length-1)];chk("N8_partition_disagreement",disagree(f,g)===row.disagreement_pairs,`${row.name}/${row.o}/${row.b}/${row.t}`);}
 for(let a of [a16,a16s])for(let set of a.nesting)for(let row of set.rows){let f=partitions.get(`16/nonlinear/${a.origin}/${set.a}`),g=partitions.get(`16/nonlinear/${a.origin}/${set.b}`);if(!f||!g){failures.push(["nesting_keys",set.a,set.b]);continue;}chk("N16_partition_disagreement",disagree(f[Math.min(row.t,f.length-1)],g[Math.min(row.t,g.length-1)])===row.pairs,`${a.origin}/${set.a}/${set.b}/${row.t}`);}
 const interp=(v,t)=>{let a=Math.floor(t), b=Math.ceil(t);return a===b?v[a]:v[a]+(v[b]-v[a])*(t-a);};
 function fit(n,rule,o,z){let d=[2,4,8].map(b=>data.get(`${n}/${rule}/${o}/${b}`).lag.map(v=>v.norm)), train=[],test=[];for(let t=1;t<=16;t++){train.push(Math.abs(d[1][t]-interp(d[0],t*(2/4)**z)));test.push(Math.abs(d[2][t]-(interp(d[0],t*(2/8)**z)+interp(d[1],t*(4/8)**z))/2));}let mean=v=>v.reduce((a,b)=>a+b,0)/v.length;return [z,mean(train),mean(test),mean(test.slice(0,8))];}
 let fits=[];for(let row of fin.primary_fit){let got=fit(16,"nonlinear",0,row[0]);for(let i=1;i<4;i++)near("primary_fit",got[i],row[i],`${row[0]}/${i}`);fits.push(got);}
 for(let row of fin.heldout_rows){let n=+row[0],rule=row[1],o=+row[2];for(let i=0;i<3;i++)near("closeout_residual",data.get(`${n}/${rule}/${o}/${[2,4,8][i]}`).U,row[i+3],`${n}/${rule}/${o}/${i}`);for(let i=0;i<2;i++){let a=fit(n,rule,o,i);near("closeout_fit",a[2],row[7+i],`${n}/${rule}/${o}/${i}`);near("closeout_fit",a[3],row[9+i],`${n}/${rule}/${o}/${i}/short`);}}
 return {tally,max,failures,cells,fits,selected_z:fits.reduce((a,b)=>b[1]<a[1]?b:a)[0]};
}
const fs=require('node:fs');console.log(JSON.stringify(compare(process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
