// node verify.js <target CENSUS.json>
function verify(expected){
  const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
  const lcm=(a,b)=>a/gcd(a,b)*b;
  const abs=x=>x<0n?-x:x;
  const fmt=(n,d)=>{const g=gcd(n,d);return d/g===1n?String(n/g):`${n/g}/${d/g}`};
  const pair=s=>{const [n,d="1"]=s.split("/");return [BigInt(n),BigInt(d)]};
  const enc=(s,D)=>{let [n,d]=pair(s);if(D%d)throw Error("scale");return n*(D/d)};
  const anchor=["2087/4158,1","2087/4158,-1"];
  const extra=[[],["3/8,0","3/4,261/2","3/4,-261/2"],["1/3,130","1/3,-130","2/5,131","2/5,-131","3/4,130","3/4,-130"],["1/8,261/2","1/8,-261/2","3/8,132","3/8,-132"]];
  extra.push(extra.slice(1).flat());
  const rows=extra.map((xs,i)=>{
    const raw=[...new Set([...anchor,...xs])];let D=raw.flatMap(s=>s.split(",")).map(s=>pair(s)[1]).reduce(lcm,4n);
    let local=raw.filter(s=>{let [x,y]=s.split(",").map(v=>enc(v,D));return x>=D/4n&&x<=3n*D&&abs(y)<=131n*D});
    const n=BigInt(local.length);D=lcm(lcm(D,n),4n*(n+2n));
    const points=raw.map(s=>s.split(",").map(v=>enc(v,D)));
    const lp=local.map(s=>s.split(",").map(v=>enc(v,D)));
    const sorted=xs=>[...new Set(xs)].sort((a,b)=>a<b?-1:a>b?1:0);
    const H=sorted(lp.map(([x,y])=>abs(y))), X=sorted(lp.map(([x])=>x));
    const scan=(candidates,forbidden)=>{let trials=[];for(const c of candidates){let hits=forbidden.filter(x=>x===c).length;trials.push({candidate:fmt(c,D),hit:hits!==0});if(!hits)return [c,trials,trials.length*forbidden.length]}throw Error("no witness")};
    let [R,R_trials,R_comparisons]=scan(Array.from({length:Number(n)+1},(_,j)=>130n*D+BigInt(j)*(D/n)),H);
    let [a,a_trials,a_comparisons]=scan(Array.from({length:Number(n)+1},(_,j)=>D/4n+BigInt(j+1)*(D/(4n*(n+2n)))),X);
    const boundary=(r,b)=>raw.filter((_,j)=>{const [x,y]=points[j];return (x===b||x===3n*D)&&abs(y)<=r||abs(y)===r&&x>=b&&x<=3n*D});
    return {fixture:`S${i}`,all:raw,local,excluded:raw.filter(x=>!local.includes(x)),n:Number(n),heights:H.map(x=>fmt(x,D)),reals:X.map(x=>fmt(x,D)),R:fmt(R,D),a:fmt(a,D),R_trials,a_trials,R_comparisons,a_comparisons,anchorInside:points.slice(0,2).every(([x,y])=>x>a&&x<3n*D&&abs(y)<R),boundary:boundary(R,a),R_gt_anchor:R>D,R2_guard:R*R>=129n*129n*D*D,midpointBoundary:boundary(261n*D/2n,3n*D/8n),midpointForbiddenHeight:H.includes(261n*D/2n),midpointForbiddenReal:X.includes(3n*D/8n)};
  });
  const proxy=Array.from({length:9},(_,i)=>{const k=i+4,d=2n**BigInt(k);return {k,rho:fmt(3n*d/8n+1n,d),clearance:fmt(1n,d),abs_value:fmt(d,1n)}});
  let comparisons=0, mismatches=[];
  const compare=(a,b,path)=>{if(a!==null&&typeof a==="object"&&b!==null&&typeof b==="object"){const keys=[...new Set([...Object.keys(a),...Object.keys(b)])];for(const k of keys)compare(a[k],b[k],`${path}.${k}`)}else{comparisons++;if(a!==b)mismatches.push({path,a,b})}};
  compare(rows,expected.cases,"cases");compare(proxy,expected.proxy,"proxy");compare({theta:"1/2",d:1,A:"2079/4",R1:131,anchor:["2087/4158","1"]},Object.fromEntries(["theta","d","A","R1","anchor"].map(k=>[k,expected[k]])),"parameters");
  return {comparisons,mismatches,cases:rows,proxy,selected_valid:rows.filter(r=>r.anchorInside&&r.R_gt_anchor&&r.R2_guard&&!r.boundary.length).length,midpoint_failures:rows.filter(r=>r.midpointBoundary.length).length,coordinate_comparisons:rows.reduce((s,r)=>s+r.R_comparisons+r.a_comparisons,0)};
}
const expected=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'));const r=verify(expected);console.log(JSON.stringify(r,null,2));if(r.mismatches.length)process.exitCode=1;
