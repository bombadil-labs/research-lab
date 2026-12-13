function validate(){
  const bit=(r,a,b,c)=>(r>>(4*a+2*b+c))&1;
  const bits=(x,n)=>Array.from({length:n},(_,i)=>(x>>(n-1-i))&1);
  const next=(r,x)=>{let y=0;for(let i=0;i<5;i++){let l=(x>>((i+1)%5))&1,c=(x>>i)&1,u=(x>>((i+4)%5))&1;y|=bit(r,l,c,u)<<i}return y};
  let masks=[],witnesses={},nulls=[],affines=[],mismatch=[];
  for(let r=0;r<256;r++){let mask=0;let k=bit(r,0,0,0),co=[bit(r,1,0,0)^k,bit(r,0,1,0)^k,bit(r,0,0,1)^k];
    if(Array.from({length:8},(_,x)=>{let [a,b,c]=bits(x,3);return bit(r,a,b,c)===(k^(a&co[0])^(b&co[1])^(c&co[2]))}).every(Boolean))affines.push(r);
    for(let x=0;x<32;x++){let [a,b,c,d,e]=bits(x,5),l=bit(r,a,b,c),m=bit(r,b,c,d),u=bit(r,c,d,e);
      let g=bit(r,b^l,c^m,d^u)^m^bit(r,l,m,u)^k;
      const y=next(r,x),z=next(r,y),h=next(r,x^y),ring=((y^z^h^(k?31:0))>>2)&1;
      if(g!==ring)mismatch.push([r,x,g,ring]); if(g){mask=(mask|(1<<x))>>>0;if(!(r in witnesses))witnesses[r]={neighborhood:[a,b,c,d,e],index:x,defect:g,ring};}
    }masks.push(mask.toString(16).padStart(8,"0"));if(mask===0)nulls.push(r);
  }
  const field=Array.from({length:70},(_,i)=>Array.from({length:11},(_,j)=>Number((7*i+11*j+i*j)%13<6)));
  const ctr=[];
  for(const radius of [-1,1,2,3]){
    const n=radius<0?1:2**(2*radius+1);
    const train=Array(n).fill(0),ones=Array(n).fill(0),test=[];
    for(let i=0;i<69;i++)for(let j=0;j<11;j++){
      let code=0;for(let q=0;q<2*radius+1;q++)code+=field[i][(j+q-radius+11)%11]*2**q;
      const y=field[i+1][j];if(Math.floor(i/32)%2===0){train[code]++;ones[code]+=y}else test.push([code,y])
    }
    const prob=train.map((v,k)=>(ones[k]+.5)/(v+1));
    const score=test.reduce((s,[k,y])=>s-Math.log2(y?prob[k]:1-prob[k]),0)/test.length;
    const codes=field.slice(0,-1).map(row=>row.map((_,j)=>radius<0?0:row.map((_,k)=>k).slice(0,2*radius+1).reduce((v,q)=>v|(row[(j+q-radius+11)%11]<<q),0)));
    const grouped=(arr)=>Array.from({length:n},(_,k)=>arr.reduce((s,[code,y])=>s+(code===k?y:0),0));
    const split=[[],[]];codes.forEach((row,i)=>row.forEach((k,j)=>split[Math.floor(i/32)%2].push([k,field[i+1][j]])));
    const count=grouped(split[0].map(([k,y])=>[k,1])),one=grouped(split[0]),testCount=grouped(split[1].map(([k,y])=>[k,1])),testOne=grouped(split[1]);
    const score2=count.reduce((s,v,k)=>{let p=(one[k]+.5)/(v+1);return s-testOne[k]*Math.log2(p)-(testCount[k]-testOne[k])*Math.log2(1-p)},0)/split[1].length;
    ctr.push({radius,bins:radius<0?0:n,scalar:score,grouped:score2,abs_error:Math.abs(score-score2),test_cells:test.length,train_counts:train,train_ones:ones,test_counts:testCount,test_ones:testOne,exact_bin_counts:JSON.stringify(train)===JSON.stringify(count)&&JSON.stringify(ones)===JSON.stringify(one)&&test.length===testCount.reduce((a,b)=>a+b,0)});
  }
  const testCells=Array.from({length:511},(_,i)=>i).filter(i=>Math.floor(i/32)%2===1).length*512,sourceCells=256*512;
  const marginal=ctr[0].scalar; const accounting=ctr.slice(1).map(c=>{let penalty=8*c.bins/1000,gross=(marginal-c.scalar)*sourceCells/1000,net=gross-penalty,corrected=(marginal-c.scalar)*testCells/1000-penalty;return {radius:c.radius,penalty,gross,net,corrected,residual:Math.abs(net-gross+penalty),correction_residual:Math.abs((net-corrected)-(marginal-c.scalar)*(sourceCells-testCells)/1000)}});
  const sparse=Array.from({length:16},(_,t)=>Array.from({length:16},(_,x)=>Number(t===2&&x===7)));
  const shifted=sparse.map((row,t)=>row.map((_,j)=>row[(j-Math.floor(t/2)+16)%16]));
  const pooled=Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>shifted.slice(i*8,i*8+8).reduce((a,row)=>a^row.slice(j*8,j*8+8).reduce((b,c)=>b^c,0),0)));
  return {G1:{cases:8192,null_rules:nulls,affine_rules:affines,nonaffine_null:nulls.filter(r=>!affines.includes(r)),mismatches:mismatch,truth_masks:masks,nonzero_witnesses:witnesses},G2_controls:{scorer:ctr,accounting_control:accounting,actual_test_cells:testCells,historical_multiplier:sourceCells,frame_control:{initial:[2,7],expected_shifted:[2,8],observed:shifted[2].indexOf(1),pooled,pass:shifted[2][8]===1&&JSON.stringify(pooled)==="[[0,1],[0,0]]"},note:"Deterministic fixture only; grouped array aggregation and scalar per-cell scoring in ECMAScript. Accounting control applies the two frozen multipliers to fixture scores as arithmetic check, not a seed-specific result."}};
}
console.log(JSON.stringify(validate(),null,2));
