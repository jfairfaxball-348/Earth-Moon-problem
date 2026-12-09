"use strict";
// Agent 3: exact list extension, symmetry-reduced boundary search and signed Gallai blocks.
function assert(x,msg="assertion failed"){if(!x)throw Error(msg)}

function graph(n,edges){
  const a=Array.from({length:n},()=>[]);
  for(const [u,v] of edges){assert(Number.isInteger(u)&&Number.isInteger(v)&&u>=0&&v>=0&&u<n&&v<n&&u!==v&&!a[u].includes(v),"invalid edge");a[u].push(v);a[v].push(u)}
  return a;
}

function components(a,vertices=Array.from(a.keys())){
  const unseen=new Set(vertices), out=[];
  while(unseen.size){const s=unseen.values().next().value, q=[s];unseen.delete(s);for(let i=0;i<q.length;i++)for(const v of a[q[i]])if(unseen.delete(v))q.push(v);out.push(q)}
  return out;
}

function blocks(a){
  const d=Array(a.length).fill(-1),low=d.slice(),stack=[],out=[];let tick=0;
  function dfs(u,p){d[u]=low[u]=tick++;for(const v of a[u]){if(v===p)continue;if(d[v]<0){stack.push([u,v]);dfs(v,u);low[u]=Math.min(low[u],low[v]);if(low[v]>=d[u]){const s=new Set();let e;do{e=stack.pop();s.add(e[0]);s.add(e[1])}while(e[0]!==u||e[1]!==v);out.push([...s].sort((x,y)=>x-y))}}else if(d[v]<d[u]){stack.push([u,v]);low[u]=Math.min(low[u],d[v])}}}
  for(let u=0;u<a.length;u++)if(d[u]<0)dfs(u,-1);
  return out.map(v=>{const set=new Set(v), deg=v.map(u=>a[u].filter(w=>set.has(w)).length);const clique=deg.every(x=>x===v.length-1),cycle=v.length>=5&&v.length%2===1&&deg.every(x=>x===2);return {v,d:clique?v.length-1:cycle?2:null}});
}

function signedBound(a,neighbors){
  assert(components(a).length===1,"not connected");const N=new Set(neighbors);assert(N.size===neighbors.length&&neighbors.every(v=>Number.isInteger(v)&&v>=0&&v<a.length),"bad neighbors");
  const B=blocks(a);assert(B.every(b=>b.d!==null),"not Gallai");
  const r=N.size;if(r<=1)return {r,upper:r,blocks:B,signs:null};
  const residual=a.map((_,i)=>Number(N.has(i))), active=new Set(B.keys()),inc=a.map((_,i)=>B.map((b,j)=>b.v.includes(i)?j:-1).filter(j=>j>=0)), signs=Array(B.length).fill(0);
  while(active.size){let i=inc.findIndex(js=>js.filter(j=>active.has(j)).length===1);assert(i>=0,"block incidence elimination stuck");const j=inc[i].find(j=>active.has(j));signs[j]=residual[i];for(const v of B[j].v)residual[v]-=signs[j];active.delete(j)}
  const valid=residual.every(x=>x===0)&&signs.every(x=>[-1,0,1].includes(x))&&inc.every(js=>js.filter(j=>signs[j]===1).length<=1&&js.filter(j=>signs[j]===-1).length<=1);
  if(!valid)return {r,upper:1,blocks:B,signs:null};
  const pos=B.filter((_,j)=>signs[j]===1);assert(pos.length,"missing positive block");return {r,upper:Math.min(r,...pos.map(b=>b.d+1)),blocks:B,signs};
}

function extension(a,lists){
  const c=Array(a.length).fill(-1);
  function solve(left){if(!left)return c.slice();let best=-1,opts=null;for(let v=0;v<a.length;v++)if(c[v]===-1){const p=lists[v].filter(x=>!a[v].some(w=>c[w]===x));if(!p.length)return null;if(opts===null||p.length<opts.length){best=v;opts=p}}
    for(const x of opts){c[best]=x;const z=solve(left-1);if(z)return z}c[best]=-1;return null;
  }
  return solve(a.length);
}

