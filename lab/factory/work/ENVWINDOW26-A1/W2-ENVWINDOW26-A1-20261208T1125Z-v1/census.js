function census(){
const gcd=(a,b)=>{a=a<0n?-a:a;while(b){[a,b]=[b,a%b]}return a||1n};
const fmt=(a,d)=>{let g=gcd(a,d);return `${a/g}/${d/g}`};
let rows=[];for(let h=0;h<4;h++)for(let n=1;n<=16;n++){
 let d=1n<<BigInt(4*n),p=0n,q=0n;
 for(let j=n;j<2*n;j++){
  let v=1n<<BigInt(j),thin=d/(v*v);
  if(h===0)p+=d;
  if(h===1){p+=v*thin;q+=d-thin}
  if(h===2){p+=v*d/2n;q+=v*d/2n}
  if(h===3)q+=v*d;
 }
 let s=p-q,a=p+q,m=h===0?1n:h===3?-(1n<<BigInt(n)):1n<<BigInt(2*n),bound=(1n<<BigInt(n))*d*d;
 if(2n*p!==a+s)throw Error("positive identity");
 rows.push({fixture:`H${h}`,n,P:fmt(p,d),S:fmt(s,d),A:fmt(a,d),max:fmt(m,1n),pointwise:m<=1n,positive:p*p<=bound,signed:s*s<=bound,absolute:a*a<=bound,identity:true});
}
return rows;
}
console.log(JSON.stringify(census(),null,2));
