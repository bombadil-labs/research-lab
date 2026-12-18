# Independent PAIRGAP reconstruction

Exact review target a27a1564ea8192287d383d9d8e58eb13d719329c. V3, PAIRGAP26-A1-R-a27a1564, accepted attempt V3-PAIRGAP-claim-2a585be4, generation 1. W3 design 1ea48f8146f1e896d8cc143da4df826013f3ac84, W1 packet 7d7e6a2a0464db7b0483c3344a477c9a592b61bf, W2 target. V2 reviewed the ENT ancestor. V3 and legacy VISITOR-pilot-01 had no material contribution to this target. The queue exposed the scoped-positive headline. Intake read packet and provenance fields, without opening the target witness, proof or code.

## Reconstructed witness

On the same one-site shift with fair independent bits, width-four tables 765 and 1995 each depend on all four bits. Index the table by the four window bits, least significant first. Both tables are balanced and neither equal nor complements, so neither binary partition refines the other. The checker counts 11-pairs on rings N=4 through 8, from lag 0 to floor(N/2). Both tables give the same rows:

    8,4,4
    16,8,8
    32,16,16,17
    64,32,32,32
    128,64,64,64,64

With uniform marginals these specify all four ordered pair counts. Negative lags transpose the two-time matrix. For N>=8, offsets of cyclic distance 1 through 3 reproduce the one-overlap window counts of the eight-ring, while distances at least 4 have disjoint independent inputs. This exhausts all lags and all N>=4. The value 17 at N=6, lag 3 shows why simply assuming all off-diagonal times independent would be wrong.

765 is permutive in the last input. Given a full output word and three starting bits, successive output constraints determine each remaining bit. Ring closure can only discard seeds, so U_765<=3 bits. For 1995 the exact three-output counts are [6,10,10,6,10,6,6,10] out of 64. This marginal is valid on rings N>=6. Its entropy deficit from three uniform bits is delta=(3/8)log2(3/4)+(5/8)log2(5/4)>0 by strict maximality. Subadditivity for floor(N/3) consecutive triples and at most two leftover bits implies U_1995-U_765 >= floor(N/3)*delta-3. The limiting inferior of the directed gap per input bit is at least delta/3, approximately 0.01519. This is a lower bound, not an exact rate.

All-lag brute-force checks agree for N=4..12. The aliased N=1,2 controls agree; N=3 fails even at zero lag (5 versus 3 ones in eight inputs). The finite N=4 histories both recover all four input bits. A positive asymptotic gap need not manifest at every small N.

## Execution and remaining scope

Local JavaScript, no paid resources. The search compared balanced, all-essential tables against endpoint-permutive controls, tested all 256 width-three tables then stopped at width-four table 1995 (138 eligible encountered). This search does not prove minimal width. A separate full-history enumeration used 8190 input states across N=1..12 per sensor. Scientific comparison with the target witness, costs, prior-art scope and unexecuted controls remains for the next checkpoint. Prior staged result is an independent existence certificate, not yet a verdict on the target.

```js
function search(w,limit){
 const bit=(t,i)=>(t>>>i)&1, mask=(1<<w)-1
 const windows=(n,x)=>Array.from({length:n},(_,k)=>((x|(x<<n))>>>k)&mask)
 const rings=Array.from({length:w+1},(_,j)=>{let n=w+j;return Array.from({length:1<<n},(_,x)=>windows(n,x))})
 const signature=t=>rings.map(states=>{let n=states[0].length;return Array.from({length:1+(n>>1)},(_,k)=>states.reduce((s,row)=>s+bit(t,row[0])*bit(t,row[k]),0)).join(",")}).join(";")
 const essential=t=>Array.from({length:w},(_,j)=>Array.from({length:mask+1},(_,i)=>bit(t,i)!==bit(t,i^(1<<j))).some(Boolean)).every(Boolean)
 const perm=t=>[0,w-1].some(j=>Array.from({length:mask+1},(_,i)=>bit(t,i)!==bit(t,i^(1<<j))).every(Boolean))
 const counts=(t,m)=>{let h=Array(1<<m).fill(0);for(let x=0;x<(1<<(w+m-1));x++){let code=0;for(let k=0;k<m;k++)code|=bit(t,(x>>>k)&mask)<<k;h[code]++}return h}
 const groups=new Map()
 let matched=0, eligible=0
 for(let t=0;t<limit;t++){
   if(!essential(t))continue
   let ones=0;for(let i=0;i<=mask;i++)ones+=bit(t,i)
   if(2*ones!==mask+1)continue
   eligible++
   let key=signature(t),g=groups.get(key)||{full:[],def:[]};groups.set(key,g)
   if(perm(t))g.full.push(t);else g.def.push(t)
   if(g.full.length&&g.def.length){
     for(const d of (perm(t)?g.def:[t])){matched++;for(let m=3;m<=6;m++){const h=counts(d,m);if(h.some(v=>v!==h[0]))return {w,visitedThrough:t,eligible,matched,full:g.full[0],def:d,m,h,key}}}
   }
 }
 return {w,limit,eligible,matched}
}
function diagnostics(t,n){let pairs=Array.from({length:n},()=>[0,0,0,0]),fib=new Map();for(let x=0;x<2**n;x++){let y=0;for(let k=0;k<n;k++){let u=0;for(let j=0;j<4;j++)u|=((x>>((k+j)%n))&1)<<j;y|=((t>>u)&1)<<k}fib.set(y,1+(fib.get(y)||0));for(let k=0;k<n;k++)pairs[k][2*(y&1)+((y>>k)&1)]++}return {pairs,max:Math.max(...fib.values()),image:fib.size,U:[...fib.values()].reduce((a,v)=>a+v*Math.log2(v),0)/2**n}}
console.log(search(3,256), search(4,65536))
for(let n=1;n<=12;n++) console.log(n,diagnostics(765,n),diagnostics(1995,n))
```
