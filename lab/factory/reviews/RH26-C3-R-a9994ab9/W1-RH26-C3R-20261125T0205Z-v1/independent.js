// Independent review: direct BigInt multiplication, exact fractions, no original algorithm imported.
const assert=require('node:assert/strict');
function v(n,p){let k=0;while(n%p===0n){n/=p;k++}return k}
function run(){
const rows=[];let grid=0,small=0;
for(const [name,h] of [['zero',i=>0],['constant',i=>1],['linear',i=>i],['quadratic',i=>i*i]])for(const alt of [false,true]){
const cases=[];
for(const x of [64,256,1024,4096,16384]){
 let d=0,best=null,minima=[],cap=Math.min(x,512);
 for(let m=1;m<=cap;m++){d+=(alt&&m%2===0?-1:1)*h(m);const n=BigInt(x+Math.abs(d)),den=BigInt(m);grid++;
 let cmp=best===null?-1n:n*best[1]-best[0]*den;
 if(cmp<0n){best=[n,den];minima=[m]}else if(cmp===0n)minima.push(m);
 }
 let [a,b]=best;let c=a,e=b;while(e){[c,e]=[e,c%e]}cases.push({x,minima,cost:[Number(a/c),Number(b/c)],cap,cap_minimizer:minima.includes(cap)});
}
rows.push({pattern:name,alternating:alt,cases});
for(const p of [2n,3n,5n])for(let m=1;m<=5;m++){
 let a=1n,b=1n,denA=1n,denB=1n,stepSum=0,delta=0;
 for(let i=1;i<=m;i++){const q=p**BigInt(h(i));let [u,w]=alt&&i%2===0?[p*q,p]:[p,p*q];a*=u;b*=w;denA*=u/p;denB*=w/p;stepSum+=h(i);delta+=(alt&&i%2===0?-1:1)*h(i)}
 const J=v(a*b,p),G=Math.min(v(a,p),v(b,p)),N=4+Math.max(v(a,p),v(b,p));
 assert.equal(J,2*m+stepSum);assert.equal(N-G,4+Math.abs(delta));
 assert.equal(v(denA*denB,p),J-2*m);assert.equal(Math.min(v(denA,p),v(denB,p)),G-m);assert.equal(4+Math.max(v(denA,p),v(denB,p)),N-m);small++;
}
}
return {grid,small,rows};
}
if(typeof module!=='undefined'&&require.main===module)console.log(JSON.stringify(run(),null,2));