// Run: node reproduce.js path/to/W3/CENSUS.json
function compare(observed) {
 let checks=0,errors=[];
 function eq(a,b,p){if(Array.isArray(a)){if(!Array.isArray(b)||a.length!==b.length){errors.push(p+" length");return}a.forEach((v,i)=>eq(v,b[i],p+"."+i));}else if(a&&typeof a==="object"){for(let k of Object.keys(a))eq(a[k],b?.[k],p+"."+k);}else{checks++;if(a!==b)errors.push(p+": "+a+" != "+b);}}
 function rat(n,d){let a=Math.abs(n),b=d;while(b){let r=a%b;a=b;b=r}return d/a===1?String(n/a):n/a+"/"+d/a}
 const rows=[], accidental=[];
 for(let t of [1,4,16])for(let c of [-4,0,5])for(let y of [-3,0,4]){
  const D=16*t,plus=t*y+2*c,minus=t*y-2*c,common=4*t*c*y+4*c*c,truth=-t*t*y*y,good=common-plus*plus,bad=common-minus*minus;
  const row={T:rat(t,4),c:rat(c,2),y:rat(y,2),b:rat(plus,2*t),mutant_b:rat(minus,2*t),target:rat(truth,D),correct:rat(good,D),mutant:rat(bad,D),correct_equal:good===truth,mutant_equal:bad===truth,mutant_delta:rat(bad-truth,D)};
  rows.push(row);if(row.mutant_equal)accidental.push({T:row.T,c:row.c,y:row.y});
 }
 const rectangles=[1,2,4,8,16,32].map(N=>({N,pair:[true,false].map(full=>{
 const cols=N+Number(full),row_sums=Array.from({length:N},(_,i)=>i+1<=cols?1-Number(i+2<=cols):0),column_sums=Array.from({length:cols},(_,i)=>Number(i+1<=N)-Number(i>=1&&i<=N));
 return {label:full?"row-complete":"column-complete",rows:N,columns:cols,row_sums,column_sums,total:row_sums.reduce((a,b)=>a+b,0),absolute_mass:N+Math.min(N,cols-1),boundary:{first_column:column_sums[0],last_column:column_sums[cols-1],last_row:row_sums[N-1]}}
 })}));
 const summary={correct_equal:rows.filter(r=>r.correct_equal).length,mutant_equal:accidental.length,mutant_fail:rows.length-accidental.length,accidental};
 eq({rows,rectangles,summary},observed,"census");
 return {checks,errors,summary,rectangles:rectangles.map(r=>({N:r.N,totals:r.pair.map(v=>v.total),masses:r.pair.map(v=>v.absolute_mass)}))};
}

if(typeof require!=="undefined") console.log(JSON.stringify(compare(JSON.parse(require("fs").readFileSync(process.argv[2],"utf8"))),null,2));
