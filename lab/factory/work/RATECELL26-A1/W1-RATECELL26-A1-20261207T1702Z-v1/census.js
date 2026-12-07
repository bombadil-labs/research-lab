// Exact frozen finite census; t=n/8, L=(16384*n*lambda+n*n-64*w*w)/131072.
function census(){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b]}return a};
 const F=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}let g=gcd(a,b);return [a/g,b/g]};
 const cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
 const sub=(a,b)=>F(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
 const str=a=>a[0]+"/"+a[1];
 const groups=[-1,2,4,6].flatMap(n=>[0,8,16,24,28,32,40].map(w=>({n,w})));
 const anchor=groups.find(g=>g.n===2&&g.w===8),others=groups.filter(g=>g!==anchor);
 const key=g=>`${g.n}/8,${g.w}`,B=g=>BigInt(g.n*g.n-64*g.w*g.w);
 const L=(g,l)=>F(BigInt(g.n)*16384n*l[0]+B(g)*l[1],131072n*l[1]);
 const evaluate=(gs,l)=>{let vals=gs.map(g=>L(g,l)),order=vals.map((v,i)=>i).sort((i,j)=>cmp(vals[j],vals[i])||i-j),max=vals[order[0]], winners=order.filter(i=>cmp(vals[i],max)===0),distinct=order.find(i=>cmp(vals[i],max)<0);return {lambda:str(l),winners:winners.map(i=>key(gs[i])),M:str(max),gap_to_runner_up:str(sub(max,vals[order[1]])),gap_to_next_distinct:distinct===undefined?null:str(sub(max,vals[distinct])),positive:cmp(max,F(0))>0,nonpositive_nonmaximal:winners.every(i=>gs[i].n>0),largest_t:winners.every(i=>gs[i].n===Math.max(...gs.map(g=>g.n))),unique:winners.length===1,all_distinct:new Set(vals.map(str)).size===gs.length,nonreal:winners.some(i=>gs[i].w>0),rates:vals.map(str)}};
 let rows=[],counts={triples:0,upper_ties:0,below_crossings:0,fixed_positive:0,fixed_nonpositive_nonmaximal:0,fixed_largest_t:0,fixed_unique:0,fixed_all_distinct:0,selected_positive:0,selected_nonpositive_nonmaximal:0,selected_largest_t:0,selected_unique:0,selected_all_distinct:0,selected_nonreal:0,selected_real:0,duplicate_signed_checks:0,duplicate_signed_failures:0},first={};
 const record=(k,v)=>{if(!(k in first))first[k]=v};
 for(let i=0;i<others.length;i++)for(let j=i+1;j<others.length;j++){
  let gs=[anchor,others[i],others[j]].sort((a,b)=>a.n-b.n||a.w-b.w),keys=gs.map(key),crossings=[];
  for(let u=0;u<3;u++)for(let v=u+1;v<3;v++){if(gs[u].n===gs[v].n)continue;let l=F(B(gs[v])-B(gs[u]),16384n*BigInt(gs[u].n-gs[v].n));if(cmp(l,F(4,3))<=0||cmp(l,F(5,3))>=0)continue;let ev=evaluate(gs,l);let category=ev.winners.includes(keys[u])&&ev.winners.includes(keys[v])?"upper_ties":"below_crossings";let cr={pair:[keys[u],keys[v]],category,...ev};crossings.push(cr);counts[category]++;record(category,{groups:keys,...cr});}
  let fixed=evaluate(gs,F(3,2)),grid=[1,2,3,4,5].map(j=>evaluate(gs,F(24+j,18))),selected=grid.find(e=>e.all_distinct)??null;
  counts.triples++;
  for(let [label,e] of [["fixed",fixed],["selected",selected]]){if(!e){record("no_tie_free",{groups:keys,grid});continue}for(let k of ["positive","nonpositive_nonmaximal","largest_t","unique","all_distinct"]){if(e[k])counts[label+"_"+k]++;else record(label+"_"+k+"_false",{groups:keys,...e});}}
  if(selected){counts[selected.nonreal?"selected_nonreal":"selected_real"]++;record(selected.nonreal?"selected_nonreal":"selected_real",{groups:keys,...selected})}
  for(let g of gs.filter(x=>x.w>0)){counts.duplicate_signed_checks++;if(cmp(L(g,F(3,2)),L({...g,w:-g.w},F(3,2)))!==0)counts.duplicate_signed_failures++;}
  rows.push({groups:keys,crossings,fixed,grid,selected});
 }
 const phases=[0,1,2,3].map(q=>({phase_quarters:q,zero_shift_cos:[1,0,-1,0][q],shift_quarters:(4-q)%4,aligned_cos:[1,0,-1,0][(q+(4-q)%4)%4],zero_shift_fails:q!==0}));
 return {schema:"ratecell26-exact-census-v1",counts,first,phases,real_sign_controls:[{c:1,shift:0,positive:true},{c:-1,shift:0,positive:false,outside_guard:true}],rows};
}
console.log(JSON.stringify(census(),null,2));
