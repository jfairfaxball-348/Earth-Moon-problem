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

let cases=0,subsetChecks=0,one=0,two=0,robust=0,firstTwo=null;
for(const C of shapes){
 const perms=allPerm(Array.from({length:C.q},(_,i)=>i));
 for(let trial=0;trial<1000;trial++){
  let L=Array.from({length:C.n},()=>[]),pal=[],valid=true;
  for(const B of C.blocks){let r=B.type==='clique'?B.V.length-1:2;
   let cand=perms[random(perms.length)].filter(a=>!B.V.some(v=>L[v].includes(a))).slice(0,r);
   if(cand.length<r){valid=false;break}
   pal.push(cand);for(let v of B.V)L[v].push(...cand)
  }
  if(!valid)continue;
  assert(obstruction(C.q,C,L));
  let a=random(C.q),b=(a+1+random(C.q-1))%C.q;
  let anchors=L.map(l=>Array.from({length:C.q},(_,i)=>i).filter(c=>!l.includes(c)));
  let m=1+random(6);
  let ids=anchors.map(A=>A.map(c=>c===a||c===b?random(m):-1));
  // Build port-forest equality constraints from initial bad assignment.
  const enabled=pal.map(P=>Number(P.includes(a))+Number(P.includes(b))===1);
  const parent=pal.map((_,i)=>i);
  function root(i){while(parent[i]!==i){parent[i]=parent[parent[i]];i=parent[i]}return i}
  function union(i,j){parent[root(i)]=root(j)}
  let eq=[],ports=[];
  for(let v=0;v<C.n;v++){
    const visibleA=L[v].includes(a),visibleB=L[v].includes(b);
    const blocks=C.blocks.map((B,i)=>B.V.includes(v)&&enabled[i]?i:-1).filter(i=>i>=0);
    if(!visibleA&&!visibleB){
      eq.push([ids[v][anchors[v].indexOf(a)],ids[v][anchors[v].indexOf(b)]]);
    } else if(visibleA&&visibleB){
      if(blocks.length===2)union(blocks[0],blocks[1]);
      else assert(blocks.length===0);
    } else {
      assert(blocks.length===1);
      ports.push([blocks[0],ids[v][anchors[v].indexOf(visibleA?b:a)]]);
    }
  }
  let by=new Map();
  for(let [block,k] of ports){let r=root(block);if(by.has(r))eq.push([by.get(r),k]);else by.set(r,k)}
  for(let i=0;i<enabled.length;i++)if(enabled[i])assert(by.has(root(i)));
  let minRepair=Infinity;
  for(let mask=0;mask<(1<<m);mask++){
   let changed=anchors.map((A,v)=>A.map((c,j)=>ids[v][j]>=0&&(mask>>ids[v][j]&1)?a+b-c:c));
   let lists=changed.map(A=>Array.from({length:C.q},(_,i)=>i).filter(c=>!A.includes(c)));
   let actual=obstruction(C.q,C,lists);let predicted=eq.every(([i,j])=>(mask>>i&1)===(mask>>j&1));assert.equal(actual,predicted);
   if(!actual){
    let count=mask.toString(2).replace(/0/g,'').length;
    minRepair=Math.min(minRepair,count)
   }
   subsetChecks++
  }
  assert(minRepair>0);
  assert(minRepair<=1||minRepair===Infinity);
  if(minRepair===1)one++;else if(minRepair===2){two++;if(!firstTwo)firstTwo={q:C.q,blocks:C.blocks,pal,L,a,b,anchors,ids,m}}else robust++;
  cases++
 }
}
console.log(JSON.stringify({cases,subsetChecks,one,two,robust,firstTwo,passed:true},null,2));
