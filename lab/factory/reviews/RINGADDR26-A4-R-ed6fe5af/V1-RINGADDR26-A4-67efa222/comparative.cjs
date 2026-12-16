function audit(){
 const pow2=n=>{let x=1;while(x<n)x*=2;return x};
 const val=(x,e)=>x?31-Math.clz32(x&-x):e;
 const fixed=(x,e)=>x?e-pow2(e-val(x,e)):e;
 function feasible(e,a,j){
  for(let v=0;v<e;v++){
   let k=Math.ceil((e-v)/a),s=e-pow2(e-v);
   if(k%2&&Math.min(e,v+(k-1)*a+j)<Math.min(e,k*a+s))return false;
   let be=s,bo=-1;
   for(let d=1;d*a<=v;d++){
    let b=Math.min(e,d*a+e-pow2(e-v+d*a));
    if(d%2){if(Math.min(e,e-a+j)<b)return false;bo=Math.max(bo,b)}
    else be=Math.max(be,b);
   }
   if(bo>=0&&Math.min(e,v-a+j)<Math.min(be,bo))return false;
  }
  return true;
 }
 function direct(e,a,j){
  let n=1<<e,m=n-1,piv=new Map();
  const coord=(x,b)=>x&&b>=0&&b<e?1n<<BigInt((x-1)*e+b+1):0n;
  function add(row){
   while(row&~1n){
    let coeff=row&~1n,k=coeff&-coeff;
    if(!piv.has(k)){piv.set(k,row);return true}
    row^=piv.get(k);
   }
   return row===0n;
  }
  for(let x=0;x<n;x++)for(let b=0;b<e;b++){
   let y=(x<<a)&m,z=(x^(x<<1))&m,h=(x<<j)&m;
   if(!add(coord(z,b)^coord(x,b)^coord(x,b-1)))return false;
   if(!add(coord(y,b)^coord(x,b-a)^BigInt((h>>b)&1)))return false;
  }
  return true;
 }
 function localBound(e,a){
  let n=1<<e,mask=n-1,bound=0;
  for(let x=1;x<n;x++){
   let y=(x<<a)&mask;
   bound=Math.max(bound,Math.min(e,a+fixed(x,e),fixed(y,e))-val(x,e));
  }
  return bound;
 }
 let small=[],mismatches=[],boundaries=[];
 for(let e of [2,4,8,16])for(let a=1;a<e;a++){
  let threshold=Array.from({length:e+1},(_,j)=>j).find(j=>feasible(e,a,j)),one=localBound(e,a);
  boundaries.push({e,a,threshold,one});
  if(e<=8)for(let j=0;j<=e;j++){
   let expected=j>=threshold,actual=direct(e,a,j);
   small.push({e,a,j,expected,actual});
   if(actual!==expected)mismatches.push({e,a,j,expected,actual});
  }
 }
 const e=16,a=5,n=1<<e,m=n-1,p=x=>(x<<a)&m,z=x=>(x^(x<<1))&m;
 const D=x=>x&&Math.floor(val(x,e)/a)%2?x:0;
 let seen=new Uint8Array(n),orbits=0,witnessErrors=0;
 for(let x=0;x<n;x++){
  if(!seen[x]){orbits++;let y=x;do{seen[y]=1;y=z(y)}while(!seen[y]);if(y!==x)throw Error("orbit not closed");}
  if(D(z(x))!==z(D(x))||(D(p(x))^p(D(x)))!==p(x))witnessErrors++;
 }
 return {small_count:small.length,small_feasible:small.filter(x=>x.actual).length,mismatches,small,boundaries,first_deeper_gap:boundaries.find(x=>x.one<x.threshold),target:{e,a,orbits,witness_states:n,witnessErrors,negative:{x:1,three_step_y:1<<15,required:1<<14,allowed_ideal_exponent:15},p_zero:"q=0 required by D(0)=0"}};
}
console.log(JSON.stringify(audit(), null, 2));
