function census(){
const fixtures=[[1,1,1,1,1,1,1],[1,4,1,1,1,1,1],[1,1,1,4096,1,1,1],[1,1,1,1,4096,1,1],[1,1,1,1,1,4096,1],[1,1,1,1,1,1,4096],[1,1,1,"1/2","1/2","1/2",1],[1,0,1,1,1,1,1]];
function val(x,e){let [a,b]=String(x).split("/");return norm(BigInt(a),BigInt(b??1)*(1n<<BigInt(e)))}
function norm(a,b){while(b>1n&&a%2n===0n){a/=2n;b/=2n}return [a,b]}
function add(a,b){return norm(a[0]*b[1]+b[0]*a[1],a[1]*b[1])}
const le=a=>2n*a[0]<=a[1],lt=a=>2n*a[0]<a[1],ser=a=>a.map(String);
const rows=[],summaries=[];
for(let i=0;i<fixtures.length;i++){
 const [m,q,k,a,b,c,d]=fixtures[i], f="F"+i, sub=[];
 for(let n=1;n<=32;n++){const l1=val(a,q*n),l2=val(b,(2*m+k)*n),v1=val(c,m*n),v2=val(d,2*m*n),L=add(l1,l2),V=add(v1,v2),lower=le(L),upper=lt(V),joint=lower&&upper,weak_upper=le(V),per_term=le(l1)&&le(l2);sub.push({fixture:f,n,l1:ser(l1),l2:ser(l2),v1:ser(v1),v2:ser(v2),L:ser(L),V:ser(V),lower,upper,joint,weak_upper,per_term})}
 let first=k=>sub.find(x=>x[k])?.n??null;
 let tail=k=>{let n=first(k);return n===null?null:sub.filter(x=>x.n>=n).every(x=>x[k])};
 summaries.push({fixture:f,tuple:fixtures[i],lower_first:first("lower"),upper_first:first("upper"),joint_first:first("joint"),lower_tail:tail("lower"),upper_tail:tail("upper"),joint_tail:tail("joint"),weak_upper_false_positive:sub.find(x=>x.weak_upper&&!x.upper)?.n??null,per_term_false_positive:sub.find(x=>x.per_term&&!x.lower)?.n??null});rows.push(...sub);
}return {schema:"latebound26-exact-dyadic-census-v1",rational_encoding:"[numerator,denominator] decimal strings, reduced; n=1..32",rows,summaries}}
console.log(JSON.stringify(census(), null, 2));
