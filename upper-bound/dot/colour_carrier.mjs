// Exact small-high-graph colour-carrier controls; not an all-order search.
// Usage: node colour_carrier.mjs [graph.json] ({"n":...,"edges":[[u,v],...]})
import fs from "node:fs";
function colourCarrier(n,edges){
 const adj=Array.from({length:n},()=>new Set());
 for(const [u,v] of edges){if(!Number.isInteger(u)||!Number.isInteger(v)||u<0||v<0||u>=n||v>=n||u===v)throw Error("invalid edge");adj[u].add(v);adj[v].add(u)}
 const cost=V=>6*V.length - V.reduce((s,v)=>s+V.reduce((a,w)=>a+Number(adj[v].has(w)),0),0)/2;
 function enumerate(V,limit,visit){
  const Vset=new Set(V);const order=V.slice().sort((a,b)=>[...adj[b]].filter(v=>Vset.has(v)).length-[...adj[a]].filter(v=>Vset.has(v)).length||a-b);
  const c=new Map();let count=0;function rec(i,used){if(i===order.length){count++;return visit(c,used)===false?false:true}const v=order[i];const blocked=new Set([...adj[v]].filter(w=>c.has(w)).map(w=>c.get(w)));for(let j=0;j<Math.min(limit,used+1);j++){if(blocked.has(j))continue;c.set(v,j);if(!rec(i+1,Math.max(used,j+1)))return false;c.delete(v)}return true}rec(0,0);return count
 }
 const core=new Set(Array.from({length:n},(_,i)=>i)),peel=[];
 while(true){let v=[...core].find(u=>[...adj[u]].filter(w=>core.has(w)).length<=2);if(v===undefined)break;core.delete(v);peel.push(v)}
 const comps=[]; const unseen=new Set(core);
 while(unseen.size){let v=[...unseen][0],queue=[v];unseen.delete(v);for(let i=0;i<queue.length;i++)for(const w of adj[queue[i]])if(unseen.has(w)){unseen.delete(w);queue.push(w)}comps.push(queue.sort((a,b)=>a-b))}
 const B=comps.filter(V=>!enumerate(V,3,()=>false)).flat().sort((a,b)=>a-b);
 const pairs=[];for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++)pairs.push([B[i],B[j]]);
 let forced=pairs.slice(),possibleSingleton=new Set(),min3=null,best3=null;
 let partitions=enumerate(B,4,(c,used)=>{forced=forced.filter(([u,v])=>c.get(u)!==c.get(v));for(let j=0;j<4;j++){const cl=B.filter(v=>c.get(v)===j), T=B.filter(v=>c.get(v)!==j), q=cost(T);if(cl.length===1)possibleSingleton.add(cl[0]);if(min3===null||q<min3){min3=q;best3=T}}});
 const E=new Set(forced.map(e=>e.join(",")));let rainbow4=null;
 for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++)for(let k=j+1;k<B.length;k++)for(let l=k+1;l<B.length;l++){let q=[B[i],B[j],B[k],B[l]];if(q.every((v,a)=>q.slice(a+1).every(w=>E.has(`${v},${w}`))))rainbow4=q}
 const qH=cost(Array.from({length:n},(_,i)=>i)),qB=cost(B);
 return {n,qH,peel,core:[...core].sort((a,b)=>a-b),B,qB,partitions,min3,best3,rainbow4,possibleSingleton:[...possibleSingleton].sort((a,b)=>a-b),fixedExcluded17:partitions>0&&(qB<42||min3<25||!rainbow4||possibleSingleton.size>=3),fixedExcluded15:partitions>0&&(qB<38||min3<23||!rainbow4||possibleSingleton.size>=3),withinThreshold17:qH<=70,withinThreshold15:qH<=62};
}
function controls(){const k4=o=>[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]].map(([u,v])=>[u+o,v+o]);const wheel=o=>Array.from({length:5},(_,i)=>[[o+i,o+(i+1)%5],[o+5,o+i]]).flat();const a=colourCarrier(13,[...k4(0),...k4(4)]);const b=colourCarrier(12,[...wheel(0),...wheel(6)]);const c=colourCarrier(7,[...k4(0),[0,4],[1,4],[4,5],[5,6]]);if(a.qB!==36||a.qH!==66||!a.rainbow4||a.possibleSingleton.length||!a.fixedExcluded17||!a.withinThreshold17)throw Error("K4 pair control");if(b.qB!==52||b.rainbow4||!b.fixedExcluded15)throw Error("wheel control");if(c.B.length!==4||c.qB!==18||!c.fixedExcluded15)throw Error("peeling control");return {two_k4_five_isolates:a,two_odd_wheels:b,k4_with_fringe:c}}
const arg=process.argv[2]; if(arg){const g=JSON.parse(fs.readFileSync(arg,"utf8"));console.log(JSON.stringify(colourCarrier(g.n,g.edges),null,2))}else console.log(JSON.stringify(controls(),null,2));