function badColors(a,N,lists,k){return Array.from({length:k},(_,c)=>c).filter(c=>extension(a,lists.map((p,v)=>N.includes(v)?p.filter(x=>x!==c):p))===null)}

function fixedBoundary(instance,k=11){
  const {n,edges,interior,colors}=instance,a=graph(n,edges), I=new Set(interior), loc=new Map(interior.map((v,i)=>[v,i]));
  assert(I.size===interior.length&&interior.every(v=>Number.isInteger(v)&&v>=0&&v<n),"bad interior");
  const boundary=[...new Set(interior.flatMap(v=>a[v].filter(w=>!I.has(w))))].sort((x,y)=>x-y);
  for(const v of boundary)assert(Number.isInteger(colors[v])&&colors[v]>=0&&colors[v]<k,"missing boundary color");
  for(const [v,w] of edges)if(!I.has(v)&&!I.has(w)&&Number.isInteger(colors[v])&&Number.isInteger(colors[w]))assert(colors[v]!==colors[w],"improper exterior");
  const local=interior.map(v=>a[v].filter(w=>I.has(w)).map(w=>loc.get(w))),lists=interior.map(v=>Array.from({length:k},(_,i)=>i).filter(c=>!a[v].some(w=>!I.has(w)&&colors[w]===c)));
  const sol=extension(local,lists);return {boundary,lists,extension:sol};
}

function boundaryAudit(instance,k=11,budget=100000){
  assert(new Set(instance.interior).size===instance.interior.length&&instance.interior.every(v=>Number.isInteger(v)&&v>=0&&v<instance.n),"bad interior");
  const a=graph(instance.n,instance.edges),I=new Set(instance.interior), B=[...new Set(instance.interior.flatMap(v=>a[v].filter(w=>!I.has(w))))].sort((x,y)=>x-y), colors=Array(instance.n).fill(null);
  assert(Number.isInteger(budget)&&budget>0,"bad budget");
  let visited=0, obstruction=null, stopped=false, nodes=0;
  const nodeBudget=budget*(B.length+1);
  function rec(i,max){if(stopped)return;if(nodes>=nodeBudget){stopped=true;return}nodes++;if(i===B.length){if(visited>=budget){stopped=true;return}visited++;const test=fixedBoundary({...instance,colors},k);if(test.extension===null){obstruction={colors:colors.slice(),lists:test.lists};stopped=true}return}
    const v=B[i];for(let c=0;c<=Math.min(k-1,max+1)&&!stopped;c++)if(!a[v].some(w=>colors[w]===c)){colors[v]=c;rec(i+1,Math.max(max,c));colors[v]=null}
  }
  rec(0,-1);return {visited,complete:!stopped,obstruction,status:obstruction?"OBSTRUCTION":stopped?"UNKNOWN_BUDGET":"ALL_BOUNDARY_PARTITIONS_EXTEND"};
}

function verifyLayers(n,layers,rotations){
  assert(layers.length===2&&rotations.length===2,"need two layers");graph(n,layers.flat());
  const counts=[];
  for(let j=0;j<2;j++){const a=graph(n,layers[j]),r=rotations[j];assert(r.length===n&&r.every((ns,v)=>ns.length===a[v].length&&new Set(ns).size===ns.length&&ns.every(w=>a[v].includes(w))),"bad rotation");
    for(const C of components(a)){if(C.length===1)continue;const seen=new Set();let f=0;for(const u of C)for(const v of a[u]){if(seen.has(`${u},${v}`))continue;f++;let x=u,y=v;do{const key=`${x},${y}`;assert(!seen.has(key),"bad face walk");seen.add(key);const z=r[y][(r[y].indexOf(x)+1)%r[y].length];x=y;y=z}while(x!==u||y!==v)}
      const m=C.reduce((s,v)=>s+a[v].length,0)/2;assert(C.length-m+f===2,"not sphere rotation");counts.push([j,C.length,m,f]);
    }
  }return counts;
}

