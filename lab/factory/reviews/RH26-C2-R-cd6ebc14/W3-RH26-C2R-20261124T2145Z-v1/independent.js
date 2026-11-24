// Independent C2 reviewer; run node independent.js /path/to/W2/grid.json
function audit(target) {
 const sin=Math.sin, cos=Math.cos, exp=Math.exp, pi=Math.PI;
 // Alternative expressions and streaming extrema, not W2's grid implementation.
 const f=[t=>cos(t),t=>cos(t)+0.5*cos(2*t)-Math.sqrt(3)/2*sin(2*t),
 t=>2*cos((1+Math.SQRT2)*t/2)*cos((1-Math.SQRT2)*t/2),
 t=>2*sin(.0005)*sin(t+.0005),t=>cos(t*.0001),t=>cos(t)-2,t=>0,
 t=>cos(t)+cos(3*t)/exp(t/8),t=>cos(t)-2*exp(t/8)];
 let checks=0,max_relative_error=0;
 const check=(a,b)=>{let d=Math.abs(a-b)/Math.max(1,Math.abs(a),Math.abs(b));max_relative_error=Math.max(d,max_relative_error);if(d>1e-10)throw Error('mismatch '+a+' '+b);checks++};
 const rows=f.map((fn,j)=>{
 let lo=Infinity,hi=-Infinity,n=0;
 let windows=[2,10,30,100].map(U=>({U,max_normalized:-Infinity,max_margin:-Infinity}));
 for(let i=0;i<=10000;i++){let t=i/50,v=fn(t);lo=Math.min(lo,v);hi=Math.max(hi,v);if(v>1e-12)n++;
 for(const w of windows) if(i>=50*w.U&&i<=75*w.U){w.max_normalized=Math.max(w.max_normalized,v);w.max_margin=Math.max(w.max_margin,v-exp(-t/8));}}
 const r=target.rows[j];check(lo,r.min);check(hi,r.max);check(n,r.positive);
 for(let k=0;k<4;k++){check(windows[k].max_normalized,r.windows[k].max_normalized);check(windows[k].max_margin,r.windows[k].max_margin);}
 return {name:r.name,lo,hi,n,windows};
 });
 // Test shorter 32-unit interval recurrence by analytical integration (not extrema from a grid).
 let moment_checks=0,min_second=Infinity,max_abs_first=0;
 const avg=(a,w)=> (sin(w*(a+32))-sin(w*a))/(32*w);
 for(let j=-500;j<=500;j++){let a=j*17.3;
 let m=avg(a,1)+avg(a,Math.SQRT2),q=1+.5*avg(a,2)+.5*avg(a,2*Math.SQRT2)+avg(a,Math.SQRT2-1)+avg(a,Math.SQRT2+1);
 if(Math.abs(m)>4/32||Math.abs(q-1)>8/32)throw Error('moment bound');
 min_second=Math.min(min_second,q);max_abs_first=Math.max(max_abs_first,Math.abs(m));moment_checks+=2;
 }
 return {signals:f.length,base_grid_evaluations:f.length*10001,comparisons:checks,max_relative_error,moment_checks,min_second,max_abs_first,rows};
}
if(typeof module!=='undefined'&&require.main===module) console.log(JSON.stringify(audit(JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'))),null,2));
