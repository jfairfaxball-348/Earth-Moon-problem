// Independent targeted local check of frozen-arc additive theorem.
// For each actual list assignment find complete coloring difference row span;
// test row activity and additive constraints without assuming transfer formulas.
const assert=require("assert");
function graph(n,e){let a=Array.from({length:n},()=>new Set);for(let [u,v]of e){a[u].add(v);a[v].add(u)}return a}
function cycle(n){return Array.from({length:n},(_,i)=>[i,(i+1)%n])}
function theta(ls){let n=2,e=[];for(let l of ls){let p=0;for(let i=1;i<l;i++){e.push([p,n]);p=n++}e.push([p,1])}return graph(n,e)}
function combinations(q,k){let a=[];for(let x=1;x<1<<q;x++)if(x.toString(2).replace(/0/g,"").length===k)a.push(x);return a}
function analyze(a,L,q){
 let n=a.length,basis=[],pivots=[],base=null,c=Array(n).fill(0),solutions=0,uniform=true;
 function reduce(r){r=r.slice();for(let k=0;k<basis.length;k++){let t=r[pivots[k]];for(let j=0;j<n;j++)r[j]-=t*basis[k][j]}return r}
 function insert(r){r=reduce(r);let j=r.findIndex(v=>Math.abs(v)>1e-7);if(j<0)return;let x=r[j];r=r.map(v=>v/x);basis.push(r);pivots.push(j)}
 function dfs(i){if(i===n){solutions++;if(!base)base=c.slice();else for(let j=0;j<q;j++){let b=1<<j,r=c.map((x,v)=>Number(x===b)-Number(base[v]===b));if(r.reduce((s,x)=>s+x,0)!==0)uniform=false;insert(r)}return}let mask=L[i];for(let j of a[i])if(j<i)mask&=~c[j];while(mask){let b=mask&-mask;mask^=b;c[i]=b;dfs(i+1)}}
 dfs(0);if(!base)return {solutions,active:false,uniform:false};
 const inspan=r=>reduce(r).every(x=>Math.abs(x)<1e-7);
 const unit=i=>Array.from({length:n},(_,j)=>Number(j===i));
 let active=Array.from({length:n},(_,i)=>!inspan(unit(i))).every(Boolean);if(!active)return {solutions,active:false,uniform};
 let arc=a.map((x,v)=>[...x].filter(u=>(L[v]&base[u])&&[...x].filter(w=>base[w]===base[u]).length===1)),incoming=Array.from({length:n},()=>[]);arc.forEach((l,v)=>l.forEach(u=>incoming[u].push(v)));
 let additives=0,t=0,j=0,e=a.reduce((s,x)=>s+x.size,0)/2,tri=0,Z=new Set;
 for(let v=0;v<n;v++){
  let distinct=new Set([...a[v]].map(w=>base[w])),size=L[v].toString(2).replace(/0/g,"").length;
  assert(size<=a[v].size+1);for(let b=0;b<q;b++)if((L[v]&(1<<b))&&base[v]!==1<<b)assert(distinct.has(1<<b),"not frozen");
  if(distinct.size===a[v].size-1)t++;if(size===a[v].size+1)j++;
  let N=[...a[v]],I=incoming[v];
  for(let x=0;x<N.length;x++)for(let y=x+1;y<N.length;y++){
   let r=unit(v);r[N[x]]--;r[N[y]]--;
   if(inspan(r))Z.add(v);
   if(a[N[x]].has(N[y]))tri++;
  }
  for(let x=0;x<I.length;x++)for(let y=x+1;y<I.length;y++)if(!a[I[x]].has(I[y])){
   let r=unit(v);r[I[x]]--;r[I[y]]--;assert(inspan(r),"nonadjacent incoming pair lacks ADD");
   additives++;
  }
 }
 assert(arc.reduce((s,l)=>s+l.length,0)===2*e-n-t+j,"arc count");
 if(tri===0){assert(2*e<=2*n+t-j+Z.size,"triangle-free density");if(uniform)assert(Z.size===0&&2*e<=3*n-2*j)}
 return {solutions,active,uniform,additives,rank:basis.length,Z:Z.size};
}
let seed=83745;function rng(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n}
let shapes=[
 ["C4",graph(4,cycle(4))],["C6",graph(6,cycle(6))],
 ["theta 2,2,3",theta([2,2,3])],["theta 2,3,4",theta([2,3,4])],
 ["K2,3",theta([2,2,2])],["C6 opposite chord",theta([1,3,3])],
 ["diamond",graph(4,cycle(4).concat([[0,2]]))],
 ["C6 same parity chord",graph(6,cycle(6).concat([[0,2]]))],
 ["K4",graph(4,Array.from({length:4},(_,i)=>Array.from({length:i},(_,j)=>[i,j])).flat())],
 ["wheel C4",graph(5,cycle(4).concat([0,1,2,3].map(i=>[i,4])))],
 ["C4 leaf surplus",graph(5,cycle(4).concat([[0,4]]))]
];
let results=[];
for(let[name,a]of shapes){let n=a.length,q=4,L=Array(n),by=a.map(x=>combinations(q,x.size)),total=by.reduce((s,x)=>s*x.length,1),checked=0,withColor=0,active=0,uniform=0,adds=0,example=null;
 function test(){let x=analyze(a,L,q);checked++;if(x.solutions)withColor++;if(x.active){active++;if(x.uniform)uniform++;adds+=x.additives;if(x.additives&&!example)example={lists:L.slice(),x}}}
 if(total<=50000){function visit(i){if(i===n)return test();for(let m of by[i]){L[i]=m;visit(i+1)}}visit(0)}
 else for(let k=0;k<15000;k++){for(let i=0;i<n;i++)L[i]=by[i][rng(by[i].length)];test()}
 results.push({name,checked,withColor,active,uniform,adds,example});
}
console.log(JSON.stringify({results,total:results.reduce((s,x)=>s+x.checked,0),allActive:results.reduce((s,x)=>s+x.active,0),uniform:results.reduce((s,x)=>s+x.uniform,0),additiveChecks:results.reduce((s,x)=>s+x.adds,0),status:"passed"},null,2));