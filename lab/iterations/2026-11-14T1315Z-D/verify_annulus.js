// Independent exact SU(2) fundamental-link Schur and finite Q8 annulus verification.
// The script is self-contained and replayable under Node.js; no external dependencies.
// NOT a History.Selected simulation or a source Lean proof.
function runVerifier(){
  const add=(p,a)=>{let q=p.slice();q[a]++;return q;};
  const enc=(i,j,p)=>`${i},${j}@${p.join(",")}`;
  const parse=k=>{const [axes,p]=k.split("@");return {ax:axes.split(",").map(Number),p:p.split(",").map(Number)};};
  function facesOf(L,bulges){
    const F=new Map();
    function put(i,j,p,s){let k=enc(i,j,p),v=(F.get(k)||0)+s;if(v)F.set(k,v);else F.delete(k);}
    for(let x=0;x<L;x++){let p=[x,0,0,0];put(0,1,p,+1);put(0,1,[x,0,1,0],-1);put(0,2,[x,1,0,0],+1);put(0,2,p,-1);}
    for(let x of bulges){let p=[x,0,0,0];put(0,1,p,-1);put(1,3,add(p,0),+1);put(1,3,p,-1);put(0,3,add(p,1),-1);put(0,3,p,+1);put(0,1,add(p,3),+1);}
    if([...F.values()].some(v=>Math.abs(v)!==1))throw Error("face collision");
    return F;
  }
  function word(i,j,p){return [[i,p,+1],[j,add(p,i),+1],[i,add(p,j),-1],[j,p,-1]];}
  const invWord=w=>w.slice().reverse().map(([a,p,s])=>[a,p,-s]);
  function schur(F){
    const faceWords=[...F].map(([k,s])=>{let a=parse(k),w=word(...a.ax,a.p);return s===1?w:invWord(w);});
    const sum=new Map();
    for(const w of faceWords)for(const [a,p,s] of w){let key=`${a}@${p.join(",")}`,v=(sum.get(key)||0)+s;if(v)sum.set(key,v);else sum.delete(key);}
    const directed=[...sum].map(([k,s])=>{let [a,p]=k.split("@");return [Number(a),p.split(",").map(Number),-s]});
    if(directed.length!==8||directed.some(e=>Math.abs(e[2])!==1))throw Error("incorrect boundary");
    const node=p=>p.join(",");
    const from=e=>e[2]>0?node(e[1]):node(add(e[1],e[0]));
    const to=e=>e[2]>0?node(add(e[1],e[0])):node(e[1]);
    const out=new Map();for(const e of directed){if(out.has(from(e)))throw Error("pinched boundary");out.set(from(e),e);}
    const used=new Set(),loops=[];
    for(const first of directed){if(used.has(first))continue;let loop=[],e=first,start=from(first);while(true){if(used.has(e))throw Error("premature loop");used.add(e);loop.push(e);const nxt=to(e);if(nxt===start)break;e=out.get(nxt);if(!e)throw Error("open boundary");}loops.push(loop);}
    if(loops.length!==2||loops.some(w=>w.length!==4))throw Error("wrong loop boundaries");
    const W=faceWords.concat(loops);
    let len=W.reduce((s,w)=>s+w.length,0),P=Array.from({length:len},(_,i)=>i);
    const root=i=>{while(P[i]!==i){P[i]=P[P[i]];i=P[i];}return i;};
    const union=(a,b)=>{P[root(a)]=root(b);};
    const links=new Map();let off=0;
    for(const w of W){for(let k=0;k<w.length;k++){const [a,p,s]=w[k],key=`${a}@${p.join(",")}`;if(!links.has(key))links.set(key,[]);links.get(key).push([s,off+k,off+(k+1)%w.length]);}off+=w.length;}
    for(const [k,occ] of links){if(occ.length!==2||!occ.some(v=>v[0]===1)||!occ.some(v=>v[0]===-1))throw Error(`bad link orientation ${k}`);
      const plus=occ.find(v=>v[0]===1),minus=occ.find(v=>v[0]===-1);union(plus[1],minus[2]);union(plus[2],minus[1]);}
    const colorLoops=new Set(P.map((_,i)=>root(i))).size;
    return {F:F.size,E:links.size,colorLoops,boundaryWordLengths:loops.map(w=>w.length).sort((a,b)=>a-b),SchurPower:colorLoops-links.size+F.size-2};
  }
  const stats=[];
  for(const L of [2,4,6,8,10]){
    let hist={},seen=new Set();
    for(let mask=0;mask<(1<<(L/2));mask++){
      let b=[];for(let i=0;i<L/2;i++)if(mask&(1<<i))b.push(2*i);
      const F=facesOf(L,b),key=[...F].map(([k,s])=>`${k}:${s}`).sort().join("|");
      if(seen.has(key))throw Error("duplicate shape");seen.add(key);
      const r=schur(F);
      if(r.SchurPower!==-2||r.F!==4*L+4*b.length)throw Error(`bad SU2 contraction L=${L},b=${b}: ${JSON.stringify(r)}`);
      hist[r.F]=(hist[r.F]||0)+1;
    }
    stats.push({L,surfaces:seen.size,areaHistogram:hist,coeff:"u^F/4"});
  }
  const basis=[[[0,1],[1,1],[2,1],[3,1]],[[1,1],[0,-1],[3,1],[2,-1]],[[2,1],[3,-1],[0,-1],[1,1]],[[3,1],[2,1],[1,-1],[0,-1]]];
  const Q=Array.from({length:8},(_,i)=>[i<4?1:-1,i%4]);
  const mul=(x,y)=>{let [axis,sgn]=basis[x[1]][y[1]];return [x[0]*y[0]*sgn,axis]};
  const inv=x=>[x[0]*(x[1]===0?1:-1),x[1]];
  const chi=x=>x[1]===0?2*x[0]:0;
  const prod=xs=>xs.reduce((a,b)=>mul(a,b),[1,0]);
  let conv=0,integralSum=0,nonzero=0,negative=0;
  for(const A of Q)for(const B of Q){
    let lhs=0;for(const q of Q)lhs+=chi(mul(A,q))*chi(mul(inv(q),B));
    if(lhs!==4*chi(mul(A,B)))throw Error("Q8 Schur convolution");
    conv++;
  }
  for(let a=0;a<8;a++)for(let b=0;b<8;b++)for(let c=0;c<8;c++)for(let d=0;d<8;d++)for(let e=0;e<8;e++){
    const B=Q[a],t0=Q[b],t1=Q[c],t2=Q[d],t3=Q[e];
    const term=chi(B)*chi(prod([t0,t1,t2,t3]))*chi(t0)*chi(t1)*chi(t2)*chi(mul(t3,inv(B)));
    integralSum+=term;if(term!==0)nonzero++;if(term<0)negative++;
  }
  if(integralSum!==2048||negative!==0||nonzero!==32)throw Error("Q8 annulus coefficient");
  const num=(15n**8n)*(16n**4n+15n**4n),den=16n**12n;
  if(num<=den)throw Error("rational threshold");
  return {method:"exact SU(2) fundamental Haar ribbon indices + independent Q8 Schur group sum",sheets:stats,totalSheets:stats.reduce((s,x)=>s+x.surfaces,0),Q8:{schurPairs:conv,gaugeFixedAssignments:8**5,rawIntegral:`${integralSum}/${8**5}=1/16`,nonzero,negative,unnormalizedWeightedAnnulusCoefficient:"u^4/4"},rational:{u:"15/16",factorNumerator:num.toString(),factorDenominator:den.toString(),strictDifference:(num-den).toString()},claims:{coefficientFamily:"(1/4)[u^8(1+u^4)]^(L/2)",scope:"unnormalized fine-loop numerator only; no selected-law physical covariance"}};
}
console.log(JSON.stringify(runVerifier(),null,2));
