// Frozen HP26-L1 controls, exact small integer arithmetic.
const transpose = A => A[0].map((_,i)=>A.map(row=>row[i]));
const mul = (A,B) => A.map(row=>transpose(B).map(col=>row.reduce((s,x,k)=>s+x*col[k],0)));
const W=[[1,0],[0,-1]], e1=[[1],[0]], e2=[[0],[1]];
const A=[[1,0],[0,2]], J1=[[1,0],[0,1],[0,0]], J2=[[0,1],[1,0],[0,0]], u=[[1],[0],[0]];
const lift=J=>mul(mul(J,A),transpose(J));
const q=(B,v)=>mul(mul(transpose(v),B),v)[0][0];
const out={compression:{restricted:q(W,e1),full_negative_witness:q(W,e2)},embedding:{gram1:mul(transpose(J1),J1),gram2:mul(transpose(J2),J2),lift1:lift(J1),lift2:lift(J2),observable1:q(lift(J1),u),observable2:q(lift(J2),u)}};
console.log(JSON.stringify(out,null,2));
