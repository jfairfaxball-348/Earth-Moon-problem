// Direct independent deficit-palette audit, no graph-order search.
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

function assess(a,L,f,delta){
 let n=a.length,e=a.reduce((s,x)=>s+x.size,0)/2,colors=new Set(L.flat()),q=colors.size,s=q-n,free=new Set([...colors].filter(c=>!f.includes(c))),changed=true;
 while(changed){changed=false;for(let v=0;v<n;v++)if(!free.has(f[v])&&L[v].some(x=>free.has(x))){free.add(f[v]);changed=true}}
 let F=new Set(Array.from({length:n},(_,i)=>i).filter(v=>free.has(f[v]))),tri=[0,0,0,0],omega=2,DT=0,DF=0;
 for(let i=0;i<n;i++){if(F.has(i))DF+=delta[i];else DT+=delta[i];for(let j=i+1;j<n;j++)if(a[i].has(j))for(let k=j+1;k<n;k++)if(a[i].has(k)&&a[j].has(k))tri[Number(F.has(i))+Number(F.has(j))+Number(F.has(k))]++}
 for(let mask=1;mask<1<<n;mask++){let S=Array.from({length:n},(_,i)=>i).filter(i=>mask>>i&1);if(S.length>omega&&S.every((v,i)=>S.slice(i+1).every(w=>a[v].has(w))))omega=S.length}
 assert(2*e<=2*q+2*DT+DF+3*tri[0]+2*tri[1]+3*tri[3]+(omega-2)*s,"DEF charge violated")
 return {q,e,DT,DF,tri};
}
let seed=0x9249ca;function rng(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
let shapes=[["C4",graph(4,cycle(4))],["C5",graph(5,cycle(5))],["K23",theta([2,2,2])],["K33",graph(6,[0,1,2].flatMap(i=>[3,4,5].map(j=>[i,j])))],["theta odd",theta([2,3,4])],["diamond",graph(4,cycle(4).concat([[0,2]]))],["C6 same parity chord",graph(6,cycle(6).concat([[0,2]]))],["K4",graph(4,Array.from({length:4},(_,i)=>Array.from({length:i},(_,j)=>[i,j])).flat())],["wheel4",graph(5,cycle(4).concat([0,1,2,3].map(i=>[i,4])))],["C4 leaf",graph(5,cycle(4).concat([[0,4]]))]];
let results=[];
for(let[name,a]of shapes){let n=a.length,L=Array(n),delta=Array(n),choice=a.map((N,v)=>Array.from({length:Math.max(1,N.size)},(_,i)=>comb([...N,n,n+1],Math.max(0,N.size-1-i)).map(z=>[v,...z]))),checks=20000,locks=0,defLocks=0,tight=0;
 for(let k=0;k<checks;k++){
  for(let v=0;v<n;v++){let j=rng(choice[v].length);let c=choice[v][j];L[v]=c[rng(c.length)];delta[v]=Math.max(0,a[v].size-L[v].length)}
  let r=rainbow(a,L);assert(r.first);if(!r.allRainbow)continue;locks++;if(delta.some(Boolean))defLocks++;
  let z=assess(a,L,r.first,delta);if(z.e>z.q)tight++;
 }
 results.push({name,checks,locks,defLocks,edgesAbovePalette:tight});
}
console.log(JSON.stringify({results,checks:results.reduce((s,x)=>s+x.checks,0),locks:results.reduce((s,x)=>s+x.locks,0),defLocks:results.reduce((s,x)=>s+x.defLocks,0),status:"passed"},null,2));