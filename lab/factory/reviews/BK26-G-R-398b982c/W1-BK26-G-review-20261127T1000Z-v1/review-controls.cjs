// Independent exact-result review; input is the pinned W3 CONTROLS.json.
function audit(source){
 const out={checks:0,failed:[]};function check(cond,label){out.checks++;if(!cond)out.failed.push(label)}
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const states=Array.from({length:32},(_,i)=>i.toString(2).padStart(5,"0").split("").map(Number));let nulls=[],affine=[],witnessCount=0;
 for(let rule=0;rule<256;rule++){
  const tab=rule.toString(2).padStart(8,"0").split("").reverse().map(Number);
  const update=a=>a.map((v,j)=>tab[4*a[(j+4)%5]+2*v+a[(j+1)%5]]);
  const coeff=tab.map((_,i)=>tab.reduce((x,v,j)=>(j&i)===j?x^v:x,0));
  if(coeff.every((v,i)=>!v||[0,1,2,4].includes(i)))affine.push(rule);
  let vals=states.map(a=>{let b=update(a),c=update(b),d=update(a.map((v,j)=>v^b[j]));return b[2]^c[2]^d[2]^tab[0]});
  let mask=vals.reduce((s,v,i)=>s+v*2**i,0).toString(16).padStart(8,"0");
  check(mask===source.G1.truth_masks[rule],`mask ${rule}`);
  if(vals.every(x=>!x))nulls.push(rule);
  else{let w=source.G1.nonzero_witnesses[rule];check(!!w&&eq(w.neighborhood,states[w.index])&&vals[w.index]===1&&w.defect===1&&w.ring===1,`witness ${rule}`);witnessCount++}
 }
 check(eq(nulls,source.G1.null_rules),"nulls");check(eq(affine,source.G1.affine_rules),"affine");check(eq(nulls.filter(r=>!affine.includes(r)),[4,200]),"exceptions");
 check(source.G1.cases===8192&&source.G1.mismatches.length===0,"reported agreement");
 const field=Array.from({length:70},(_,i)=>Array.from({length:11},(_,j)=>+((7*i+11*j+i*j)%13<6)));
 const scoreRows=[];
 for(const item of source.G2_controls.scorer){
  let radius=item.radius,n=radius<0?1:2**(2*radius+1),counts=Array.from({length:n},()=>[0,0,0,0]); 
  for(let i=0;i<69;i++)for(let j=0;j<11;j++){
   let patch=radius<0?[]:Array.from({length:2*radius+1},(_,k)=>field[i][(j+k-radius+11)%11]);let code=patch.reverse().reduce((s,v)=>2*s+v,0);
   let y=field[i+1][j],split=Math.floor(i/32)%2;counts[code][2*split+y]++;
  }
  let test=counts.reduce((s,c)=>s+c[2]+c[3],0);
  let score=counts.reduce((s,[a,b,c,d])=>{let p=(b+.5)/(a+b+1);return s-c*Math.log2(1-p)-d*Math.log2(p)},0)/test;
  for(let i=0;i<n;i++){let [a,b,c,d]=counts[i];check(a+b===item.train_counts[i]&&b===item.train_ones[i]&&c+d===item.test_counts[i]&&d===item.test_ones[i],`counts ${radius}/${i}`)}
  check(test===352&&test===item.test_cells,`test ${radius}`);check(Math.abs(score-item.scalar)<1e-12&&Math.abs(score-item.grouped)<1e-12,`score ${radius}`);
  check(item.bins===(radius<0?0:n),`bins ${radius}`);scoreRows.push({radius,score,test});
 }
 let testRows=0;for(let i=0;i<511;i++)if(i%64>=32)testRows++;
 check(testRows===255&&source.G2_controls.actual_test_cells===testRows*512,"actual count");check(source.G2_controls.historical_multiplier===131072,"historical count");
 for(let a of source.G2_controls.accounting_control){let g=scoreRows[0].score-scoreRows.find(s=>s.radius===a.radius).score,p=8*2**(2*a.radius+1)/1000;check(Math.abs(a.penalty-p)<1e-12&&Math.abs(a.gross-g*131072/1000)<1e-10&&Math.abs(a.net-(g*131072/1000-p))<1e-10&&Math.abs(a.corrected-(g*130560/1000-p))<1e-10,`accounting ${a.radius}`)}
 let shifted=(7+Math.floor(2/2))%16,pooled=Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>+(i===Math.floor(2/8)&&j===Math.floor(shifted/8))));
 check(shifted===source.G2_controls.frame_control.observed&&eq(pooled,source.G2_controls.frame_control.pooled),"frame");
 return {...out,nulls,affine,witnessCount,ringCases:8192,scoreRows,testRows,seedCasesExecuted:0};
}
const fs=require('node:fs');const input=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));console.log(JSON.stringify(audit(input),null,2));
