function check(){
let count=0,nonzero=0,lifts=0,additions=0,structured=0,random=0,crt=0;
let seed=2633;const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
const assert=(b)=>{if(!b)throw Error("failed")};
for(const n of [2,3,4,5,8,9,25]){
const p=[2,3,5].find(p=>n%p===0),r=Math.round(Math.log(n)/Math.log(p)),V=Array.from({length:n*n},(_,i)=>i);
const add=(u,v)=>((Math.floor(u/n)+Math.floor(v/n))%n)*n+(u%n+v%n)%n;
const neg=u=>((n-Math.floor(u/n))%n)*n+(n-u%n)%n;
const sum=(A,B)=>new Set([...A].flatMap(a=>[...B].map(b=>add(a,b))));
const span=(a,b)=>{let A=new Set([0]),B=new Set([0]);let x=0,y=0;for(let i=0;i<n;i++){A.add(x);B.add(y);x=add(x,a);y=add(y,b)}return sum(A,B)};
function test(L,M,f,expected){
 const K=new Set(V.filter(v=>f(v)===0));
 const H=sum(new Set([...L].filter(v=>K.has(v))),new Set([...M].filter(v=>K.has(v))));
 const N=new Set([...sum(L,M)].filter(v=>K.has(v)));
 const canon=v=>Math.min(...[...H].map(h=>add(v,h)));
 const imageL=new Set([...L].map(f)),imageM=new Set([...M].map(f));
 const I=[...imageL].filter(w=>imageM.has(w));
 const J=new Set([...L].filter(v=>M.has(v)).map(f));
 const map=new Map();
 for(const l of L)for(const m of M)if(f(l)===f(m)){let w=f(l),z=canon(add(l,neg(m)));assert(N.has(add(l,neg(m))));if(map.has(w))assert(map.get(w)===z);else map.set(w,z);lifts++;}
 assert(map.size===I.length);assert(I.every(w=>(map.get(w)===0)===J.has(w)));
 const rhs=new Set([...N].map(canon));assert(rhs.size===new Set(map.values()).size&&[...map.values()].every(z=>rhs.has(z)));
 for(const w of I)for(const z of I){assert(map.get((w+z)%n)===canon(add(map.get(w),map.get(z))));additions++}
 assert(I.length/J.size===rhs.size);if(expected!==undefined)assert(rhs.size===expected);count++;if(rhs.size>1)nonzero++;
}
for(let a=0;a<=r;a++)for(let b=0;b<=r;b++){test(new Set(V.filter(v=>(Math.floor(v/n)-v%n)%p**a===0)),new Set(V.filter(v=>(v%n)%p**b===0)),v=>Math.floor(v/n),p**Math.min(a,b));structured++}
if(n<=9)for(let i=0;i<20;i++){const L=span(rnd(n*n),rnd(n*n)),M=span(rnd(n*n),rnd(n*n));for(const f of [v=>Math.floor(v/n),v=>(Math.floor(v/n)+v%n)%n]){test(L,M,f);random++}}
}
for(const n of [6,36]){let I=new Set(),J=new Set();for(let x=0;x<n;x++)for(let y=0;y<n;y++){if((x-y)%2===0&&y%3===0)I.add(x);J.add((3*x+2*y)%n)}assert(I.size===n&&J.size===n);crt++}
return {count,structured,random,nonzero,lifts,additions,crt};
}
console.log(JSON.stringify(check(),null,2));
