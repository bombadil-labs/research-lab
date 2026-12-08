// Independent closed-form reproduction; node reproduce.js CENSUS.json
const orig=JSON.parse(require("fs").readFileSync(process.argv[2],"utf8"));
let comparisons=0,errors=[],counts={};
for(let h=0;h<4;h++){let c=[0,0,0,0];for(let n=1;n<=16;n++){
let z=1n<<BigInt(n),d=1n<<BigInt(4*n-2),p=0n,q=0n,m=0n;
switch(h){case 0:p=BigInt(n)*d;m=1n;break;
case 1:p=(z-1n)*(d/(z*z/2n));q=BigInt(n)*d-(z*z-1n)/3n;m=z*z;break;
case 2:p=q=(z*z-z)*d/2n;m=z*z;break;
case 3:q=(z*z-z)*d;m=-z;break;}
let s=p-q,a=p+q,b=z*d*d;
let r=orig.rows.find(x=>x.fixture==="H"+h&&x.n===n);
for(let [k,v,den] of [["P",p,d],["S",s,d],["A",a,d],["max",m,1n]]){let [num,den2]=r[k].split("/").map(BigInt);comparisons++;if(num*den!==v*den2)errors.push([h,n,k]);}
for(let [i,[k,v]] of [["pointwise",m<=1n],["positive",p*p<=b],["signed",s*s<=b],["absolute",a*a<=b],["identity",2n*p===a+s]].entries()){comparisons++;if(r[k]!==v)errors.push([h,n,k]);if(i<4&&v)c[i]++;}}
counts["H"+h]=c;}
console.log(JSON.stringify({comparisons,errors,counts,rows:orig.rows.length},null,2));if(errors.length)process.exitCode=1;
