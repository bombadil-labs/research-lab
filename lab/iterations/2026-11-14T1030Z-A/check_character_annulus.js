// Source-specific SU(2) annulus/4D cube-bulge geometry diagnostic. No Lean or selected-history simulation.
function pos(p,axis){const q=[...p];q[axis]++;return q;}

function faceKey(axes,p){return axes.join(",")+"@"+p.join(",");}

function parseFace(key){const [a,p]=key.split("@");return [a.split(",").map(Number),p.split(",").map(Number)];}

function edgeKey(axis,p){return axis+"@"+p.join(",");}

function buildCylinder(L,bulges){const S=new Map();
  function put(axes,p,c){let k=faceKey(axes,p),v=(S.get(k)||0)+c;if(v===0)S.delete(k);else S.set(k,v);}
  for(let x=0;x<L;x++){const p=[x,0,0,0];put([0,1],p,1);put([0,1],[x,0,1,0],-1);put([0,2],[x,1,0,0],1);put([0,2],p,-1);}
  for(const x of bulges){const p=[x,0,0,0];put([1,3],pos(p,0),1);put([1,3],p,-1);put([0,3],pos(p,1),-1);put([0,3],p,1);put([0,1],pos(p,3),1);put([0,1],p,-1);}
  return S;
}

function orientedBoundary(S){const E=new Map();function add(k,c){let n=(E.get(k)||0)+c;if(n===0)E.delete(k);else E.set(k,n);}
  for(const [f,c] of S){const [[i,j],p]=parseFace(f);add(edgeKey(i,p),c);add(edgeKey(j,pos(p,i)),c);add(edgeKey(i,pos(p,j)),-c);add(edgeKey(j,p),-c);}
  return [...E.entries()].sort((a,b)=>a[0].localeCompare(b[0]));
}

function topology(S){const V=new Set(),E=new Map(),faces=[...S.keys()];
  for(const f of faces){const [[i,j],p]=parseFace(f);for(const [a,q] of [[i,p],[j,pos(p,i)],[i,pos(p,j)],[j,p]]){V.add(q.join(","));V.add(pos(q,a).join(","));const e=edgeKey(a,q);if(!E.has(e))E.set(e,new Set());E.get(e).add(f);}}
  const adj=new Map(faces.map(f=>[f,new Set()]));
  for(const touched of E.values())for(const f of touched)for(const g of touched){if(f!==g)adj.get(f).add(g);}
  const visited=new Set();let components=0;for(const f of faces){if(visited.has(f))continue;components++;const stack=[f];visited.add(f);while(stack.length){for(const g of adj.get(stack.pop()))if(!visited.has(g)){visited.add(g);stack.push(g);}}}
  return{V:V.size,E:E.size,F:S.size,chi:V.size-E.size+S.size,components,manifold:[...E.values()].every(s=>s.size===1||s.size===2),boundaryEdges:[...E.values()].filter(s=>s.size===1).length};
}

function besselI(n,x){let t=Math.pow(x/2,n);for(let i=2;i<=n;i++)t/=i;let sum=t;for(let k=1;k<300;k++){t*=x*x/(4*k*(n+k));sum+=t;if(t<sum*1e-15)break;}return sum;}

function uBeta(b){return besselI(2,b)/besselI(1,b);}

function runChecks(){
  const geometry=[],samples=[1,4,8,12,16,20,24,32,48].map(beta=>{const u=uBeta(beta);return{beta,u,root_factor:u**8*(1+u**4)};});
  for(const L of [2,4,6,8,10]){const base=buildCylinder(L,[]),ref=JSON.stringify(orientedBoundary(base)),k=L/2,seen=new Set();const hist={};for(let mask=0;mask<2**k;mask++){const chosen=[];for(let i=0;i<k;i++)if((mask>>i)&1)chosen.push(2*i);const S=buildCylinder(L,chosen),stats=topology(S),signature=[...S.keys()].sort().join("|");
      if(seen.has(signature)||stats.chi!==0||stats.components!==1||!stats.manifold||stats.boundaryEdges!==8||stats.F!==4*L+4*chosen.length||ref!==JSON.stringify(orientedBoundary(S)))throw Error("failed "+JSON.stringify({L,chosen,stats}));
      seen.add(signature);hist[stats.F]=(hist[stats.F]||0)+1;}
    geometry.push({L,independentBulges:k,enumerated:seen.size,areaHistogram:hist,orientableCylinderBoundaryEdges:8,chi:0});
  }
  const num=(15n**8n)*(16n**4n+15n**4n),den=16n**12n;if(num<=den)throw Error("rational 15/16 threshold fails");
  let lo=0,hi=1;for(let i=0;i<100;i++){const mid=(lo+hi)/2;(mid**8*(1+mid**4)>1?hi=mid:lo=mid);}
  const rootU=(lo+hi)/2;lo=1;hi=100;for(let i=0;i<100;i++){let mid=(lo+hi)/2;(uBeta(mid)>=rootU?hi=mid:lo=mid);}
  return{geometry,rationalSufficientU:"15/16",rationalStrictCheck:{numerator:num.toString(),denominator:den.toString(),difference:(num-den).toString()},numericRootU:rootU,numericBetaThreshold:(lo+hi)/2,characters:samples};
}

console.log(JSON.stringify(runChecks(),null,2));
