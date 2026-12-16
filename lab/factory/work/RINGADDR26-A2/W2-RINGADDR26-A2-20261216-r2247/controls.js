function controls(){
const deg=x=>31-Math.clz32(x);
function rawmul(a,b){let c=0;while(b){if(b&1)c^=a;a<<=1;b>>>=1}return c}
function mod(a,m){while(a&&deg(a)>=deg(m))a^=m<<(deg(a)-deg(m));return a}
function fp(f,k){let a=1;while(k--)a=rawmul(a,f);return a}
function val(a,f,e){if(!a)return e;let j=0;while(j<e&&mod(a,f)===0){let b=0;while(a){let k=deg(a)-deg(f);b^=1<<k;a^=f<<k}a=b;j++}return j}
function pow2(l){let n=1;while(n<l)n*=2;return n}
function unitThreshold(f,e,p){const m=fp(f,e),mul=(x,y)=>mod(rawmul(x,y),m);let j=0;
 for(let l=1;l<=e;l++){const ml=fp(f,l),zs=new Map();let z=1,A=0;do{zs.set(z,A++);z=mod(z<<1,ml)}while(z!==1);
 let v=1,L=0;do{v=mod(rawmul(v,p),ml);L++}while(!zs.has(v));
 if(L%2){let P=1,Z=1;for(let t=0;t<L;t++)P=mul(P,p);for(let t=0;t<zs.get(v);t++)Z=mul(Z,2);j=Math.max(j,Math.min(l,val(P^Z,f,e)+l-pow2(l)))}
 }return j
}
function direct(f,e,p,q){const m=fp(f,e),n=deg(m),B=1<<n,M=(B-1)*n,mul=(x,y)=>mod(rawmul(x,y),m),basis=Array.from({length:n},(_,i)=>1<<i),rows=new Map();
 const add=(x,k)=>x?1n<<BigInt((x-1)*n+k):0n;
 function eq(x,a,b,k,rhs){let row=add(mul(x,a),k);for(let i=0;i<n;i++)if((mul(b,basis[i])>>k)&1)row^=add(x,i);if(rhs)row^=1n<<BigInt(M);
 while(row){let v=row&(-row);if(v===(1n<<BigInt(M)))return false;if(rows.has(v))row^=rows.get(v);else{rows.set(v,row);break}}return true}
 for(let x=1;x<B;x++)for(let k=0;k<n;k++)if(!eq(x,2,2,k,0)||!eq(x,p,p,k,(mul(q,x)>>k)&1))return false;return true
}
let totals={units:0,powerNilpotent:0,zero:0,otherNilpotent:0,comparisons:0,mismatches:[]},examples=[];
for(const [f,e] of [[3,1],[3,2],[3,4],[7,1],[7,2],[11,1],[11,2]]){
 const B=1<<deg(fp(f,e));
 for(let p=0;p<B;p++){let a=val(p,f,e),pred=a===0?unitThreshold(f,e,p):a===e?e:pow2(a)===a?a:null;
 let actual=e;for(let j=0;j<=e;j++){const q=mod(fp(f,j),fp(f,e));const ok=direct(f,e,p,q);totals.comparisons++;if(ok){actual=j;break}}
 if(a===0)totals.units++;else if(a===e)totals.zero++;else if(pred!==null)totals.powerNilpotent++;else totals.otherNilpotent++;
 if(pred!==null&&pred!==actual)totals.mismatches.push({f,e,p,a,pred,actual});
 if((f===3&&e===4&&[1,14,3,fp(3,3)].includes(p))||(f===7&&e===2&&p===3))examples.push({f,e,p,a,pred,actual});
 }
}
return {totals,examples}
}
console.log(JSON.stringify(controls(),null,2));
