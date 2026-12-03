function reconstruct(){
 const D=[0,1,2], mod=n=>(n%3+3)%3, mat=f=>D.map(x=>D.map(y=>f(x,y)));
 // A sum of roots is represented by counting residues in Z[C3], then
 // quotienting by 1+z+z^2=0 only at the final comparison.
 const count=xs=>D.map(r=>xs.filter(k=>mod(k)===r).length);
 const pair=xs=>{const [c0,c1,c2]=count(xs);return [c0-c2,c1-c2]};
 const root=k=>pair([k]), eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 return [1,2,0].map(a=>{
 const q=x=>mod(a*x*x),p=(x,y)=>mod(q(mod(x+y))-q(x)-q(y)),m=(x,y)=>mod(-p(x,y)),b=(x,y)=>m(x,y)+q(y);
 const Q=D.map(x=>root(q(x))),polar=mat((x,y)=>root(p(x,y))),normChecks=D.map(x=>mod(q(x)-q(x))===0),negChecks=D.map(x=>q(mod(-x))===q(x)),polarAddChecks=D.flatMap(x=>D.flatMap(u=>D.map(y=>p(mod(x+u),y)===mod(p(x,y)+p(u,y)))));
 const radical=D.filter(y=>D.every(x=>p(x,y)===0)), nondeg=eq(radical,[0]), isUQuad=[...normChecks,...negChecks,...polarAddChecks].every(Boolean);
 const gsum=pair(D.map(q)),gsumAbsSquared=pair(D.flatMap(x=>D.map(y=>q(x)-q(y))));
 const M=mat((x,y)=>root(m(x,y))), T=mat((x,y)=>pair(x===y?[q(x)]:[])), R=mat((x,y)=>pair(mod(x+y)===0?[0]:[])),MT=mat((x,y)=>root(b(x,y)));
 const M2=mat((x,y)=>pair(D.map(k=>m(x,k)+m(k,y)))),starM=mat((x,y)=>pair(D.map(k=>-m(k,x)+m(k,y)))),MT3=mat((x,y)=>pair(D.flatMap(k=>D.map(l=>b(x,k)+b(k,l)+b(l,y)))));
 const rhsM2=mat((x,y)=>pair(mod(x+y)===0?[0,0,0]:[])),rhsStar=mat((x,y)=>pair(x===y?[0,0,0]:[])),rhsMT3=mat((x,y)=>pair(mod(x+y)===0?D.flatMap(k=>[q(k),q(k),q(k)]):[]));
 return {a,Q,polar,normChecks,negChecks,polarAddChecks,radical,isUQuad,nondeg,gsum,gsumAbsSquared,M,T,R,MT,M2,starM,MT3,rhsM2,rhsStar,rhsMT3,checks:{S2:eq(M2,rhsM2),norm:eq(starM,rhsStar),ST3:eq(MT3,rhsMT3),gaussAbsEquivalence:nondeg===eq(gsumAbsSquared,[3,0])},basisColumns:D.map(y=>({label:y,M:D.map(x=>M[x][y]),M2:D.map(x=>M2[x][y])}))};
 });
}
console.log(JSON.stringify(reconstruct(),null,2));
