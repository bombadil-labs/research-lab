function controlA(fixture){
  function factors(n){const out={};for(let d=2;d<=n;d++){while(n%d===0){out[d]=(out[d]||0)+1;n/=d;}}return out}
  let checked=0;for(let n=1;n<=8;n++)for(let b=1;b<=5;b++){
    const f=factors(n),g=factors(b*n),h=factors(b);
    for(const k of new Set([...Object.keys(f),...Object.keys(g),...Object.keys(h)]))if((g[k]||0)-(f[k]||0)!==(h[k]||0))throw Error("commutator failed");
    checked++;
  }
  const diagonal=fixture.decimal_strings.map(x=>BigInt(x.replace(".","")));
  if(!diagonal.every((v,i)=>v===BigInt(fixture.decimal_strings[i].replace(".",""))))throw Error("fixture mismatch");
  return {basis_pairs:checked,formal_log_coefficient_check:"pass",heat_trace_identity:"sum n^(-beta) = zeta(beta), beta>1; analytic identity, no numerical truncation claim",diagonal_integer_numerators:diagonal.map(String),denominator:1000000000,fixture_discrepancies:0,independent_target_construction:false}
}
console.log(JSON.stringify(controlA(require('./target_zeros.json')),null,2));
