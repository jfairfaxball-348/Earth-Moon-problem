// Replay exact rank-tier compatibility on targeted Gallai interfaces, not a graph-order search.
// Run: node verify_rank_tier_compatibility.js
const assert=require('node:assert/strict');
let rng=0x9e3779b9;
function random(n){rng^=rng<<13;rng^=rng>>>17;rng^=rng<<5;return (rng>>>0)%n}
function allPerm(a){if(!a.length)return [[]];return a.flatMap((x,i)=>allPerm(a.filter((_,j)=>j!==i)).map(z=>[x,...z]))}
function build(q,blocks){
 let n=1+Math.max(...blocks.flatMap(b=>b.V));let adj=Array.from({length:n},()=>new Set());
 for(const b of blocks){let V=b.V;for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++)if(b.type==='clique'||j===i+1||(i===0&&j===V.length-1)){adj[V[i]].add(V[j]);adj[V[j]].add(V[i])}}
 assert(adj.every(a=>a.size<=q));
 return {q,n,adj,blocks}
}
function obstruction(q,C,L){let colors=Array(C.n).fill(-1);function rec(done){if(done===C.n)return true;let best=-1,opt=null;for(let i=0;i<C.n;i++)if(colors[i]===-1){let x=L[i].filter(a=>![...C.adj[i]].some(j=>colors[j]===a));if(!x.length)return false;if(opt===null||x.length<opt.length){best=i;opt=x}}for(let a of opt){colors[best]=a;if(rec(done+1))return true;colors[best]=-1}return false}return !rec(0)}
function blockBinary(C,l){
 let residual=l.slice();let left=C.blocks.map((b,i)=>i);while(left.length){
  let counts=Array(C.n).fill(0);for(let i of left)for(let v of C.blocks[i].V)counts[v]++;
  let i=left.find(k=>C.blocks[k].V.filter(v=>counts[v]>1).length<=1);assert(i!==undefined);
  let leaves=C.blocks[i].V.filter(v=>counts[v]===1);assert(leaves.length);
  let p=residual[leaves[0]];if((p!==0&&p!==1)||leaves.some(v=>residual[v]!==p))return false;
  for(let v of C.blocks[i].V){residual[v]-=p;if(residual[v]<0)return false}
  left=left.filter(k=>k!==i)
 }
 return residual.every(x=>x===0)
}
function matrix(C,F,K){
 return Array.from({length:C.q},(_,a)=>Array.from({length:C.q},(_,b)=>{
  let l=[];for(let v=0;v<C.n;v++){let p=F[v].includes(a),r=K[v].includes(b);if(p&&r)return false;l.push(+(!p&&!r))}
  return blockBinary(C,l)
 }))
}
let q4=4,q5=5,shapes=[
 build(q4,[{type:'clique',V:[0]}]),
 build(q4,[{type:'clique',V:[0,1]}]),
 build(q4,[{type:'clique',V:[0,1,2]}]),
 build(q4,[{type:'cycle',V:[0,1,2,3,4]}]),
 build(q4,[{type:'clique',V:[0,1,2]},{type:'clique',V:[2,3,4]}]),
 build(q5,[{type:'clique',V:[0,1,2,3]},{type:'clique',V:[3,4]},{type:'cycle',V:[4,5,6,7,8]}]),
 build(q5,[{type:'clique',V:[0,1,2]},{type:'cycle',V:[2,3,4,5,6]},{type:'clique',V:[6,7,8]}])
];
// Singleton needs no block (empty degree). This also tests exact empty-column matrix.
shapes[0].blocks=[];

