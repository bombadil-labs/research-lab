// Independently written W2; truth table index convention from frozen BK26-CA.
function census(){
 const bit=(n,i)=>(n>>>i)&1, pop=n=>{let c=0;for(;n;n&=n-1)c++;return c;};
 const anf=m=>{let a=Array.from({length:16},(_,i)=>bit(m,i));for(let k=1;k<16;k<<=1)for(let i=0;i<16;i++)if(i&k)a[i]^=a[i^k];return a;};
 const degree=a=>a.reduce((d,v,i)=>v?Math.max(d,pop(i)):d,0);
 const map=new Map();for(let R=0;R<16;R++)for(let L=0;L<16;L++){let m=0;for(let x=0;x<16;x++){const u=bit(R,x>>2),v=bit(L,x&3);m|=bit(R,2*u+v)<<x;}if(!map.has(m))map.set(m,[]);map.get(m).push([L,R]);}
 const irrelevance=m=>{let out=[];for(let k=1;k<16;k<<=1){let equal=true;for(let i=0;i<16;i++)if(!(i&k)&&bit(m,i)!==bit(m,i|k)){equal=false;break;}if(equal)out.push(k);}return out;};
 const trivial=[];for(let m=0;m<65536;m++)if(irrelevance(m).length)trivial.push(m);
 const image=[...map.keys()].sort((a,b)=>a-b), intersection=image.filter(m=>irrelevance(m).length),hist=arr=>{let h=[0,0,0,0,0];for(let m of arr)h[degree(anf(m))]++;return h;};
 let checks=0;const check=(v,msg)=>{if(!v)throw Error(msg);checks++;};
 for(let m of image){let a=anf(m);for(let x=0;x<16;x++){let v=0;for(let i=0;i<16;i++)if((i&x)===i)v^=a[i];check(v===bit(m,x),"ANF evaluation");}for(let i=0;i<16;i++){let v=0;for(let j=0;j<16;j++)if((j&i)===j)v^=bit(m,j);check(v===a[i],"direct subset parity");}}
 const ie=4*256-6*16+4*4-2;check(trivial.length===ie,"inclusion exclusion");
 check(map.get(65520)?.some(([L,R])=>L===0&&R===1),"NOR witness");
 check(degree(anf(65520))===2&&irrelevance(65520).join()==="1,2","witness degree and irrelevant axes");
 check(degree(anf(0))===0&&degree(anf(65535))===0,"constant controls");
 for(let k=1;k<16;k<<=1){let m=0;for(let x=0;x<16;x++)if(x&k)m|=1<<x;check(degree(anf(m))===1&&irrelevance(m).length===3,"projection control");}
 return {image,intersection,trivial,component_pair_count:[...map.values()].reduce((a,b)=>a+b.length,0),image_degrees:hist(image),intersection_degrees:hist(intersection),image_size:image.length,trivial_size:trivial.length,intersection_size:intersection.length,affine:hist(intersection).slice(0,2).reduce((a,b)=>a+b),nonlinear:hist(intersection).slice(2).reduce((a,b)=>a+b),witness:{L:0,R:1,mask:65520,anf_indices:anf(65520).flatMap((v,i)=>v?[i]:[]),irrelevant_bit_masks:irrelevance(65520)},checks,ie};
}
console.log(JSON.stringify(census(),null,2));
