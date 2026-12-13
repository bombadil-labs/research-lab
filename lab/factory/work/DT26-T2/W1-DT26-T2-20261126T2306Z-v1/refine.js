function run(){
 const check=(b,m)=>{if(!b)throw Error(m)};
 const result=[];
 for(const r of [30,204]){
 const N=64,X=Array.from({length:N},(_,i)=>i),bits=x=>x.toString(2).padStart(6,"0").split("").map(Number),num=a=>parseInt(a.join(""),2);
 const start=Date.now();
 const D=X.map(x=>{const b=bits(x);return num(b.map((v,i)=>v^b[(i+1)%6]))});
 const E=X.map(x=>{const b=bits(x);return num(b.map((v,i)=>(r>>(4*b[(i+5)%6]+2*v+b[(i+1)%6]))&1))});
 const pre=X.map(()=>[]); X.forEach(x=>pre[E[x]].push(x));const U=pre.map(a=>a.length===1?a[0]:-1);
 function blocks(keys){const map=new Map();return keys.map((k,i)=>{if(!map.has(k))map.set(k,i);return map.get(k)})}
 const P0=blocks(D),DG=blocks(X.map(x=>`${D[x]}:${U[x]>=0}`));
 const Ps=[P0],split=[];
 let actionReads=0;
 while(true){const p=Ps.at(-1);const q=blocks(X.map(x=>{actionReads+=2;return `${p[x]}:${p[E[x]]}:${U[x]<0?-1:p[U[x]]}`}));if(q.every((v,i)=>v===p[i]))break;
 check(Ps.length<=N,"termination");let round=Ps.length;for(const x of X)for(let y=x+1;y<N;y++)if(p[x]===p[y]&&q[x]!==q[y])split.push({x,y,round});Ps.push(q)}
 const P=Ps.at(-1),constructionMs=Date.now()-start;
 const validStart=Date.now();
 // Separate bitwise implementation with bit i counted from right, left neighbor at i+1.
 const E2=X.map(x=>{let v=0;for(let i=0;i<6;i++){let l=(x>>((i+1)%6))&1,c=(x>>i)&1,b=(x>>((i+5)%6))&1;v|=(r===30?(l^(c|b)):c)<<i}return v});
 const U2=X.map(y=>{const a=X.filter(x=>E2[x]===y);return a.length===1?a[0]:-1});
 const D2=X.map(x=>x^(((x<<1)&63)|(x>>5)));
 check(X.every(x=>E[x]===E2[x]&&U[x]===U2[x]&&D[x]===D2[x]),"independent transition check");
 function evalWord(x,w){for(let i=0;i<w.length;i++){x=(w[i]==="E"?E2:U2)[x];if(x<0)return `undefined:${i+1}`}return `D:${D2[x]}`}
 function words(k){if(k===0)return[""];return words(k-1).flatMap(w=>["E","U"].map(a=>w+a))}
 for(const row of split){let found=false;for(let k=0;k<=row.round&&!found;k++)for(const w of words(k)){const a=evalWord(row.x,w),b=evalWord(row.y,w);if(a!==b){row.word=w;row.answers=[a,b];check(k===row.round,"shortest length disagrees with round");found=true;break}}check(found,"missing witness")}
 let stablePairs=0;const quot=[];
 for(const x of X){if(P[x]===x)quot.push({block:x,D:D[x],E:P[E[x]],U:U[x]<0?-1:P[U[x]]});for(let y=x+1;y<N;y++)if(P[x]===P[y]){stablePairs++;check(D2[x]===D2[y],"stable D");check(P[E2[x]]===P[E2[y]],"stable E");check((U2[x]<0&&U2[y]<0)||(U2[x]>=0&&U2[y]>=0&&P[U2[x]]===P[U2[y]]),"stable U")}}
 const safe=X.filter(x=>{let y=63^x;return U[x]>=0&&U[y]>=0&&D[U[x]]===D[U[y]]});const ss=new Set(safe);const safeTransitions=safe.map(x=>({x,E:E[x],U:U[x],E_in_safe:ss.has(E[x]),U_in_safe:ss.has(U[x])}));
 const size=p=>new Set(p).size;
 const candidate=(p)=>{const bad={E:[],U:[]};for(const x of X)for(let y=x+1;y<N;y++)if(p[x]===p[y])for(const [letter,a] of [["E",E2],["U",U2]]){const v=a[x]<0?-1:p[a[x]],w=a[y]<0?-1:p[a[y]];if(v!==w)bad[letter].push({x,y,kind:v<0||w<0?"domain":"successor",answers:[v,w]})}return {labels:size(p),bits:Math.ceil(Math.log2(size(p))),bad}};
 const candidates={D:candidate(P0),DG:candidate(DG),stable:candidate(P),full:candidate(X)};
 check(candidates.stable.bad.E.length===0&&candidates.stable.bad.U.length===0&&candidates.full.bad.E.length===0&&candidates.full.bad.U.length===0,"quotient");
 if(r===204)check(size(P)===32&&split.length===0&&safe.length===64&&safeTransitions.every(t=>t.E_in_safe&&t.U_in_safe),"identity");
 result.push({rule:r,n:6,E,D,U,pre,partitions:Ps,counts:Ps.map(size),splits:split,stablePairs,quotient:quot,safeTransitions,candidates,constructionMs,validationMs:Date.now()-validStart,actionReads,transitionConstruction:384,predecessorInsertions:64,quotientRows:quot.length,readModel:"encode via 64-entry state->block table, then one row lookup per action and one D lookup per observation; no encoding speedup claimed"});
 }
 return result;
}
console.log(JSON.stringify(run(), null, 2));
