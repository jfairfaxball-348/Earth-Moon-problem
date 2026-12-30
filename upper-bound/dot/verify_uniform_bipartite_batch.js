// Local theorem audit, not an Earth-Moon graph-order search.
// Node: node verify_uniform_bipartite_batch.js
const assert=require("assert");
function subsets(q,k){let ans=[];for(let x=1;x<1<<q;x++){let t=x,n=0;while(t){t&=t-1;n++}if(n===k)ans.push(x)}return ans}
function graph(n,edges){let a=Array.from({length:n},()=>[]);for(let [u,v] of edges){a[u].push(v);a[v].push(u)}return a}
function theta(ls){let n=2,e=[];for(let l of ls){let prev=0;for(let i=1;i<l;i++){e.push([prev,n]);prev=n++}e.push([prev,1])}return graph(n,e)}
function cycle(n){return Array.from({length:n},(_,i)=>[i,(i+1)%n])}
function dumbbell(n,m,l){let e=cycle(n).concat(cycle(m).map(([u,v])=>[u+n,v+n]));let next=n+m,prev=0;for(let i=1;i<l;i++){e.push([prev,next]);prev=next++}e.push([prev,n]);return graph(next,e)}
function figure(n,m){let e=cycle(n).concat(cycle(m).map(([u,v])=>[u?u+n-1:0,v?v+n-1:0]));return graph(n+m-1,e)}
function invariant(adj,L,weights,q){
 let colors=Array(L.length).fill(0),first=null,changed=false,proper=0;
 function search(i){
  if(changed)return;
  if(i===L.length){proper++;let key=Array(q).fill(0);for(let k=0;k<colors.length;k++)key[31-Math.clz32(colors[k])]+=weights[k];key=key.join(",");if(first===null)first=key;else if(first!==key)changed=true;return}
  let choices=L[i];for(let j of adj[i])if(j<i)choices&=~colors[j];
  while(choices&&!changed){let b=choices&-choices;choices^=b;colors[i]=b;search(i+1)}
 }
 search(0);return {proper,constant:proper>0&&!changed};
}
let seed=0x6239289;
function rng(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
function auditGraph(name,a,q,exhaustiveLimit,samples){
 let by=a.map(x=>subsets(q,x.length)),L=Array(a.length),total=by.reduce((p,x)=>p*x.length,1),checked=0;
 function test(){const r=invariant(a,L,Array(L.length).fill(1),q);assert(r.proper>0, name+" no coloring "+L);assert(!r.constant,name+" constant "+L);checked++}
 if(total<=exhaustiveLimit){function visit(i){if(i===L.length)return test();for(let x of by[i]){L[i]=x;visit(i+1)}}visit(0)}
 else for(let i=0;i<samples;i++){for(let j=0;j<L.length;j++)L[j]=by[j][rng(by[j].length)];test()}
 return {name,vertices:a.length,checked,mode:total<=exhaustiveLimit?"exhaustive":"random",palette:q};
}
function pathAudit(n,q){let a=graph(n,Array.from({length:n-1},(_,i)=>[i,i+1])),L=Array(n),pairs=subsets(q,2),w=Array(n).fill(2);w[0]=w[n-1]=1;let checked=0,constant=0;
 function visit(i){if(i===n){let r=invariant(a,L,w,q);assert(r.proper>0);if(r.constant){constant++;assert(L.every(x=>x===L[0]),"nonuniform path counterexample")}checked++;return}for(let x of pairs){L[i]=x;visit(i+1)}}
 visit(0);return {n,checked,constant};}
let paths=[2,3,4,5,6,7].map(n=>pathAudit(n,4));
let graphs=[
 auditGraph("K2,3",theta([2,2,2]),5,100000,2000),
 auditGraph("C6+opposite chord",theta([1,3,3]),4,100000,2000),
 auditGraph("even theta 2/2/4",theta([2,2,4]),4,100000,3000),
 auditGraph("odd theta 3/3/3",theta([3,3,3]),5,100000,6000),
 auditGraph("even theta 4/6/8",theta([4,6,8]),5,100000,3000),
 auditGraph("odd theta 3/5/9",theta([3,5,9]),5,100000,3000),
 auditGraph("dumbbell C4/C4 bridge1",dumbbell(4,4,1),4,100000,6000),
 auditGraph("dumbbell C4/C6 bridge5",dumbbell(4,6,5),5,100000,3000),
 auditGraph("figure8 C4/C4",figure(4,4),4,100000,6000),
 auditGraph("figure8 C6/C8",figure(6,8),5,100000,3000)
];
console.log(JSON.stringify({paths,graphs,pathTotal:paths.reduce((s,x)=>s+x.checked,0),graphTotal:graphs.reduce((s,x)=>s+x.checked,0),status:"passed"},null,2));