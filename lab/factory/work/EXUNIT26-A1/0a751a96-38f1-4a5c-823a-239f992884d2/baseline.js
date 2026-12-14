function baseline(){
 const rows=[];for(const [m,k] of [[1,0],[1,1],[2,1],[1,6]])for(const obstruction of [false,true]){
 const N=2**k,hs=Array.from({length:N},(_,i)=>i),hub=Number.isInteger;
 const ch=(i,p)=>[...(p?(obstruction?["C"]:[]):(obstruction&&i===0?["D","A"]:["D"])),...hs];
 const blocks=[];for(let p=0;p<2;p++)for(const a of ch(0,p))for(const b of ch(1,p))blocks.push([p,a,b]);
 const all=[];function visit(s){if(s.length===m){all.push(s);return}for(const b of blocks)visit([...s,b])}visit([]);
 if(4*all.length>100000)throw Error("cap");
 const buckets=new Map(),grade=new Map(),sign=new Map();
 for(const s of all)for(let t=0;t<4;t++){const id=JSON.stringify([s,t]),q=s.reduce((x,b)=>x+Number(hub(b[1])),t>>1),v=s.reduce((x,b)=>x+Number(hub(b[2])),0),z=s.reduce((x,b)=>x*(b[0]?-1:1),t%2?-1:1),w=q+","+v;let a=buckets.get(w)||[[],[]];a[z===1?0:1].push(id);buckets.set(w,a);grade.set(id,w);sign.set(id,z);}
 const match=new Map();for(const [p,n] of buckets.values()){if(p.length!==n.length)throw Error("unbalanced");for(let i=0;i<p.length;i++){match.set(p[i],n[i]);match.set(n[i],p[i]);}}
 for(const [a,b] of match){if(a===b||match.get(b)!==a||grade.get(a)!==grade.get(b)||sign.get(a)!==-sign.get(b))throw Error("bad matching")}
 const direct=new Map([[0,1],[1,0],[2,3],[3,2]]);for(const [a,b] of direct){if(direct.get(b)!==a||(a>>1)!==(b>>1)||(a%2)===(b%2))throw Error("bad direct T matching")}
 rows.push({m,k,obstruction,expanded_ST_objects:grade.size,stored_ST_partner_entries:match.size,partner_pairs:match.size/2,validation_checks:match.size,expanded_ST_id_characters:[...grade.keys()].reduce((a,b)=>a+b.length,0),direct_T_objects:4,direct_T_partner_entries:direct.size});
 }
 return rows;
}
console.log(JSON.stringify(baseline(),null,2));
