function verify(c){
 const q=v=>{let n=v,d=1;while(!Number.isInteger(n)){n*=2;d*=2;if(d>1024)throw Error("not dyadic");}return `${n}/${d}`};
 const rows=[],fixed=[],first={},counts={joint:0,real_only:0,horizontal_only:0,neither:0,split:0,combined_without_split:0,valid:0,valid_fail:0};
 for(const d of [.25,.5,1])for(const k of [64,128,256,512,1024]){
 const A=k/d**2;
 for(const f of [.125,.25,.5,1])for(const b of [16,24,32,40]){
 const x=f*d,R2=9+b*A,quadratic=A*x*x/4-8,linear=A*x/4-2,combined=(-4-A*x*x/2)-(4+2*x-A*x*x),hs=-2-(6+(9-R2)/(4*A));
 const scale=A>=512/d**2,distance=x>=d/4,contour=R2>=9+32*A,split=quadratic>=0&&linear>=0,real=combined>=0,horizontal=hs>=0,valid=scale&&distance&&contour;
 const category=real?(horizontal?"joint":"real_only"):(horizontal?"horizontal_only":"neither");
 const row={d:q(d),k,x_over_d:q(f),x:q(x),b,A,R2,scale,distance,contour,quadratic_slack:q(quadratic),linear_slack:q(linear),combined_slack:q(combined),horizontal_slack:q(hs),split,real,horizontal,valid,category};
 rows.push(row);counts[category]++;if(split)counts.split++;if(real&&!split){counts.combined_without_split++;first.combined_without_split??=row;}if(valid){counts.valid++;if(!(real&&horizontal&&split))counts.valid_fail++;}first[category]??=row;
 }
 const x=d/4,R=9+32*512/d**2,co=9+32*A,h=-2-(6+(9-R)/(4*A)),hc=-2-(6+(9-co)/(4*A)),real=(-4-A*x*x/2)-(4+2*x-A*x*x);
 fixed.push({d:q(d),k,x:q(x),A,fixed_R2:R,coscaled_R2:co,fixed_horizontal_slack:q(h),coscaled_horizontal_slack:q(hc),fixed_horizontal_pass:h>=0,real_combined_slack:q(real)});
 }
 let comparisons=0;const diffs=[];
 function cmp(a,b,p){if(a!==null&&typeof a==="object"){if(b===null||typeof b!=="object"){diffs.push([p,a,b]);return;}if(Object.keys(a).length!==Object.keys(b).length)diffs.push([p,"key count",Object.keys(a).length,Object.keys(b).length]);for(const k of Object.keys(a))cmp(a[k],b[k],p+"/"+k);}else{comparisons++;if(a!==b)diffs.push([p,a,b]);}}
 cmp(rows,c.rows,"rows");cmp(fixed,c.fixed,"fixed");cmp(first,c.first,"first");cmp(counts,c.counts,"counts");
 return {rows:rows.length,fixed:fixed.length,scalar_comparisons:comparisons,counts,first,fixed_controls:fixed,differences:diffs};
}
const fs=require('fs');const c=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const out=verify(c);console.log(JSON.stringify(out,null,2));if(out.differences.length)process.exitCode=1;
