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
function stats(a,L,f){
 let n=a.length,e=a.reduce((s,x)=>s+x.size,0)/2,colors=new Set(L.flat()),q=colors.size,s=q-n,used=new Set(f),free=new Set([...colors].filter(c=>!used.has(c))),owner=new Map(f.map((x,i)=>[x,i]));
 let changed=true;while(changed){changed=false;for(let v=0;v<n;v++)if(!free.has(f[v])&&L[v].some(x=>free.has(x))){free.add(f[v]);changed=true}}
 let F=new Set(Array.from({length:n},(_,i)=>i).filter(v=>free.has(f[v]))),T=new Set(Array.from({length:n},(_,i)=>i).filter(v=>!F.has(v))),tri=[0,0,0,0],omega=2;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(a[i].has(j))for(let k=j+1;k<n;k++)if(a[i].has(k)&&a[j].has(k))tri[Number(F.has(i))+Number(F.has(j))+Number(F.has(k))]++;
 for(let mask=1;mask<1<<n;mask++){let S=Array.from({length:n},(_,i)=>i).filter(i=>mask>>i&1);if(S.length>omega&&S.every((v,i)=>S.slice(i+1).every(w=>a[v].has(w))))omega=S.length}
 let rhs2=2*q+3*tri[0]+2*tri[1]+3*tri[3]+(omega-2)*s;
 assert(2*e<=rhs2,"triangle charge violated");
 if(!tri.some(Boolean))assert(e<=q,"triangle-free palette charge violated");
 // Check detailed intermediate structural statements on independently found rainbow lock.
 for(let c of free){let S=L.map((l,i)=>l.includes(c)?i:-1).filter(i=>i>=0);assert(S.every((v,i)=>S.slice(i+1).every(w=>a[v].has(w))))}
 for(let v of T){assert(L[v].every(c=>!free.has(c)));let k=[...a[v]].filter(w=>F.has(w)).length;assert(k<=1);let I=[...a[v]].filter(w=>T.has(w)&&L[w].includes(f[v]));assert(I.every((u,i)=>I.slice(i+1).every(w=>a[u].has(w))))}
 return {q,e,s,tri,rhs2,free:F.size,nonfree:T.size};
}
let seed=0x28543914;
function rng(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
function audit(name,a,spare,limit,samples){
 let n=a.length,choices=a.map((x,v)=>comb([...x,...Array.from({length:spare},(_,i)=>n+i)],x.size-1).map(z=>[v,...z])),total=choices.reduce((z,c)=>z*c.length,1),L=Array(n),checks=0,locks=0,tight=0,nonfreeLocks=0,example=null;
 function test(){checks++;let r=rainbow(a,L);assert(r.first,"fixed baseline should be proper");if(!r.allRainbow)return;locks++;let z=stats(a,L,r.first);if(z.q===z.e)tight++;if(z.nonfree)nonfreeLocks++;if(!example)example={lists:L.map(l=>l.slice()),z};}
 if(total<=limit){function visit(i){if(i===n)return test();for(let l of choices[i]){L[i]=l;visit(i+1)}}visit(0)}
 else for(let j=0;j<samples;j++){for(let v=0;v<n;v++)L[v]=choices[v][rng(choices[v].length)];test()}
 return {name,n,checks,locks,tight,nonfreeLocks,mode:total<=limit?"exhaustive":"random",example}
}
let cases=[
 ["C4",graph(4,cycle(4))],["C5",graph(5,cycle(5))],
 ["C6",graph(6,cycle(6))],["K2,3",theta([2,2,2])],["theta 1/3/3",theta([1,3,3])],
 ["theta odd-girth 2/3/4",theta([2,3,4])],
 ["K3,3",graph(6,[0,1,2].flatMap(i=>[3,4,5].map(j=>[i,j])))],
 ["diamond",graph(4,cycle(4).concat([[0,2]]))],
 ["C6 same-parity chord",graph(6,cycle(6).concat([[0,2]]))],
 ["K4",graph(4,Array.from({length:4},(_,i)=>Array.from({length:i},(_,j)=>[i,j])).flat())],
 ["wheel C4",graph(5,cycle(4).concat([0,1,2,3].map(i=>[i,4])))],
 ["C5+C4 figure8",graph(8,cycle(5).concat(cycle(4).map(([u,v])=>[u?u+4:0,v?v+4:0])))],
 ["C4+C4 dumbbell",graph(8,cycle(4).concat(cycle(4).map(([u,v])=>[u+4,v+4]),[[0,4]]))],
 ["two C3 join edge",graph(6,cycle(3).concat(cycle(3).map(([u,v])=>[u+3,v+3]),[[0,3]]))]
];
let result=cases.map(([name,a])=>audit(name,a,2,20000,5000)),edgeLabels=[];
for(let [name,a] of cases){
 let L=a.map(()=>[]),label=0;
 for(let u=0;u<a.length;u++)for(let v of a[u])if(u<v){L[u].push(label);L[v].push(label++)}
 let r=rainbow(a,L);assert(r.allRainbow,"edge-label sharpness input");
 let z=stats(a,L,r.first);assert(z.q===z.e);edgeLabels.push({name,...z});
}
console.log(JSON.stringify({cases:result,edgeLabels,totalCases:result.reduce((s,r)=>s+r.checks,0),totalLocks:result.reduce((s,r)=>s+r.locks,0),totalNonfree:result.reduce((s,r)=>s+r.nonfreeLocks,0),status:"passed"},null,2));