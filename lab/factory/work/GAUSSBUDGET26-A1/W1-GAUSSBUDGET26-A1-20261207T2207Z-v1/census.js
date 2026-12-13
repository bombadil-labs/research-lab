
function census(){
 const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 const q=(n,d=1)=>{const g=gcd(n,d);return (n/g)+"/"+(d/g)};
 const rows=[], fixed=[];
 const counts={joint:0,real_only:0,horizontal_only:0,neither:0,split:0,combined_without_split:0,valid:0,valid_fail:0},first={};
 for(const m of [4,2,1])for(const k of [64,128,256,512,1024])for(const j of [1,2,4,8])for(const b of [16,24,32,40]){
  const A=k*m*m,R2=9+b*A,Q=k*j*j-2048,L=k*m*j-64,C=k*j*j*m-1024*m-32*j,H=b-32;
  const scale=k>=512,distance=j>=2,contour=b>=32,split=Q>=0&&L>=0,real=C>=0,horizontal=H>=0,valid=scale&&distance&&contour;
  const cat=real?(horizontal?"joint":"real_only"):(horizontal?"horizontal_only":"neither");
  const row={d:q(1,m),k,x_over_d:q(j,8),x:q(j,8*m),b,A,R2,scale,distance,contour,quadratic_slack:q(Q,256),linear_slack:q(L,32),combined_slack:q(C,128*m),horizontal_slack:q(H,4),split,real,horizontal,valid,category:cat};
  rows.push(row);counts[cat]++;if(split)counts.split++;if(real&&!split)counts.combined_without_split++;if(valid){counts.valid++;if(!real||!horizontal||!split)counts.valid_fail++}
  if(!(cat in first))first[cat]=row;if(real&&!split&&!first.combined_without_split)first.combined_without_split=row;
 }
 for(const m of [4,2,1])for(const k of [64,128,256,512,1024]){
  const A=k*m*m,R2=9+32*512*m*m;
  fixed.push({d:q(1,m),k,x:q(1,4*m),A,fixed_R2:R2,coscaled_R2:9+32*A,fixed_horizontal_slack:q(4096-8*k,k),coscaled_horizontal_slack:"0/1",fixed_horizontal_pass:k<=512,real_combined_slack:q(k*4*m-1024*m-64,128*m)});
 }
 return {schema:"GAUSSBUDGET26-census-v1",order:"numeric lexicographic (d,k,x/d,b), exact rational n/d",counts,first,rows,fixed};
}

console.log(JSON.stringify(census(),null,2));
