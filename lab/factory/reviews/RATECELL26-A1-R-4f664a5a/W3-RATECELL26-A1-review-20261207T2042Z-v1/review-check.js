// Independent integer-scaled checker, W3; node review-check.js CENSUS.json
// nonreal is existential on ties; selected unique groups are unambiguous.
const fs=require('fs');
function check(target){
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a),frac=(n,d)=>{if(d<0){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]},fmt=(n,d)=>frac(n,d).join("/");
 const groups=[-1,2,4,6].flatMap(n=>[0,8,16,24,28,32,40].map(w=>({n,w,label:`${n}/8,${w}`,m:16384*n,b:n*n-64*w*w})));
 const anchor=groups.find(g=>g.n===2&&g.w===8),others=groups.filter(g=>g!==anchor);
 const counts=Object.fromEntries(Object.keys(target.counts).map(k=>[k,0])),first={},rows=[],mixed=[];
 function evalAt(gs,rat){let [a,b]=rat;const nums=gs.map(g=>g.m*a+g.b*b),sorted=[...nums].sort((x,y)=>y-x),max=sorted[0],runner=sorted[1],next=sorted.find(x=>x<max),w=gs.filter((g,i)=>nums[i]===max),den=131072*b; if(!nums.every(Number.isSafeInteger)||!Number.isSafeInteger(den))throw Error("unsafe integer");
 return {lambda:fmt(a,b),winners:w.map(g=>g.label),M:fmt(max,den),gap_to_runner_up:fmt(max-runner,den),gap_to_next_distinct:next===undefined?null:fmt(max-next,den),positive:max>0,nonpositive_nonmaximal:w.every(g=>g.n>0),largest_t:w.every(g=>g.n===Math.max(...gs.map(h=>h.n))),unique:w.length===1,all_distinct:new Set(nums).size===3,nonreal:w.some(g=>g.w>0),rates:nums.map(n=>fmt(n,den))};}
 function bump(k,v,record){if(v){counts[k]++;if(["upper_ties","below_crossings","selected_real","selected_nonreal"].includes(k)&&!first[k])first[k]=record}}
 for(let i=0;i<others.length;i++)for(let j=i+1;j<others.length;j++){
 const gs=[anchor,others[i],others[j]].sort((x,y)=>x.n-y.n||x.w-y.w),labels=gs.map(g=>g.label),crossings=[];counts.triples++;
 for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){const g=gs[a],h=gs[b];if(g.m===h.m)continue;let rat=frac(h.b-g.b,g.m-h.m);if(3*rat[0]<=4*rat[1]||3*rat[0]>=5*rat[1])continue;
 const ev=evalAt(gs,rat);let category=ev.winners.includes(g.label)&&ev.winners.includes(h.label)?"upper_ties":"below_crossings";let record={pair:[g.label,h.label],category,...ev};crossings.push(record);bump(category,true,{groups:labels,...record});if(ev.winners.some(s=>s.endsWith(",0"))&&ev.nonreal)mixed.push({groups:labels,lambda:ev.lambda,winners:ev.winners});}
 const fixed=evalAt(gs,[3,2]),grid=Array.from({length:5},(_,i)=>evalAt(gs,[25+i,18])),selected=grid.find(e=>e.all_distinct);
 for(let [prefix,e] of [["fixed",fixed],["selected",selected]]){for(let key of ["positive","nonpositive_nonmaximal","largest_t","unique","all_distinct"])bump(prefix+"_"+key,e[key]);if(!e.largest_t&&!first[prefix+"_largest_t_false"])first[prefix+"_largest_t_false"]={groups:labels,...e}}
 bump(selected.nonreal?"selected_nonreal":"selected_real",true,{groups:labels,...selected});
 for(let g of gs.filter(g=>g.w!==0)){counts.duplicate_signed_checks++;if(g.n*g.n-64*g.w*g.w!==g.n*g.n-64*(-g.w)*(-g.w))counts.duplicate_signed_failures++}rows.push({groups:labels,crossings,fixed,grid,selected});}
 const phases=[0,1,2,3].map(q=>{let shift=(4-q)%4,cos=[1,0,-1,0];return {phase_quarters:q,zero_shift_cos:cos[q],shift_quarters:shift,aligned_cos:cos[(q+shift)%4],zero_shift_fails:cos[q]<=0}});
 const real_sign_controls=[{c:1,shift:0,positive:true},{c:-1,shift:0,positive:false,outside_guard:true}];
 const expected={schema:"ratecell26-exact-census-v1",counts,first,phases,real_sign_controls,rows};let discrepancies=[],comparisons=0;
 function compare(a,b,path){if(a&&b&&typeof a==="object"&&typeof b==="object"){let ks=new Set([...Object.keys(a),...Object.keys(b)]);for(let k of ks)compare(a[k],b[k],path+"."+k)}else{comparisons++;if(a!==b)discrepancies.push({path,expected:a,actual:b})}}compare(expected,target,"census");return {comparisons,discrepancy_count:discrepancies.length,examples:discrepancies.slice(0,12),counts,first,phases,real_sign_controls,mixed_tie_occurrences:mixed};
}
const result=check(JSON.parse(fs.readFileSync(process.argv[2],'utf8')));console.log(JSON.stringify(result,null,2));if(result.discrepancy_count)process.exitCode=1;
