function independentCheck(data){
 const errors=[],cases=[],eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 let checks=0;function check(ok,where){checks++;if(!ok)errors.push(where)}
 for(const c of data.cases){
 const {n,rule}=c,tag=`${rule}/${n}`,m=2**n,S=Array.from({length:m},(_,i)=>i);
 const bits=x=>S.slice(0,n).map(i=>Math.floor(x/2**i)%2);
 const E=S.map(x=>{let a=bits(x);return a.reduce((s,v,i)=>s+2**i*(Math.floor(rule/2**(4*a[(i+n-1)%n]+2*v+a[(i+1)%n]))%2),0)});
 check(eq(E,c.E),tag+" E");
 const atom={Z:[1,0,1,a=>0],P:[2,n/2,2*n-1,a=>a.reduce((s,v)=>s+v,0)%2],N:[2,n/2,2*n-1,a=>a.reduce((s,v)=>s+v,0)],"B-1":[2,1,1,a=>a[n-1]],B0:[2,0,1,a=>a[0]],B1:[2,1,1,a=>a[1]],A:[5,1,3,a=>a[0]*a[1]],X:[5,1,3,a=>(a[0]+a[1])%2],W:[8,1,5,a=>a[n-1]+a[0]+a[1]]};
 let q=Object.keys(atom).map(id=>({id,L:atom[id][0],r:atom[id][1],w:atom[id][2],eval:atom[id][3]}));
 let ids=Object.keys(atom).filter(x=>x!=="Z").sort();
 for(let i=0;i<ids.length;i++)for(let j=i+1;j<ids.length;j++){let a=atom[ids[i]],b=atom[ids[j]];q.push({id:ids[i]+"+"+ids[j],L:a[0]+b[0]+1,r:Math.max(a[1],b[1]),w:a[2]+b[2]+1,eval:x=>[a[3](x),b[3](x)]})}
 q.sort((a,b)=>a.L-b.L||a.r-b.r||a.w-b.w||(a.id<b.id?-1:a.id>b.id?1:0));
 check(q.length===37&&eq(q.map(x=>x.id),c.audit.rows.map(x=>x.id)),tag+" grammar");
 const A=new Map(),canon=new Map();
 for(let a of q){let vals=S.map(x=>a.eval(bits(x))),v=vals.map(JSON.stringify.bind(JSON)),next=E.map(x=>v[x]),sig=v.map(k=>v.indexOf(k)),key=JSON.stringify(sig),labels=new Set(v).size;
 let bad=null; for(let x=0;x<m&&!bad;x++)for(let y=x+1;y<m;y++)if(v[x]===v[y]&&next[x]!==next[y]){bad=[x,y];break}
 let map=bad?null:[...new Set(v)].map(k=>[JSON.parse(k),JSON.parse(next[v.indexOf(k)])]),stratum=bad?null:v.every((k,x)=>k===next[x])?"invariant":new Set(next).size===1?"constant-successor":"dynamic";
 if(!canon.has(key))canon.set(key,a.id);
 const info=!bad&&labels>1&&labels<m;
 let actual={id:a.id,L:a.L,r:a.r,w:a.w,closed:!bad,witness:bad,labels,signature:sig,canonical:canon.get(key),map,stratum,informative:info};
 let given=c.audit.rows.find(z=>z.id===a.id);
 for(let k of Object.keys(actual))check(eq(actual[k],given?.[k]),`${tag} ${a.id} ${k}`);
 A.set(a.id,{...actual,v,next});
 }
 let arows=[...A.values()],best=arows.find(x=>x.informative)?.id??null,mins=Object.fromEntries(["invariant","constant-successor","dynamic"].map(k=>[k,arows.find(x=>x.informative&&x.stratum===k)?.id??null]));
 check(best===c.audit.best&&eq(mins,c.audit.min)&&new Set(arows.filter(x=>x.informative).map(x=>x.canonical)).size===c.audit.distinctInformative,tag+" census summary");
 const T=S.filter(x=>x%4!==3),training=q.filter(x=>!x.id.includes("+")&&x.id!=="Z").slice(0,6),bank=[];
 for(let a of training){const z=A.get(a.id);let w=null;for(let y of T){for(let x of T){if(x>=y)break;if(z.v[x]===z.v[y]&&z.next[x]!==z.next[y]){w=[x,y];break}}if(w)break}if(w&&!bank.some(z=>eq(z,w)))bank.push(w);const given=c.guide.training.find(z=>z.id===a.id);check(eq(given?.witness,w),tag+" training "+a.id)}
 check(eq(bank,c.guide.bank),tag+" bank");
 for(let arm of [c.baseline,c.guide]){
 let seen=new Set(),last=arm.grammarCost+arm.trainingCost;
 check(eq(arm.rows.map(x=>x.id),q.slice(0,arm.rows.length).map(x=>x.id)),tag+" search order");
 for(let row of arm.rows){let z=A.get(row.id);check(z.closed===row.closed&&z.informative===row.informative,tag+" search verdict "+row.id);check(row.at===last+row.work&&row.at<=4000,tag+" work prefix "+row.id);last=row.at;if(row.witness){let [x,y]=row.witness;check(z.v[x]===z.v[y]&&z.next[x]!==z.next[y],tag+" sound search witness "+row.id)}
 if(row.bank_reject)check(arm.guided&&bank.some(w=>eq(w,row.witness)),tag+" bank membership "+row.id);
 const unique=z.informative&&!seen.has(z.canonical);check(row.unique===unique,tag+" unique "+row.id);if(z.informative)seen.add(z.canonical)}
 check(arm.total===4000&&Object.values(arm.counters).reduce((s,x)=>s+x,0)===arm.total&&seen.size===arm.distinct,tag+" counter total");
 for(let cp of arm.checkpoints){const rr=arm.rows.filter(x=>x.at<=cp.budget);check(cp.classified===rr.length&&cp.distinct===rr.filter(x=>x.unique).length&&cp.best===(rr.find(x=>x.informative)?.id??null),tag+" prefix "+cp.budget)}
 }
 const density=(a,i)=>{let x=a[(i+n)%n],y=a[(i+1+n)%n];return [0,x,x+y,(x+y)%2,x*y,y-x]},current=(a,i)=>{let x=a[(i+n)%n],y=a[(i+1+n)%n];return [0,x,x*y,x*(1-y),(1-x)*y,x-y,-y*(1-x)]};
 let D=S.map(x=>Array.from({length:n},(_,i)=>density(bits(x),i))),J=S.map(x=>Array.from({length:n},(_,i)=>current(bits(x),i)));
 const sum=(x,k)=>D[x].reduce((s,a)=>s+a[k],0),range=v=>[Math.min(...v),Math.max(...v)];
 let conserved=[],local=[],anti=[],two=[];
 for(let k=0;k<6;k++){let failure=null;for(let x of S){let a=sum(x,k),b=sum(E[x],k);if(a!==b&&!failure)failure={x,a,b}}check(eq(c.other.conservation[k],{k,failure,range:range(S.map(x=>sum(x,k)))}),tag+" charge "+k);if(!failure)conserved.push(k);
 for(let j=0;j<7;j++){let failure=null;for(let x of S)for(let i=0;i<n;i++){let lhs=D[E[x]][i][k]-D[x][i][k],rhs=J[x][(i+n-1)%n][j]-J[x][i][j];if(lhs!==rhs&&!failure)failure={x,i,lhs,rhs}}check(eq(c.other.continuity[k*7+j],{k,j,failure}),tag+" continuity "+k+"/"+j);if(!failure)local.push([k,j])}}
 let phase=x=>{let a=bits(x),M=a.reduce((s,v)=>s+v,0);return [0,M,2*M-n,a.reduce((s,v,i)=>s+(-1)**i*v,0),a.reduce((s,v,i)=>s+(-1)**i*v*a[(i+1)%n],0)]};
 let P=S.map(phase);for(let k=0;k<5;k++){let antiFail=null,twoFail=null,inv=null;for(let x of S){let a=P[x][k],b=P[E[x]][k],d=P[E[E[x]]][k];if(b!==-a&&!antiFail)antiFail={x,a,b};if(d!==a&&!twoFail)twoFail={x,a,c:d};if(b!==a&&!inv)inv={x,a,b}}check(eq(c.other.phase[k],{k,anti:antiFail,two:twoFail,inv,range:range(S.map(x=>P[x][k]))}),tag+" phase "+k);if(!antiFail)anti.push(k);if(!twoFail)two.push(k)}
 cases.push({rule,n,best,mins,distinct:c.audit.distinctInformative,baseline:c.baseline.rows.length,guide:c.guide.rows.length,baselineDistinct:c.baseline.distinct,guideDistinct:c.guide.distinct,bankRejects:c.guide.rows.filter(x=>x.bank_reject).length,conserved,local,anti,two});
 }
 return {checks,errors,cases,scope:"Independent grammar/full census, training witnesses, reported search certificate/prefix/total consistency, conservation and phase checks; not a new cost-ledger replay or expanded experiment."};
}
if(typeof module !== 'undefined') module.exports=independentCheck;
if(typeof require !== 'undefined' && require.main===module) console.log(JSON.stringify(independentCheck(JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'))),null,2));
