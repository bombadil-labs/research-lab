// W3 independent reconstruction, standard Node.js, no external dependencies.
function audit(target,fixture){
 const truth=(n,m)=>Array.from({length:n},(_,i)=>Math.floor(m/2**i)%2);
 const mask=a=>a.reduce((s,b,i)=>s+b*2**i,0);
 const bits=Array.from({length:16},(_,i)=>truth(4,i).reverse());
 const pairTables=Array.from({length:16},(_,i)=>truth(4,i));
 const img=new Set(), pairHist={};
 for(const R of pairTables)for(const L of pairTables){
   const v=mask(bits.map(([a,b,c,d])=>R[2*R[2*a+b]+L[2*c+d]]));
   img.add(v);pairHist[v]=(pairHist[v]||0)+1;
 }
 const union=new Set();
 for(let k=0;k<4;k++)for(let n=0;n<256;n++){
   const t=truth(8,n);union.add(mask(bits.map(x=>t[x.filter((_,i)=>i!==k).reduce((a,b)=>2*a+b,0)])));
 }
 const sorted=s=>[...s].sort((a,b)=>a-b),image=sorted(img),trivial=sorted(union),intersection=image.filter(x=>union.has(x));
 // Coefficient by direct subcube parity in truth table, degree by binary word weight.
 function coeffs(m){const v=truth(16,m);return bits.map((s,i)=>v.reduce((p,b,j)=>bits[j].every((z,k)=>!z||s[k])?p^b:p,0));}
 function hist(arr){const h=[0,0,0,0,0];for(const m of arr){const c=coeffs(m);h[Math.max(0,...c.flatMap((v,i)=>v?[bits[i].reduce((a,b)=>a+b)]:[]))]++;}return h;}
 const image_degrees=hist(image),intersection_degrees=hist(intersection);
 const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const checks={image:same(image,target.image),union:same(trivial,target.trivial),intersection:same(intersection,target.intersection),image_degrees:same(image_degrees,target.image_degrees),intersection_degrees:same(intersection_degrees,target.intersection_degrees),fixture_image:same(image,fixture.image_masks),fixture_intersection:same(intersection,fixture.intersection_masks),fixture_hist:same(image_degrees,Object.values(fixture.image_degree_counts))&&same(intersection_degrees,Object.values(fixture.intersection_degree_counts)),inclusion_exclusion:trivial.length===4*256-6*16+4*4-2,all_pairs:Object.values(pairHist).reduce((a,b)=>a+b,0)===256,witness:mask(bits.map(([a,b,c,d])=>pairTables[1][2*pairTables[1][2*a+b]+pairTables[0][2*c+d]]))===65520&&same(coeffs(65520).flatMap((v,i)=>v?[i]:[]),[4,8,12])&&union.has(65520)};
 return {checks,all_pass:Object.values(checks).every(Boolean),image_size:image.length,union_size:trivial.length,intersection_size:intersection.length,image_degrees,intersection_degrees,affine:intersection_degrees[0]+intersection_degrees[1],nonlinear:intersection_degrees.slice(2).reduce((a,b)=>a+b,0),witness_anf:coeffs(65520).flatMap((v,i)=>v?[i]:[]),image,intersection,trivial};
}
if(require.main===module){const fs=require('fs');console.log(JSON.stringify(audit(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));}
