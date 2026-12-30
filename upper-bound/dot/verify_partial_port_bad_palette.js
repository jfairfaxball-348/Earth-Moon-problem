// Targeted local check of partial-port Gallai bad-color theorem, by direct list DFS
// and independent ternary incidence search (not any biplanar graph-order search).
const assert=require("assert");
function graph(blocks){let n=Math.max(...blocks.flat())+1,a=Array.from({length:n},()=>new Set);for(let B of blocks){if(B.length===5){for(let i=0;i<5;i++){let u=B[i],v=B[(i+1)%5];a[u].add(v);a[v].add(u)}}else for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){a[B[i]].add(B[j]);a[B[j]].add(B[i])}}return a}
function combos(q,k){let a=[];for(let b=1;b<1<<q;b++)if(b.toString(2).replace(/0/g,"").length===k)a.push(b);return a}
function colorable(a,L,P,c){let n=a.length,lists=L.map((x,i)=>P.has(i)?x&~c:x),order=Array.from({length:n},(_,i)=>i).sort((u,v)=>lists[u].toString(2).replace(/0/g,"").length-lists[v].toString(2).replace(/0/g,"").length),colors=Array(n).fill(0);
 function go(i){if(i===n)return true;let v=order[i],choices=lists[v];for(let u of a[v])choices&=~colors[u];while(choices){let b=choices&-choices;choices^=b;colors[v]=b;if(go(i+1))return true;colors[v]=0}return false}return go(0)}
function gamma(blocks,n,P){let x=Array(blocks.length).fill(0),count=0,ans=null;
 function go(i){if(i===x.length){let y=Array(n).fill(0);for(let j=0;j<x.length;j++)for(let v of blocks[j])y[v]+=x[j];if(y.every((v,k)=>v===Number(P.has(k)))){count++;ans=x.slice()}return}for(let c of [-1,0,1]){x[i]=c;go(i+1)}}go(0);assert(count<=1);return ans}
let seed=0x728abc;function rng(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
const shapes=[
 ["edge",[[0,1]]],["path4",[[0,1],[1,2],[2,3]]],["path5",[[0,1],[1,2],[2,3],[3,4]]],["star4",[[0,1],[0,2],[0,3]]],
 ["triangle",[[0,1,2]]],["K4",[[0,1,2,3]]],["triangle+edge",[[0,1,2],[2,3]]],
 ["two triangle bridge",[[0,1,2],[2,3],[3,4,5]]],["two triangle shared",[[0,1,2],[2,3,4]]],
 ["C5",[[0,1,2,3,4]]],["C5+edge",[[0,1,2,3,4],[4,5]]],
 ["three triangle chain",[[0,1,2],[2,3,4],[4,5,6]]]
];
let results=[];
for(let[name,blocks]of shapes){let a=graph(blocks),n=a.length,checks=6000,locks=0,multi=0,bad3=0;let all=Array.from({length:n},(_,i)=>i);
 for(let k=0;k<checks;k++){
  let P=new Set;while(P.size<1+rng(Math.min(4,n)))P.add(rng(n));if(!P.size)P.add(rng(n));let q=Math.max(4,...a.map((N,v)=>N.size+Number(P.has(v))))+1,L=a.map((N,v)=>{let C=combos(q,N.size+Number(P.has(v)));return C[rng(C.length)]});
  let bad=[];for(let c=1;c<(1<<q);c*=2)if(!colorable(a,L,P,c))bad.push(c);
  // K with one port/list surplus always colorable before deletion, bad color
  // must be present in every port; independent oracle.
  for(let c of bad)assert([...P].every(v=>L[v]&c));
  if(!bad.length)continue;locks++;if(bad.length>=2){multi++;let g=gamma(blocks,n,P);assert(g,"no port span");let min=Math.min(...blocks.filter((_,i)=>g[i]===1).map(B=>B.length===5?2:B.length-1));assert(bad.length<=min+1);if(bad.length>=3)bad3++}
 }
 results.push({name,checks,locks,multi,bad3})
}
function exactCase(name,blocks,ports,L,q,expected){let a=graph(blocks),P=new Set(ports),bad=[];for(let c=1;c<1<<q;c*=2)if(!colorable(a,L,P,c))bad.push(c);assert(bad.length===expected,name);return{name,bad:bad.length,gamma:gamma(blocks,a.length,P)}}
let positive=[
 exactCase("odd bridge path endpoints",[[0,1],[1,2],[2,3]],[0,3],[3,3,3,3],2,2),
 exactCase("K4 all ports",[[0,1,2,3]],[0,1,2,3],[15,15,15,15],4,4),
 exactCase("two triangles negative bridge",[[0,1,2],[2,3],[3,4,5]],[0,1,4,5],[7,7,7,7,7,7],3,3)
];
console.log(JSON.stringify({results,positive,total:results.reduce((s,x)=>s+x.checks,0),multi:results.reduce((s,x)=>s+x.multi,0),status:"passed"},null,2));