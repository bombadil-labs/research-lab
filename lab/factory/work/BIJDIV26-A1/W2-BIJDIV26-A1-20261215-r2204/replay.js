console.log(JSON.stringify((function replay(){
 const ok=(x,m)=>{if(!x)throw Error(m)}, key=(w,c)=>JSON.stringify([w,c.slice().sort()]);
 const norm=cy=>{let i=cy.indexOf(Math.min(...cy));return cy.slice(i).concat(cy.slice(0,i)).join("")};
 function phi(w,c){let seen=new Map();for(let i=0;i<w.length;i++){let z=c.find(z=>z.includes(String(w[i])));if(z){let cy=[...z].map(Number),j=cy.indexOf(w[i]);cy=cy.slice(j).concat(cy.slice(0,j));return [w.slice(0,i).concat(cy,w.slice(i)),c.filter(x=>x!==z)]}if(seen.has(w[i])){let j=seen.get(w[i]);return [w.slice(0,j).concat(w.slice(i)),c.concat(norm(w.slice(j,i))).sort()]}seen.set(w[i],i)}return [w,c]}
 function edges(w,c){let a=[];for(let i=1;i<w.length;i++)a.push(`${w[i-1]}${w[i]}`);for(let z of c)for(let i=0;i<z.length;i++)a.push(z[i]+z[(i+1)%z.length]);return a.sort()}
 const out=[];
 for(let [name,weights,cycles,cap] of [["uniform",{"00":1,"01":1,"10":1,"11":1},["0","1","01"],7],["unequal",{"00":2,"01":1,"10":3,"11":2},["0","1","01"],10],["disconnected loop",{"00":1,"01":1,"10":1,"11":1,"22":2},["0","1","01","2"],7]]){
 let deg=(w,c)=>edges(w,c).reduce((s,e)=>s+weights[e],0),cols=[[]];for(let z of cycles)cols.push(...cols.filter(c=>c.every(y=>![...z].some(v=>y.includes(v)))).map(c=>c.concat(z).sort()));
 let ws=[];function walk(w,d){if(w.at(-1)===1)ws.push(w);for(let [e,g] of Object.entries(weights))if(+e[0]===w.at(-1)&&d+g<=cap)walk(w.concat(+e[1]),d+g)}walk([0],0);
 let pairs=0,fixed=0,rem=0,ins=0,padded=0;const fixedKeys=new Set();
 for(let w of ws)for(let c of cols)if(deg(w,c)<=cap){pairs++;let [v,b]=phi(w,c);ok(deg(v,b)===deg(w,c),"grade");ok(JSON.stringify(edges(w,c))===JSON.stringify(edges(v,b)),"monomial");ok(key(...phi(v,b))===key(w,c),"involution");ok(v[0]===0&&v.at(-1)===1,"endpoints");ok(b.every(z=>cycles.includes(z))&&b.every((z,i)=>b.slice(i+1).every(y=>![...z].some(a=>y.includes(a)))),"cycles");let flow=new Set(w).size===w.length&&c.every(z=>![...z].some(v=>w.includes(+v)));if(key(v,b)===key(w,c)){ok(flow,"fixed");fixed++;fixedKeys.add(key(w,c))}else{ok(!flow&&(b.length-c.length)%2!==0,"sign");if(b.length>c.length)rem++;else ins++}}
 ok(rem===ins&&fixedKeys.has(key([0,1],[])),"controls");if(name==="disconnected loop")ok(fixedKeys.has(key([0,1],["2"])),"disjoint");else ok(fixed===1,"sole survivor");
 for(let w of ws){let pad=x=>x==="p+"?"p-":"p+";for(let x of ["p+","p-"]){ok(pad(pad(x))===x&&pad(x)!==x,"padding");padded++}}
 out.push({name,cap,walks:ws.length,pairs,fixed,removed:rem,inserted:ins,padded})
 }return out
})(),null,2));
