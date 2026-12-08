// Independent scaled-integer replay; node reproduce.js CENSUS.json
function reproduce(j){
 const F=[[1,1,1,1,1,1,1],[1,4,1,1,1,1,1],[1,1,1,4096,1,1,1],[1,1,1,1,4096,1,1],[1,1,1,1,1,4096,1],[1,1,1,1,1,1,4096],[1,1,1,"1/2","1/2","1/2",1],[1,0,1,1,1,1,1]];
 let count=0,errors=[],summaries=[];
 const chk=(a,b,k)=>{count++;if(JSON.stringify(a)!==JSON.stringify(b))errors.push(k)};
 chk(j.rows.length,256,"row count");chk(j.summaries.length,8,"summary count");
 for(let i=0;i<8;i++){let [m,q,k,a,b,c,d]=F[i], rows=[];
 for(let n=1;n<=32;n++){let E=1+Math.max(q*n,(2*m+k)*n,m*n,2*m*n),D=1n<<BigInt(E),term=(v,e)=>v==="1/2"?1n<<BigInt(E-e-1):BigInt(v)<<BigInt(E-e),l1=term(a,q*n),l2=term(b,(2*m+k)*n),v1=term(c,m*n),v2=term(d,2*m*n),L=l1+l2,V=v1+v2,half=D/2n;
 const reduce=x=>{let den=D;while(den>1n&&x%2n===0n){x/=2n;den/=2n}return [String(x),String(den)]};
 let r={fixture:"F"+i,n,l1:reduce(l1),l2:reduce(l2),v1:reduce(v1),v2:reduce(v2),L:reduce(L),V:reduce(V),lower:L<=half,upper:V<half,joint:L<=half&&V<half,weak_upper:V<=half,per_term:l1<=half&&l2<=half};rows.push(r);
 let actual=j.rows[i*32+n-1];for(let [key,value] of Object.entries(r)){if(Array.isArray(value)){for(let z=0;z<value.length;z++)chk(value[z],actual[key][z],`${i}/${n}/${key}/${z}`)}else chk(value,actual[key],`${i}/${n}/${key}`)}}
 const first=f=>rows.find(f)?.n??null,tail=k=>{let n=first(r=>r[k]);return n===null?null:rows.slice(n-1).every(r=>r[k])};
 let s={fixture:"F"+i,tuple:F[i],lower_first:first(r=>r.lower),upper_first:first(r=>r.upper),joint_first:first(r=>r.joint),lower_tail:tail("lower"),upper_tail:tail("upper"),joint_tail:tail("joint"),weak_upper_false_positive:first(r=>r.weak_upper&&!r.upper),per_term_false_positive:first(r=>r.per_term&&!r.lower)};
 for(let [key,value] of Object.entries(s)){if(Array.isArray(value)){value.forEach((x,z)=>chk(x,j.summaries[i][key][z],`${i}/${key}/${z}`))}else chk(value,j.summaries[i][key],`${i}/${key}`)}summaries.push(s)}
 return {comparisons:count,discrepancies:errors,summaries};
}
const j=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8')); const r=reproduce(j); console.log(JSON.stringify(r,null,2)); if(r.discrepancies.length)process.exitCode=1;
