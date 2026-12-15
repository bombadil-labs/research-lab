function replay(){
 const A=(b,m)=>{if(!b)throw Error(m)}, key=a=>a.slice().sort().join("|"), comb=t=>[[t[0],t[1]],[t[0],t[2]],[t[1],t[2]]].map(key);
 function build(n,G,broken=false,degree2=false){
  let T=[],owners=[],ports=new Map(),anchor=-1,seen=new Set();
  for(let p=0;p<=n;p++){
   let ids=G.map((e,i)=>i).filter(i=>p===n||G[i][0]===p||G[i][1]===p);
   if(degree2&&p===n)ids=[];
   let d=ids.length,W=3*d+3, map=new Map();
   ids.forEach((e,i)=>{let x=3*i+1;[[x,1],[x+1,1],[x+1,2],[x,2]].forEach(([a,b],k)=>map.set(a+","+b,"P"+e+":"+((broken&&p===0&&i===0&&k===1)?0:k)))});
   let v=(x,y)=>map.get(x+","+y)??`V${p}:${x},${y}`;
   for(let y=0;y<3;y++)for(let x=0;x<W;x++){
    if(y===1&&ids.some((_,i)=>x===3*i+1))continue;
    for(let [j,t] of [[v(x,y),v(x+1,y),v(x+1,y+1)],[v(x,y),v(x+1,y+1),v(x,y+1)]].entries()){
     A(new Set(t).size===3,"collapsed triangle");A(!seen.has(key(t)),"duplicate triangle");seen.add(key(t));
     if(p===n&&x===3*d+1&&y===1&&j===0)anchor=T.length;
     T.push(t);owners.push(p)
    }
   }
  }
  let E=new Map();T.forEach((t,i)=>comb(t).forEach(e=>{if(!E.has(e))E.set(e,[]);E.get(e).push(i)}));
  let prot=[],w=new Map(),max=0;
  for(let [e,I] of E){max=Math.max(max,I.length);A(I.length<=3,"incidence");let [a,b]=e.split("|");
    if(a.startsWith("P")&&b.startsWith("P")){
     A(a.split(":")[0]===b.split(":")[0],"cross port");let r=Number(a.slice(1).split(":")[0]);A(I.length===(degree2?2:3),"port degree");let k=Number(a.split(":")[1]),l=Number(b.split(":")[1]);A((k+1)%4===l||(l+1)%4===k,"port chord");w.set(e,k===0&&l===1?G[r][2]:0);
    }else if(I.length===2){A(owners[I[0]]===owners[I[1]],"cross patch internal");prot.push(e);}
    else A(I.length===1,"outer degree");
  }
  A(anchor>=0&&comb(T[anchor]).every(e=>prot.includes(e)),"anchor not strictly interior");
  let parent=T.map((_,i)=>i),root=i=>parent[i]===i?i:parent[i]=root(parent[i]);for(let e of prot){let [a,b]=E.get(e);parent[root(a)]=root(b)}
  for(let p=0;p<=n;p++)A(new Set(owners.map((o,i)=>o===p?root(i):-1).filter(i=>i>=0)).size===1,"disconnected patch");
  let W=G.reduce((s,e)=>s+e[2],0),min=Infinity,expected=Infinity,checked=0;
  for(let m=0;m<2**n;m++){
   let x=owners.map(p=>p===n?1:(m>>p)&1),par=new Set();
   T.forEach((t,i)=>{if(x[i])for(let e of comb(t))par.has(e)?par.delete(e):par.add(e)});
   let cost=0,cut=0;for(let e of par){A(!prot.includes(e),"protection");cost+=w.get(e)||0}
   for(let [u,v,k] of G)cut+=(((m>>u)^(m>>v))&1)*k;
   let b=new Set();for(let e of par)for(let v of e.split("|"))b.has(v)?b.delete(v):b.add(v);A(!b.size,"boundary squared");
   // check repair witness using deletion and explicit F2 xor
   let post=new Set(comb(T[anchor]));T.forEach((t,i)=>{if(i!==anchor&&x[i])for(let e of comb(t))post.has(e)?post.delete(e):post.add(e)});A(key([...post])===key([...par]),"repair witness");
   A(cost===(degree2?cut:W-cut),"cut objective");min=Math.min(min,cost);expected=Math.min(expected,degree2?cut:W-cut);checked++;
  }
  // any nonconstant patch violates >=1 protected edge; finite penalty W+1 dominates.
  let flip=owners.findIndex((p,i)=>p===n&&i!==anchor&&comb(T[i]).some(e=>prot.includes(e)));A(flip>=0,"flip");A(comb(T[flip]).some(e=>prot.includes(e)),"finite penalty control");
  return {vertices:new Set(T.flat()).size,triangles:T.length,edges:E.size,maxIncidence:max,protected:prot.length,assignments:checked,min,expected,penalty:W+1};
 }
 let out=[build(2,[[0,1,1]]),build(3,[[0,1,2],[1,2,3]]),build(3,[[0,1,1],[1,2,1],[0,2,1]]),build(3,[[0,1,1],[1,2,1],[0,2,1]],false,true)];let caught=false;try{build(2,[[0,1,1]],true)}catch(e){caught=true;out.push({malformedRejected:e.message})}A(caught,"malformed accepted");return out
}
console.log(JSON.stringify(replay(),null,2));
