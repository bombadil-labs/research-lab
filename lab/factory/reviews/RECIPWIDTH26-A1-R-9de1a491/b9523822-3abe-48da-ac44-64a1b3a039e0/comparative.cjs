// Replay: node comparative.cjs [path to reconstruction.json]
const fs=require('fs');
function audit(old) {
 const words=n=>Array.from({length:2**n},(_,i)=>n?i.toString(2).padStart(n,"0"):"");
 const sgn=x=>Math.sign(x);
 function bound(g,n){
  let memo=new Map,stack=new Set,cycle=false;
  function dfs(u,s){let key=u+":"+s;if(stack.has(key)){cycle=true;return 0}if(memo.has(key))return memo.get(key);stack.add(key);let b=0;for(const bit of ["0","1"]){let v=u+bit;if(g(v)===s)b=Math.max(b,1+dfs(v.slice(1),-s))}stack.delete(key);memo.set(key,b);return b}
  let B=0;for(const u of words(n-1))for(const s of [-1,1])B=Math.max(B,dfs(u,s));return cycle?null:B
 }
 const out=[];
 for(const f of old.native){
  const {w,word}=f,N=2**w;
  const tab=new Map(Array.from({length:N},(_,j)=>[(word+word).slice(j,j+w),(-1)**j*(j+1)]));
  if(tab.size!==N)throw Error("not de Bruijn");
  const g=u=>sgn(tab.get(u.slice(0,w))+tab.get(u.slice(1)));
  const all=words(w+1),margin=Math.min(...all.map(u=>Math.abs(tab.get(u.slice(0,w))+tab.get(u.slice(1)))));
  const essential=fn=>Array.from({length:w+1},(_,i)=>i).filter(i=>all.some(u=>fn(u)!==fn(u.slice(0,i)+(u[i]==="0"?"1":"0")+u.slice(i+1)))).map(i=>i-1);
  const rows=[];
  for(const c of f.checks){const k=c.k,a=c.s,L=Math.min(-1,a-1),R=Math.max(w-1,a+k-1),n=R-L+1;
    const vals=u=>[parseInt(u.slice(a-1-L,a-1-L+k),2),parseInt(u.slice(a-L,a-L+k),2),g(u.slice(-1-L,w-L))];
    const allRows=words(n).map(u=>[u,...vals(u)]);
    if(c.localWords!==allRows.length)throw Error("row count");
    if(c.feasible){if(allRows.some(([u,i,j,s])=>s*(c.integerWitness[i]+c.integerWitness[j])<2))throw Error("prior witness invalid");if(a!==0||k!==w)throw Error("unexpected feasibility");rows.push({k,a,rows:allRows.length,feasible:true,verifiedMargin:Math.min(...allRows.map(([u,i,j,s])=>s*(c.integerWitness[i]+c.integerWitness[j])))})}
    else{let z=allRows.find(([u,i,j,s])=>i===0&&j===0&&s===1),m=allRows.find(([u,i,j,s])=>i===0&&j===0&&s===-1);if(!z||!m)throw Error("no two-row obstruction");let coeff=Array(2**k).fill(0);for(const e of c.certificate){let [i,j,s]=vals(e.word);if(i!==e.a||j!==e.b||s!==e.sg)throw Error("certificate row mismatch");coeff[i]+=s;coeff[j]+=s}if(coeff.some(Boolean)||c.certificate.length<1)throw Error("not a dual");rows.push({k,a,rows:allRows.length,feasible:false,contraryWords:[z[0],m[0]],sumCoefficient:0,priorCertificateVerified:true})}
  }
  let B=bound(g,w+1),ext=essential(g),fext=essential(u=>(u[1]==="1"?1:-1)*g(u));
  if(B!==f.B.B||margin!==f.nativeMargin||JSON.stringify(ext)!==JSON.stringify(f.essentialG)||B!==N+1)throw Error("prior mismatch");
  out.push({w,word,N,B,margin,maxAbs:Math.max(...tab.values(),...Array.from(tab.values(),x=>-x)),essentialG:ext,essentialF:fext,kMin:w,rows});
 }
 const event=u=>sgn((u.slice(0,2)==="11"?-1:3)+(u.slice(1)==="11"?-1:3));
 const controls=[{name:"constant",B:bound(()=>1,1),witnessWidth:2,margin:2},{name:"author 111 event",B:bound(event,3),witnessWidth:2,margin:Math.min(...words(3).map(u=>Math.abs((u.slice(0,2)==="11"?-1:3)+(u.slice(1)==="11"?-1:3))))},{name:"pure alternating target",B:bound(u=>u==="1"?1:-1,1),witnessWidth:null}];
 if(controls[0].B!==1||controls[1].B!==3||controls[2].B!==null)throw Error("control mismatch");
 return {families:out,controls,counts:{localWords:out.reduce((s,f)=>s+2*f.N,0),intervals:out.reduce((s,f)=>s+f.rows.length,0),constraintRows:out.flatMap(f=>f.rows).reduce((s,c)=>s+c.rows,0),infeasible:out.flatMap(f=>f.rows).filter(x=>!x.feasible).length,feasible:out.flatMap(f=>f.rows).filter(x=>x.feasible).length}}
}
console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(process.argv[2]||require('path').join(__dirname,'reconstruction.json'),'utf8')))),null,2));