function binaryVector(C,l){
 let residual=l.slice(),p=Array(C.blocks.length).fill(0),left=C.blocks.map((_,i)=>i);
 while(left.length){
  let counts=Array(C.n).fill(0);for(let i of left)for(let v of C.blocks[i].V)counts[v]++;
  let i=left.find(k=>C.blocks[k].V.filter(v=>counts[v]>1).length<=1);assert(i!==undefined);
  let leaves=C.blocks[i].V.filter(v=>counts[v]===1);assert(leaves.length);
  let z=residual[leaves[0]];if((z!==0&&z!==1)||leaves.some(v=>residual[v]!==z))return null;p[i]=z;
  for(let v of C.blocks[i].V){residual[v]-=z;if(residual[v]<0)return null}
  left=left.filter(k=>k!==i)
 }
 return residual.every(x=>x===0)?p:null
}
function xorModel(C,anchors,ids,a,b){
 let m=anchors.map(A=>A.filter(c=>c===a||c===b).length);
 if(m.some(x=>x>2))return null;
 let cap=C.blocks.map(B=>B.type==='clique'?B.V.length-1:2);
 for(let c=0;c<C.q;c++)if(c!==a&&c!==b){
  if(anchors.some(A=>A.filter(x=>x===c).length>1))return null;
  let l=anchors.map(A=>Number(!A.includes(c))),p=binaryVector(C,l);if(!p)return null;
  cap=cap.map((x,i)=>x-p[i]);
 }
 if(cap.some(x=>x<0||x>2))return null;
 let J=cap.map(()=>[]),ports=[],eq=[];
 for(let v=0;v<C.n;v++){
  let bs=C.blocks.map((B,i)=>B.V.includes(v)?i:-1).filter(i=>i>=0);
  if(bs.reduce((s,i)=>s+cap[i],0)!==2-m[v])return null;
  let single=bs.filter(i=>cap[i]===1),ar=anchors[v].map((c,i)=>[c,i]).filter(([c])=>c===a||c===b);
  if(m[v]===2){let [[c,i],[d,j]]=ar;eq.push([ids[v][i],ids[v][j],1^Number(c===b)^Number(d===b)])}
  if(m[v]===1){assert(single.length===1);let [[c,i]]=ar;ports.push([single[0],ids[v][i],1^Number(c===b)])}
  if(m[v]===0&&single.length===2){let [i,j]=single;J[i].push(j);J[j].push(i)}
 }
 let comp=cap.map(()=>-1),parity=cap.map(()=>0);
 for(let i=0;i<cap.length;i++)if(cap[i]===1&&comp[i]===-1){
  comp[i]=i;let Q=[i];for(let j of Q)for(let k of J[j]){if(comp[k]===-1){comp[k]=i;parity[k]=parity[j]^1;Q.push(k)}else assert.equal(parity[k],parity[j]^1)}
 }
 let by=new Map();
 for(let [i,k,c] of ports){let root=comp[i],r=c^parity[i];if(by.has(root)){let [j,z]=by.get(root);eq.push([k,j,r^z])}else by.set(root,[k,r])}
 for(let i=0;i<cap.length;i++)if(cap[i]===1)assert(by.has(comp[i]));
 return eq;
}
let cases=0,checks=0,initialGood=0,initialBad=0,goodToBad=0,mixedOutcome=0,alwaysGood=0,alwaysBad=0;
for(const C of shapes){
 let perms=allPerm(Array.from({length:C.q},(_,i)=>i));
 for(let trial=0;trial<1800;trial++){
  let a=random(C.q),b=(a+1+random(C.q-1))%C.q,m=1+random(6);
  let anchors=C.adj.map(A=>{
   let p=C.q-A.size;
   // Alternate between distinct initial anchors and deliberate duplicates.
   if(trial%3===0)return Array.from({length:p},()=>random(C.q));
   if(trial%3===1){
     let other=Array.from({length:C.q},(_,i)=>i).filter(c=>c!==a&&c!==b);
     let z=perms[random(perms.length)].filter(c=>other.includes(c)).slice(0,Math.max(0,p-2));
     while(z.length<p)z.push(random(2)?a:b);
     return z
   }
   return perms[random(perms.length)].slice(0,p)
  });
  let ids=anchors.map(A=>A.map(c=>c===a||c===b?random(m):-1));
  const eq=xorModel(C,anchors,ids,a,b);let bad=0,initial=null;
  for(let mask=0;mask<(1<<m);mask++){
   let changed=anchors.map((A,v)=>A.map((c,j)=>ids[v][j]>=0&&(mask>>ids[v][j]&1)?a+b-c:c));
   let L=changed.map(A=>Array.from({length:C.q},(_,i)=>i).filter(c=>!A.includes(c)));
   let actual=obstruction(C.q,C,L);
   let predicted=eq!==null&&eq.every(([i,j,c])=>((mask>>i&1)^(mask>>j&1))===c);
   assert.equal(actual,predicted);
   if(mask===0)initial=actual;bad+=+actual;checks++;
  }
  if(initial)initialBad++;else{initialGood++;if(bad)goodToBad++}
  if(bad===0)alwaysGood++;else if(bad===(1<<m))alwaysBad++;else mixedOutcome++;
  cases++;
 }
}
console.log(JSON.stringify({cases,checks,initialGood,initialBad,goodToBad,mixedOutcome,alwaysGood,alwaysBad,passed:true},null,2));
