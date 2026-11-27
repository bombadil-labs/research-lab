function reconstruct(expected) {
 const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
 class Q {constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);this.n=n/g;this.d=d/g} add(b){return new Q(this.n*b.d+b.n*this.d,this.d*b.d)} mul(b){return new Q(this.n*b.n,this.d*b.d)} div(b){return new Q(this.n*b.d,this.d*b.n)} sub(b){return this.add(new Q(-b.n,b.d))} abs(){return new Q(this.n<0n?-this.n:this.n,this.d)} eq(b){return this.n===b.n&&this.d===b.d} lt(b){return this.n*b.d<b.n*this.d} str(){return `${this.n}/${this.d}`}}
 const q=(n,d=1)=>new Q(n,d),zero=q(0),one=q(1),sum=xs=>xs.reduce((a,b)=>a.add(b),zero),product=xs=>xs.reduce((a,b)=>a.mul(b),one),tv=(x,y)=>sum(x.map((v,i)=>v.sub(y[i]).abs())).div(q(2)),serialize=x=>JSON.stringify(x),axes=[0,1,2],rs=[[zero,zero,zero],[q(1,2),q(1,3),q(1,4)]];
 let checks=0,fail=[],rows=[],kindCounts={};const assert=(kind,ok,context)=>{checks++;kindCounts[kind]=(kindCounts[kind]||0)+1;if(!ok)fail.push({kind,context})}; 
 function encode(h){let cnt=[0,0,0,0,0,0];for(const [a,b] of h)cnt[2*a+(b===1?1:0)]++;return cnt}
 function summary(h){let c=encode(h);return [axes.map(a=>c[2*a]+c[2*a+1]),axes.map(a=>c[2*a+1]-c[2*a])]}
 for(let N=1;N<=3;N++)for(let e=0;e<=2;e++){
 const eta=q(e,2),K=(a,b)=>one.sub(eta).div(q(3)).add(a===b?eta:zero),axisLaw=a=>axes.map(b=>K(a,b));
 for(let ri=0;ri<2;ri++){
 let r=rs[ri],emit=(a,b)=>one.add(r[a].mul(q(b))).div(q(2)),jointLaw=a=>axisLaw(a).flatMap((p,b)=>[-1,1].map(s=>p.mul(emit(b,s))));
 let groups=new Map(),byHistory=new Map(),norm=zero;
 for(let i=0;i<6**N;i++){let h=[],v=i;for(let t=0;t<N;t++){let digit=v%6;v=Math.floor(v/6);h.push([Math.floor(digit/2),digit%2?1:-1])}
 let A=q(1,3);for(let t=1;t<N;t++)A=A.mul(K(h[t-1][0],h[t][0]));if(A.eq(zero))continue;
 let P=A.mul(product(h.map(([a,b])=>emit(a,b)))),c=encode(h),L=product(c.flatMap((n,j)=>Array.from({length:n},()=>emit(Math.floor(j/2),j%2?1:-1))));
 assert("factorization",P.eq(A.mul(L)),{N,e,ri,h});norm=norm.add(P);
 let k=serialize(c),item={h,A,P,last:h[N-1][0]};if(!groups.has(k))groups.set(k,[]);groups.get(k).push(item);byHistory.set(serialize(h),item);
 }
 assert("normalization",norm.eq(one),{N,e,ri});let collisions=0,aug=0,maxLast=0,worst=zero;
 for(const items of groups.values()){
 let aSum=sum(items.map(x=>x.A)),pSum=sum(items.map(x=>x.P));const laws=new Set(),augmented=new Map(),term=[...new Set(items.map(x=>x.last))].sort(),m=term.length;maxLast=Math.max(maxLast,m);
 for(const x of items){assert("recovery",x.P.div(pSum).eq(x.A.div(aSum)),{N,e,ri,h:x.h});let j=jointLaw(x.last),k=serialize(j.map(y=>y.str()));laws.add(k);if(augmented.has(x.last)&&augmented.get(x.last)!==k)aug++;augmented.set(x.last,k);}
 if(laws.size>1)collisions++;
 let aL=term.map(axisLaw),jL=term.map(jointLaw),ac=axes.map(i=>sum(aL.map(x=>x[i])).div(q(m))),jc=Array.from({length:6},(_,i)=>sum(jL.map(x=>x[i])).div(q(m))),radius=eta.mul(q(m-1,m));
 assert("centers_normalized",sum(ac).eq(one)&&sum(jc).eq(one),{N,e,ri});
 for(let i=0;i<m;i++){assert("center_radius",tv(aL[i],ac).eq(radius)&&tv(jL[i],jc).eq(radius),{N,e,ri,i});assert("next_normalized",sum(aL[i]).eq(one)&&sum(jL[i]).eq(one),{N,e,ri,i});for(let j=i+1;j<m;j++)assert("pair_TV",tv(aL[i],aL[j]).eq(eta)&&tv(jL[i],jL[j]).eq(eta),{N,e,ri,i,j});}
 if(worst.lt(radius))worst=radius;
 }
 let ex=expected.rows.find(x=>x.N===N&&x.eta===`${e}/2`&&x.rIndex===ri);let row={N,eta:`${e}/2`,rIndex:ri,supportedHistories:byHistory.size,fibers:groups.size,maxLast,collisions,augmentedCollisions:aug,total:norm.str(),worstRadius:worst.str()};
 for(const key of ["supportedHistories","fibers","maxLast","collisions","augmentedCollisions"])assert("row_field",row[key]===ex[key],{key,row,expected:ex[key]});
 assert("row_normalization",norm.eq(q(ex.totalNumerator,ex.totalDenominator)),row);assert("row_radius",worst.eq(q(...ex.worstRadius)),row);
 if(ex.maxWitness){let w=ex.maxWitness,items=w.historyExamples.map(h=>byHistory.get(serialize(h)));assert("witness_supported",items.every(Boolean),row);assert("witness_summary",items.every(x=>serialize(summary(x.h))===serialize(w.summary)),row);assert("witness_last",serialize(items.map(x=>x.last))===serialize(w.lastAxes),row);let fiber=groups.get(serialize(encode(items[0].h))),term=[...new Set(fiber.map(x=>x.last))].sort();assert("witness_fiber",serialize(term)===serialize(w.lastAxes),row);let center=w.centerNumerators.map(n=>q(n,w.centerDenominator));assert("witness_center",sum(center).eq(one)&&term.every(a=>tv(axisLaw(a),center).eq(worst)),row)}else assert("no_witness_zero",worst.eq(zero),row);
 if(ex.ratio){let a=byHistory.get(serialize([0,0,1].map(a=>[a,1]))),b=byHistory.get(serialize([0,1,0].map(a=>[a,1])));assert("unequal_ratio",a.P.div(b.P).eq(q(4))&&a.P.eq(q(ex.ratio[0],ex.totalDenominator))&&b.P.eq(q(ex.ratio[1],ex.totalDenominator)),row)}
 if(ex.explicit){let x=ex.explicit,a=byHistory.get(serialize(x.a)),b=byHistory.get(serialize(x.b));assert("explicit_witness",serialize(summary(a.h))===serialize(summary(b.h))&&tv(axisLaw(a.last),axisLaw(b.last)).eq(q(1,2))&&[a,b].every((v,i)=>axisLaw(v.last).every((z,j)=>z.eq(q(x.axisNumerators[i][j],x.denominator)))),row)}
 rows.push(row);
 }
 }
 assert("target_check_count",Object.values(expected.counts).reduce((a,b)=>a+b,0)===expected.checkCount&&expected.failures.length===0,{});
 return {schema:"bk26-cont-independent-review-v1",arithmetic:"reduced BigInt rationals; six-adic history enumeration, plus/minus histogram fibers; target rows and recorded witnesses compared",checks,kindCounts,failures:fail,rows};
}
const fs=require('fs'); console.log(JSON.stringify(reconstruct(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));
