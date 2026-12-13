function census(){
 const w=[1,2,3,4],z=[[[5,0],[5,0],[5,0],[5,0]],[[5,0],[-5,0],[5,0],[-5,0]],[[5,0],[0,5],[-5,0],[0,-5]],[[5,0],[3,4],[0,-5],[-5,0]],[[5,0],[10,0],[0,-5],[-5,0]]], A=[0,1,2,3,4], B=[2,3,4,5,6,8], vals=[-2,-1,0,1,2];
 const signals=[];for(let a of vals)for(let b of vals)for(let c of vals)for(let d of vals)signals.push([a,b,c,d]);
 function obs(g,z){let P=0,S=0,X=0,Y=0;for(let j=0;j<4;j++){let v=w[j]*g[j];P+=Math.max(v,0);S+=v;X+=v*z[j][0];Y+=v*z[j][1]}return {P,S,X,Y}}
 function ok(o,a,b){let r=b*o.P-a*o.S;return r>=0&&4*(o.X*o.X+o.Y*o.Y)<=25*r*r}
 const profiles=z.map((z,i)=>{let os=signals.map(g=>obs(g,z)),rows=[];for(let a of A)for(let b of B){let pass=0,first=null;for(let j=0;j<signals.length;j++)if(ok(os[j],a,b))pass++;else if(first===null)first={g:signals[j],...os[j]};rows.push({a2:a,b2:b,pass,fail:625-pass,first_failure:first})}
 let rays=[];for(let M of [1,2,4,8])for(let j=0;j<4;j++)for(let sign of [-1,1]){let g=[0,0,0,0];g[j]=sign*M;let o=obs(g,z);rays.push({g,...o,pass_pairs:rows.filter(r=>ok(o,r.a2,r.b2)).map(r=>[r.a2,r.b2])})}
 let controls={};for(let [name,g] of Object.entries({zero:[0,0,0,0],positive:[1,1,1,1],negative:[-1,-1,-1,-1],mixed:[1,-1,1,-1],phase_aligned:[2,0,0,0],cancellation:[2,1,0,0]})){let o=obs(g,z);controls[name]={g,...o,pass_pairs:rows.filter(r=>ok(o,r.a2,r.b2)).map(r=>[r.a2,r.b2])}}
 let cancel=os.findIndex(o=>o.X===0&&o.Y===0&&(o.P!==0||o.S!==0));return {i,z5:z,rows,rays,controls,first_nontrivial_exact_cancellation:cancel<0?null:{g:signals[cancel],...os[cancel]},G_fail:os.filter(o=>o.S>o.P).length,valid_pairs:rows.filter(r=>r.fail===0).map(r=>[r.a2,r.b2]),min_b_by_a:A.map(a=>[a,rows.find(r=>r.a2===a&&r.fail===0)?.b2??null])}
 });return {scaling:"z5=5z; a2=2a,b2=2b; |Z|=sqrt(X^2+Y^2)/5",signals_per_profile:signals.length,total_comparisons:z.length*signals.length*A.length*B.length,profiles}
}
console.log(JSON.stringify(census(),null,2));
