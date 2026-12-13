function run(){
const add=(a,b)=>{let r={...a};for(let [k,v] of Object.entries(b)){r[k]=((r[k]||0)+v)%5;if(!r[k])delete r[k]}return r};
const neg=a=>Object.fromEntries(Object.entries(a).map(([k,v])=>[k,(5-v)%5]));
const mul=(a,b)=>{let r={};for(let [i,x] of Object.entries(a))for(let [j,y] of Object.entries(b))r=add(r,{[+i+(+j)]:x*y});return r};
const eq=(a,b)=>Object.keys(add(a,neg(b))).length===0;
const mm=(A,B)=>A.map((r,i)=>B[0].map((_,j)=>add(mul(A[i][0],B[0][j]),mul(A[i][1],B[1][j]))));
const meq=(A,B)=>A.every((r,i)=>r.every((a,j)=>eq(a,B[i][j])));
const det=A=>add(mul(A[0][0],A[1][1]),neg(mul(A[0][1],A[1][0])));
const radius=A=>Math.max(0,...A.flat().flatMap(a=>Object.keys(a).map(k=>Math.abs(+k))));
const C=n=>n?{0:n}:{},O={},I=[[C(1),O],[O,C(1)]],z={1:1},zi={"-1":1},delta=add(z,neg(zi)),s=add(z,C(1)),P=[[C(1),s],[O,C(1)]],Pi=[[C(1),neg(s)],[O,C(1)]];
const inv=A=>[[A[1][1],neg(A[0][1])],[neg(A[1][0]),A[0][0]]];
let cases=[["zero",O,[[O,C(1)],[C(1),O]]],["one",C(1),[[C(4),O],[delta,C(1)]]],["mixed",add(C(4),{1:2}),[[add(C(1),{1:3}),z],[delta,add(C(4),{1:2})]]]];
let out=[];for(let [name,b,H] of cases){let F=[[z,b],[O,zi]],Fi=inv(F);for(let change of [false,true]){let f=change?mm(mm(P,F),Pi):F,fi=change?mm(mm(P,Fi),Pi):Fi,h=change?mm(mm(P,H),Pi):H;let n=0;for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let c=0;c<5;c++)for(let d=0;d<5;d++){let j=[[C(a),C(b)],[C(c),C(d)]];if(meq(mm(j,j),I)&&meq(mm(j,f),mm(fi,j)))n++}
let square=mm(h,h),target=name==="mixed"?[[z,O],[O,z]]:I;if(!meq(square,target)||!meq(mm(h,f),mm(fi,h))||!meq(mm(f,fi),I))throw Error("certificate failed");out.push({name,change,F:f,H:h,square,det:det(h),radius:radius(h),radius0StrongCount:n,radius0Candidates:625});}}
let D=[[z,O],[O,C(1)]],Di=[[zi,O],[O,C(1)]];for(let change of [false,true]){let f=change?mm(mm(P,D),Pi):D,fi=change?mm(mm(P,Di),Pi):Di;if(eq(det(f),det(fi)))throw Error("det obstruction failed");out.push({name:"determinant-control",change,det:det(f),inverseDet:det(fi)});}
return out;
}
console.log(JSON.stringify(run(),null,2));
