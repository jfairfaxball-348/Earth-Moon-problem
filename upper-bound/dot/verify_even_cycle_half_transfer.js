// Independent local test of the all-length even-cycle transfer lemma.
"use strict";
function rank(A){
 A=A.map(x=>x.slice());let r=0,n=A[0]?.length||0;
 for(let j=0;j<n&&r<A.length;j++){
  let i=r;while(i<A.length&&Math.abs(A[i][j])<1e-9)i++;
  if(i===A.length)continue;[A[i],A[r]]=[A[r],A[i]];
  const p=A[r][j];for(let k=j;k<n;k++)A[r][k]/=p;
  for(let u=r+1;u<A.length;u++){const q=A[u][j];if(!q)continue;for(let k=j;k<n;k++)A[u][k]-=q*A[r][k]}
  r++;
 }return r;
}
function sols(L){
 let a=[],out=[];
 function dfs(i){if(i===L.length){if(a[0]!==a[a.length-1])out.push(a.slice());return}
 for(const c of L[i])if(i===0||a[i-1]!==c){a[i]=c;dfs(i+1);a.length=i}}
 dfs(0);return out;
}
function same(a,b){return a[0]===b[0]&&a[1]===b[1]}
function verify(L,palette){
 const n=L.length,S=sols(L);
 if(!S.length)throw Error("even cycle uncolorable");
 const base=S[0], A=[L.map((x,i)=>i%2?-1:1)];
 for(let i=1;i<S.length;i++)for(let c=0;c<palette;c++){
  let row=L.map((x,j)=>+(S[i][j]===c)-+(base[j]===c));if(row.some(Boolean))A.push(row);
 }
 const r=rank(A);
 for(let c=0;c<palette;c++){
  const row=L.map((x,j)=>2*+(base[j]===c)-+x.includes(c));
  if(rank([...A,row])!==r)throw Error("half transfer false "+JSON.stringify({L,S,row}));
 }
 // Independently verify combinatorial run claim.
 if(!L.every(v=>same(v,L[0]))){
  const start=L.findIndex((v,i)=>!same(v,L[(i+n-1)%n])),runs=[];let run=[];
  for(let k=0;k<n;k++){let i=(start+k)%n;if(run.length&&!same(L[i],L[run[run.length-1]])){runs.push(run);run=[]}run.push(i)}runs.push(run);
  const masks=S.map(sol=>runs.reduce((m,R,j)=>m+((sol[R[0]]===L[R[0]][1])?2**j:0),0)),ms=new Set(masks),all=2**runs.length-1;
  const complement=masks.some(m=>ms.has(all^m));
  if(!complement){
    let forced=0;
    for(let j=0;j<runs.length;j++){
     const b=2**j,can0=masks.some(m=>!(m&b)),can1=masks.some(m=>m&b);
     if(!can0||!can1)forced++;
     else if(!masks.some(m=>ms.has(m^b)))throw Error("unforced run never independently flippable "+JSON.stringify({L,runs,masks,j}));
    }
    if(forced>1)throw Error("multiple forced runs "+JSON.stringify({L,runs,masks}));
  }
 }
 return S.length;
}
function enumerate(n,p){
 let pairs=[];for(let i=0;i<p;i++)for(let j=i+1;j<p;j++)pairs.push([i,j]);
 let L=[],count=0,solutions=0;
 function dfs(i){if(i===n){count++;solutions+=verify(L,p);return}for(const pair of pairs){L[i]=pair;dfs(i+1)}}
 dfs(0);return {n,palette:p,count,solutions};
}
let seed=0xa5f301c4;
function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
const random=[];
for(const n of [8,10,12,14]){
 let count=0,S=0;for(let i=0;i<250;i++){
  const L=[];let last=[0,1];
  for(let j=0;j<n;j++){
   if(j&&rand(4)===0)L.push(last.slice());
   else{const a=rand(4),b=(a+1+rand(3))%4;last=[Math.min(a,b),Math.max(a,b)];L.push(last)}
  }
  S+=verify(L,4);count++;
 }
 random.push({n,palette:4,count,solutions:S});
}
console.log(JSON.stringify({exhaustive:[enumerate(4,4),enumerate(6,4),enumerate(8,3)],random,allPassed:true},null,2));