function verifyInstanceLayers(i){
  assert((i.layers===undefined)===(i.rotations===undefined),"provide both layers and rotations");
  if(i.layers===undefined)return false;
  const key=([u,v])=>`${Math.min(u,v)},${Math.max(u,v)}`;
  graph(i.n,i.edges);
  assert(JSON.stringify(i.edges.map(key).sort())===JSON.stringify(i.layers.flat().map(key).sort()),"layers do not match instance edges");
  verifyLayers(i.n,i.layers,i.rotations);return true;
}

function doubleWheel(){
  const n0=13,interior=[0,1,2,7,8],layers=[[],[]],rotations=[Array.from({length:n0},()=>[]),Array.from({length:n0},()=>[])],colors=Array(n0).fill(null),targets={1:[0,1],2:[0,1],7:[2,3],8:[2,3]};
  for(let j=0;j<2;j++){const rim=Array.from({length:6},(_,i)=>1+6*j+i);rotations[j][0]=rim.slice();for(let i=0;i<6;i++){const v=rim[i],prev=rim[(i+5)%6],next=rim[(i+1)%6];layers[j].push([0,v],[v,next]);rotations[j][v]=[0,prev,next]}}
  [3,4,5,6,9,10,11,12].forEach((v,i)=>colors[v]=i+3);
  for(const v of interior.slice(1)){const a=graph(colors.length,layers.flat());const ext=a[v].filter(w=>!interior.includes(w));const forbidden=Array.from({length:11},(_,i)=>i).filter(c=>!targets[v].includes(c)&&!ext.some(w=>colors[w]===c));assert(ext.length===1&&!targets[v].includes(colors[ext[0]])&&forbidden.length===8,"bad wheel palette");
    for(const c of forbidden){const w=colors.length;colors.push(c);layers[0].push([v,w]);rotations[0][v].push(w);rotations[0].push([v]);rotations[1].push([])}
  }
  const n=colors.length,edges=layers.flat(),a=graph(n,edges);assert(a[0].length===12&&interior.slice(1).every(v=>a[v].length===11),"wrong degrees");const sphere=verifyLayers(n,layers,rotations);
  const test=fixedBoundary({n,edges,interior,colors});assert(test.extension===null&&JSON.stringify(test.lists)===JSON.stringify([[0,1,2],[0,1],[0,1],[2,3],[2,3]]),"bad obstruction");
  const full=Array(n).fill(null);full[0]=2;for(const start of [1,7])for(let i=0;i<6;i++)full[start+i]=i%2;for(let v=13;v<n;v++)full[v]=2;assert(edges.every(([u,v])=>full[u]!==full[v]),"bad three coloring");
  return {n,edges,interior,colors,layers,rotations,sphere,lists:test.lists,proper_three_coloring:full};
}

function chooseLists(k,s){const out=[];for(let mask=0;mask<2**k;mask++){const a=Array.from({length:k},(_,i)=>i).filter(i=>mask&(1<<i));if(a.length===s)out.push(a)}return out}

