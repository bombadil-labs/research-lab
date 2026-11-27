// Executed after immutable census freeze; usage node compare.js CHECKS.json expected.json
function compare(a,b){
  const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const union=new Set();for(let k=0;k<4;k++)for(let t=0;t<256;t++){let mask=0;for(let i=0;i<16;i++){let j=((i>>(k+1))<<k)|(i&((1<<k)-1));mask|=((t>>j)&1)<<i;}union.add(mask);}
  const sorted=[...union].sort((x,y)=>x-y);
  const checks={component_pairs:a.component_pair_count===b.component_pairs,image_masks:eq(a.image,b.image_masks),intersection_masks:eq(a.intersection,b.intersection_masks),image_size:a.image_size===b.image_size,intersection_size:a.intersection_size===b.intersection_size,union_size:a.trivial_size===b.eca_union_size,nonlinear_size:a.nonlinear===b.nonlinear_intersection_size,image_degrees:eq(a.image_degrees,Array.from({length:5},(_,i)=>b.image_degree_counts[i]??0)),intersection_degrees:eq(a.intersection_degrees,Array.from({length:5},(_,i)=>b.intersection_degree_counts[i]??0)),direct_union_matches_embedding:eq(a.trivial,sorted),witness_masks:a.witness.L===b.witness.left_mask&&a.witness.R===b.witness.right_mask&&a.witness.mask===b.witness.effective_mask,witness_rows:b.witness.truth_table.every(([w,x,y,z,v])=>v===((a.witness.mask>>(8*w+4*x+2*y+z))&1))&&b.witness.truth_table.length===16};
  return {checks,all_pass:Object.values(checks).every(Boolean),source_union_hash_not_recomputed:true,independent_full_union_embedding_crosscheck:true};
}
const fs=require('fs');console.log(JSON.stringify(compare(...process.argv.slice(2).map(x=>JSON.parse(fs.readFileSync(x,'utf8')))),null,2));
