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
let totalCases=0,totalPermutations=0,mixedCases=0,allBad=0,partialBad=0,maxBadFraction=0;
for(let C of shapes){
 const perms=allPerm(Array.from({length:C.q},(_,i)=>i));
 for(let trial=0;trial<220;trial++){
  let F=[],K=[];
  for(let v=0;v<C.n;v++){let p=C.q-C.adj[v].size;let r=random(p+1);
   // Distinct colors within each group, overlapping labels across groups allowed.
   F.push(perms[random(perms.length)].slice(0,p-r));K.push(perms[random(perms.length)].slice(0,r))
  }
  let mixed=F.some(a=>a.length)&&K.some(a=>a.length);if(mixed)mixedCases++;
  let R=matrix(C,F,K),bad=0;
  for(let pi of perms){
   let predicted=pi.every((a,b)=>R[a][b]);
   let L=F.map((f,v)=>Array.from({length:C.q},(_,a)=>a).filter(a=>!f.includes(a)&&!K[v].some(b=>pi[b]===a)));
   let actual=obstruction(C.q,C,L);assert.equal(predicted,actual);
   bad+=+actual;totalPermutations++
  }
  if(bad===perms.length){allBad++;assert(!mixed)}
  if(bad>0&&bad<perms.length)partialBad++;
  if(mixed){assert(bad/perms.length<=1-1/C.q+1e-9);maxBadFraction=Math.max(maxBadFraction,bad/perms.length)}
  totalCases++
 }
}
console.log(JSON.stringify({totalCases,totalPermutations,mixedCases,allBad,partialBad,maxBadFraction,passed:true},null,2));