function runTests(){
  const stats={graphs:0,marked:0,assignments:0,structural:0,max_bad:0,triangle_free_marked:0,representatives:[]};
  function audit(a,k,allAssignments=true){
    const n=a.length,B=blocks(a);if(components(a).length!==1||B.some(b=>b.d===null))return;stats.graphs++;
    for(let mask=1;mask<2**n;mask++){
      const N=Array.from({length:n},(_,i)=>i).filter(i=>mask&(1<<i)), b=signedBound(a,N),r=N.length;
      if(B.every(x=>x.v.length===2||x.d===2&&x.v.length>=5)){stats.triangle_free_marked++;if(r>=3)assert(b.upper<=r-2,"triangle-free bound")}
      // Independent brute-force signs check.
      let alt=1;for(let t=0;t<3**B.length;t++){let x=t,ss=B.map(()=>{const z=x%3-1;x=Math.floor(x/3);return z});if(a.every((_,v)=>{const s=ss.filter((_,j)=>B[j].v.includes(v));return s.reduce((u,w)=>u+w,0)===Number(N.includes(v))&&s.filter(u=>u===1).length<=1&&s.filter(u=>u===-1).length<=1})){const P=B.filter((_,j)=>ss[j]===1);if(P.length)alt=Math.max(alt,Math.min(r,...P.map(p=>p.d+1)))}}
      assert(alt===b.upper,"sign elimination mismatch");stats.structural++;
      const opts=a.map((ns,i)=>chooseLists(k,ns.length+Number(N.includes(i))));if(!allAssignments||opts.some(o=>!o.length))continue;stats.marked++;const L=Array(n);
      function visit(i){if(i===n){stats.assignments++;const bad=badColors(a,N,L,k);assert(bad.length<=b.upper,"counterexample to bound");stats.max_bad=Math.max(stats.max_bad,bad.length);return}for(const p of opts[i]){L[i]=p;visit(i+1)}}visit(0)
    }
  }
  for(let n=1;n<=4;n++){const pairs=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)pairs.push([u,v]);for(let mask=0;mask<2**pairs.length;mask++)audit(graph(n,pairs.filter((_,i)=>mask&(1<<i))),3)}
  // Larger structural cases: all marked subsets of these Gallai trees.
  for(const [n,e] of [[5,[[0,1],[1,2],[2,3],[3,4],[4,0]]],[5,[[0,1],[0,2],[0,3],[0,4]]],[5,[[0,1],[1,2],[2,0],[2,3],[3,4]]],[6,[[0,1],[1,2],[2,3],[3,4],[4,0],[0,5]]],[6,[[0,1],[1,2],[2,0],[2,3],[3,4],[4,5],[5,3]]]])audit(graph(n,e),4,n===5&&e.length===5&&e.every((_,i)=>i<5)&&e[4][1]===0);
  const p=graph(4,[[0,1],[1,2],[2,3]]);assert(signedBound(p,[0,3]).upper===2&&badColors(p,[0,3],[[0,1],[0,1],[0,1],[0,1]],2).length===2,"odd bridge control");
  const q=graph(3,[[0,1],[1,2]]);assert(signedBound(q,[0,2]).upper===1,"even bridge control");
  const cyc=graph(5,[[0,1],[1,2],[2,3],[3,4],[4,0]]);assert(signedBound(cyc,[0,1,2,3,4]).upper===3&&badColors(cyc,[0,1,2,3,4],Array.from({length:5},()=>[0,1,2]),3).length===3,"odd cycle sharpness");
  const pos=boundaryAudit({n:3,edges:[[0,1],[1,2]],interior:[1]},3);assert(pos.complete&&pos.visited===2,"positive boundary control");
  const neg=boundaryAudit({n:3,edges:[[0,1],[1,2]],interior:[1]},2);assert(neg.obstruction&&neg.visited===2,"negative boundary control");
  const short=boundaryAudit({n:3,edges:[[0,1],[1,2]],interior:[1]},3,1);assert(short.status==="UNKNOWN_BUDGET","budget control");
  const w=doubleWheel();assert(verifyInstanceLayers(w),"layer certificate missing");stats.representatives=[pos,neg,short,{double_wheel:[w.n,w.edges.length],sphere:w.sphere,lists:w.lists}];return stats;
}

if (typeof module !== "undefined") {
  module.exports={graph,components,blocks,signedBound,extension,badColors,fixedBoundary,boundaryAudit,verifyLayers,verifyInstanceLayers,doubleWheel,runTests};
  if(require.main===module){const fs=require("fs"); const args=process.argv.slice(2); if(args[0]==="--witness") console.log(JSON.stringify(doubleWheel(),null,2)); else if(args[0]==="--audit"){const i=JSON.parse(fs.readFileSync(args[1],"utf8"));const layer_certified=verifyInstanceLayers(i);console.log(JSON.stringify({layer_certified,...boundaryAudit(i,Number(args[2]||11),Number(args[3]||100000))},null,2));}else if(args[0]==="--fixed"){const i=JSON.parse(fs.readFileSync(args[1],"utf8"));const layer_certified=verifyInstanceLayers(i);console.log(JSON.stringify({layer_certified,...fixedBoundary(i,Number(args[2]||11))},null,2));}else console.log(JSON.stringify(runTests(),null,2));}
}
