function audit(){
 const rules=[54,90,110,150],ns=[6,8,12], rows=[];
 const mod=(x,m)=>((x%m)+m)%m;
 const D=s=>s.map((x,i)=>s[(i+1)%s.length]-x);
 const E=(s,f)=>s.map((x,i)=>f(s[(i+s.length-1)%s.length],x,s[(i+1)%s.length]));
 const G=(s,f)=>{let a=D(E(s,f)),b=E(D(s),f);return a.map((x,i)=>x-b[i]);};
 const interp=(rule,l,c,r)=>{let v=0;for(let k=0;k<8;k++)if((rule>>k)&1)v*=1,v+=((k&4)?l:1-l)*((k&2)?c:1-c)*((k&1)?r:1-r);return v;};
 const bitmask=a=>a.reduce((z,x,i)=>z+mod(x,2)*2**i,0);
 const val=a=>{for(let i=0;i<4;i++)if(a.some(x=>mod(x,2**(i+1))))return i;return 4;};
 const eq=(a,b)=>a.every((x,i)=>x===b[i]);
 const H=[()=>1,l=>l,(l,c)=>c,(l,c)=>l*c];
 const span=a=>{let z=new Set([0]);for(const x of a)for(const y of [...z])z.add(x^y);return z;};
 let total=0,checks=0;const check=(b)=>{checks++;if(!b)throw Error("failed "+checks);};
 for(const rule of rules)for(const n of ns){
 const f=(l,c,r)=>interp(rule,l,c,r), bit=(l,c,r)=>(rule>>(4*mod(l,2)+2*mod(c,2)+mod(r,2)))&1;
 const hist=Array.from({length:5},()=>[0,0,0,0,0]),changes=[0,0,0,0];
 let conditional=0,declared=0,full=0; const ranks={};
 for(let k=0;k<2**n;k++){
 const s=Array.from({length:n},(_,i)=>(k>>i)&1),g=G(s,f);total++;
 check(bitmask(g)===bitmask(G(s,bit)));
 if(bitmask(g))continue;conditional++;
 const b=bitmask(g.map(x=>x/2)),h=H.map(h=>G(s,h));
 const restricted=span(h.map(bitmask));
 // independent truth-table delta basis: evaluate indicator on binary residues, not integer monomial coefficients
 const generators=Array.from({length:8},(_,j)=>bitmask(G(s,(l,c,r)=>+(4*mod(l,2)+2*mod(c,2)+mod(r,2)===j))));
 const all=span(generators); declared+=+!restricted.has(b);full+=+!all.has(b);
 const rank=Math.log2(all.size);ranks[rank]=(ranks[rank]??0)+1;
 hist[0][val(g)]++;
 for(let j=0;j<H.length;j++){
 const gp=G(s,(l,c,r)=>f(l,c,r)+2*H[j](l,c,r));
 check(eq(gp,g.map((x,i)=>x+2*h[j][i])));
 hist[j+1][val(gp)]++;changes[j]+=+(val(gp)!==val(g));
 for(let r=1;r<=4;r++){const m=2**r;
 const fm=(l,c,r)=>mod(f(l,c,r)+2*H[j](l,c,r),m);
 const gmod=G(s,fm);check(eq(gmod.map(x=>mod(x,m)),gp.map(x=>mod(x,m))));}
 }
 for(let r=1;r<=4;r++){
 const m=2**r,inv=Array.from({length:m},(_,i)=>i).find(i=>mod(3*i,m)===1);
 const gu=G(s.map(x=>3*x%m),(l,c,r)=>mod(3*f(mod(inv*l,m),mod(inv*c,m),mod(inv*r,m)),m));
 check(eq(gu.map(x=>mod(x,m)),g.map(x=>mod(3*x,m))));
 }
 if(rule===90||rule===150){check(G(s,(l,c,r)=>l+r+(rule===150?c:0)).every(x=>x===0));}
 }
 rows.push({rule,n,conditional,hist,changes,declared,full,ranks});
 }
 const witnesses=[];
 for(const [rule,s] of [[90,[0,0,0,0,0,1]],[54,[0,0,0,1,0,1]],[110,[0,1,0,1,0,1]]]){
 const f=(l,c,r)=>interp(rule,l,c,r),g=G(s,f);
 const v={rule,s,g,plus2lc:G(s,(l,c,r)=>f(l,c,r)+2*l*c),minusNull:G(s,(l,c,r)=>f(l,c,r)-c*(c-1))};witnesses.push(v);
 }
 return {total,checks,rows,witnesses};
}
console.log(JSON.stringify(audit(),null,2));
