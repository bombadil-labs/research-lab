function reconstruct(census){
  // Independently form residue histograms for the translation and T factors,
  // then multiply integer Gaussian pairs; do not reuse target implementation.
  function pair(hist,k){let re=0,im=0;for(let j=0;j<4;j++){let v=hist[j];switch((k*j)%4){case 0:re+=v;break;case 1:im-=v;break;case 2:re-=v;break;case 3:im+=v;break;}}return [re,im]}
  function mul(a,b){return [a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]]}
  const sets=[[0],[0,1]], cs=[[1,0,0],[1,-1,1]], ws=[[2,2,2,2],[4,4,4,4],[4,2,2,2],[4,2,4,2]];
  const rows=[], mismatches=[];let compared=0;const source=new Map(census.rows.map(r=>[JSON.stringify([r.T,r.k,r.c,r.w]),r]));
  for(const T of sets)for(let k=0;k<4;k++)for(const c of cs)for(const w of ws){
    const hinge=v=>c[0]*Math.max(0,6-v)+c[1]*Math.max(0,3-v)+c[2]*Math.max(0,2-v);
    const h=w.map(hinge), baseline=hinge(2), hist=[0,0,0,0];for(const s of T)hist[s]++;
    const F=pair(hist,k), S=mul(F,pair(h,k)), S0=mul(F,pair(Array(4).fill(baseline),k));
    const D=S.map((v,i)=>v-S0[i]),mod2=D[0]**2+D[1]**2,budget=T.length*h.reduce((a,b)=>a+Math.abs(b-baseline),0);
    const expected={T,k,c,w,S,S0,D,mod2,budget,pass:mod2<=budget**2,uniformFilterPass:S0[0]===(k===0?4*T.length*baseline:0)&&S0[1]===0,leakage:k!==0&&(S[0]!==0||S[1]!==0)};
    const key=JSON.stringify([T,k,c,w]),actual=source.get(key);function compare(a,b,path){if(Array.isArray(a)){a.forEach((v,i)=>compare(v,b?.[i],path+"."+i));return}compared++;if(a!==b)mismatches.push({key,path,expected:a,actual:b})}
    for(const [field,v] of Object.entries(expected))compare(v,actual?.[field],field);rows.push(expected);
  }
  return {rows,source_rows:census.rows.length,unique_source_keys:source.size,scalar_comparisons:compared,mismatches,summary:{rows:rows.length,budget_pass:rows.filter(r=>r.pass).length,uniform_pass:rows.filter(r=>r.uniformFilterPass).length,leaks:rows.filter(r=>r.leakage).length,nontrivial:rows.filter(r=>r.k!==0).length,by_pattern:ws.map(w=>({w,leaks:rows.filter(r=>JSON.stringify(r.w)===JSON.stringify(w)&&r.leakage).length})),max_mod2:Math.max(...rows.map(r=>r.mod2))}};
}
// Run: node reconstruct.js CENSUS.json
const fs=require('node:fs'); console.log(JSON.stringify(reconstruct(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));
