// Local actual-coloring audit of one-spare degree+1 rainbow classification.
// Fixed graph shapes, no Earth-Moon order enumeration.
// Independent direct test of the actual rainbow-lock palette theorem.
// No Earth-Moon candidate generation; only small fixed graph shapes and local lists.
const assert=require("assert");
function graph(n,e){let a=Array.from({length:n},()=>new Set);for(let [u,v] of e){a[u].add(v);a[v].add(u)}return a}
function cycle(n){return Array.from({length:n},(_,i)=>[i,(i+1)%n])}
function theta(ls){let n=2,e=[];for(let l of ls){let v=0;for(let i=1;i<l;i++){e.push([v,n]);v=n++}e.push([v,1])}return graph(n,e)}
function comb(xs,k){let a=[];function go(i,z){if(z.length===k){a.push(z.slice());return}for(let j=i;j<=xs.length-(k-z.length);j++){z.push(xs[j]);go(j+1,z);z.pop()}}go(0,[]);return a}
function rainbow(a,L){
 // Independent brute-force check of every possible proper coloring, stopping
 // as soon as a repeated label is seen in a complete proper coloring.
 const n=a.length,ord=Array.from({length:n},(_,i)=>i).sort((u,v)=>L[u].length-L[v].length||a[v].size-a[u].size),c=Array(n).fill(-1);let first=null,dup=false;
 function dfs(i){if(dup)return;if(i===n){if(first===null)first=c.slice();if(new Set(c).size<n)dup=true;return}let v=ord[i];for(let k of L[v]){if([...a[v]].some(u=>c[u]===k))continue;c[v]=k;dfs(i+1);c[v]=-1;if(dup)return}}
 dfs(0);return {first,allRainbow:!!first&&!dup}
}

function components(a,S,skipEdge=null){let todo=new Set(S),out=[];while(todo.size){let u=todo.values().next().value,P=[u];todo.delete(u);for(let i=0;i<P.length;i++)for(let v of a[P[i]])if(todo.has(v)&&(!skipEdge||!(P[i]===skipEdge[0]&&v===skipEdge[1]||P[i]===skipEdge[1]&&v===skipEdge[0]))){todo.delete(v);P.push(v)}out.push(P)}return out}
function clique(a,S){return S.every((u,i)=>S.slice(i+1).every(v=>a[u].has(v)))}
function type(a){
 let n=a.length,C=components(a,Array.from({length:n},(_,i)=>i)),bad=C.filter(S=>!clique(a,S));if(bad.length>1)return "forbidden";
 if(!bad.length)return "cliques";let S=bad[0],kind="forbidden";
 for(let u of S)for(let v of a[u])if(S.includes(v)&&u<v){let P=components(a,S,[u,v]);if(P.length===2&&P.every(Q=>clique(a,Q)))kind="bridge"}
 for(let u of S){let P=components(a,S.filter(v=>v!==u));if(P.length===2&&P.every(Q=>clique(a,Q)&&Q.every(v=>a[u].has(v))))kind="shared"}
 return kind;
}
let shapes=[["P3",graph(3,[[0,1],[1,2]])],["P4",graph(4,[[0,1],[1,2],[2,3]])],["P5",graph(5,[[0,1],[1,2],[2,3],[3,4]])],
 ["claw",graph(4,[[0,1],[0,2],[0,3]])],["2P3",graph(6,[[0,1],[1,2],[3,4],[4,5]])],
 ["C4",graph(4,cycle(4))],["C5",graph(5,cycle(5))],["diamond",graph(4,cycle(4).concat([[0,2]]))],
 ["K4",graph(4,Array.from({length:4},(_,i)=>Array.from({length:i},(_,j)=>[i,j])).flat())],
 ["two triangles bridge",graph(6,cycle(3).concat(cycle(3).map(([u,v])=>[u+3,v+3]),[[0,3]]))],
 ["two triangles shared",graph(5,cycle(3).concat(cycle(3).map(([u,v])=>[u?u+2:0,v?v+2:0])))],
 ["triangular prism",graph(6,cycle(3).concat(cycle(3).map(([u,v])=>[u+3,v+3]),[[0,3],[1,4],[2,5]]))],
 ["K2,3",theta([2,2,2])],["triangle+P3",graph(6,cycle(3).concat([[3,4],[4,5]]))],
 ["two K4 joined",graph(8,Array.from({length:4},(_,i)=>Array.from({length:i},(_,j)=>[i,j])).flat().concat(Array.from({length:4},(_,i)=>Array.from({length:i},(_,j)=>[i+4,j+4])).flat(),[[0,4]]))]];
let results=[];
for(let[name,a]of shapes){let n=a.length,L=Array(n),choices=a.map((N,v)=>{let all=[...N,n];return [all,...all.map((_,j)=>all.filter((_,i)=>i!==j))].map(x=>[v,...x])}),checked=0,locks=0,withSurplus=0,kind=type(a);
 function test(){checked++;let r=rainbow(a,L);assert(r.first);if(!r.allRainbow)return;
 locks++;assert(kind!=="forbidden","classification counterexample "+name+" "+JSON.stringify(L));
 let S=L.map((x,i)=>x.length>=a[i].size+2?i:-1).filter(i=>i>=0);if(S.length){withSurplus++;assert(clique(a,S));if(kind==="bridge")assert(!S.length);if(kind==="shared"){assert(S.length<=1);let P=components(a,Array.from({length:n},(_,i)=>i).filter(i=>i!==S[0]));assert(P.length>=2)}}
 }
 let total=choices.reduce((s,x)=>s*x.length,1);
 if(total<=150000){function go(i){if(i===n)return test();for(let l of choices[i]){L[i]=l;go(i+1)}}go(0)}
 else{let seed=1826;for(let k=0;k<30000;k++){for(let i=0;i<n;i++){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;L[i]=choices[i][(seed>>>0)%choices[i].length]}test()}}
 results.push({name,type:kind,checked,locks,withSurplus});
}
console.log(JSON.stringify({results,total:results.reduce((s,x)=>s+x.checked,0),locks:results.reduce((s,x)=>s+x.locks,0),status:"passed"},null,2));