function go(n,budget,alphaCap=6){
let totals={layouts:0,initial:0,nodes:0,sol:null,byR:{}};
const pop=x=>{let c=0;while(x){x&=x-1;c++}return c};
for(let r=Math.ceil(n*n/(2*budget+n));r<=alphaCap;r++){
 const s=n-r,fullI=(1<<r)-1,fullN=(1<<n)-1;let stats={layouts:0,nodes:0};totals.byR[r]=stats;
 // independent sets of size r+1 for Hall max test (r chosen max).
 const indMasks=[];for(let mask=0;mask<=fullN;mask++)if(pop(mask)===r+1)indMasks.push(mask);
 function solveRows(rows,mand,cross,mandCount){
  stats.layouts++;totals.layouts++;
  let adj=Array(n).fill(0);
  for(let u=0;u<s;u++){let m=rows[u];for(let v=0;v<r;v++)if(m>>v&1){adj[r+u]|=1<<v;adj[v]|=1<<(r+u)}for(let w=0;w<u;w++)if(mand[u]>>w&1){adj[r+u]|=1<<(r+w);adj[r+w]|=1<<(r+u)}}
  // only free edges within O; any forbidden motif or large independent set gives mandatory branch.
  let memo=new Set;
  function dfs(e,k){
   stats.nodes++;totals.nodes++;
   if(e>budget)return false;
   let key=adj.slice(r).map(z=>z>>r).join(',');
   if(memo.has(key))return false;memo.add(key);
   let best=null;
   function requireOn(mask){
    let vs=[];for(let v=r;v<n;v++)if(mask>>v&1)vs.push(v);
    let pairs=[];
    for(let i=0;i<vs.length;i++)for(let j=i+1;j<vs.length;j++)if(!(adj[vs[i]]>>vs[j]&1))pairs.push([vs[i],vs[j]]);
    if(best===null||pairs.length<best.length)best=pairs;
   }
   let E=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(adj[a]>>b&1)E.push([a,b]);
   for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++){
    let [a,b]=E[i],[c,d]=E[j],mask=(1<<a)|(1<<b)|(1<<c)|(1<<d);
    if(pop(mask)!==4||((adj[a]|adj[b])&((1<<c)|(1<<d))))continue;
    let others=fullN & ~mask & ~(adj[a]|adj[b]|adj[c]|adj[d]);
    while(others){let bit=others&-others;others^=bit;requireOn(mask|bit);if(!best.length)return false;}
   }
   for(let mask of indMasks){let x=mask,yes=true;while(x){let bit=x&-x;x^=bit;let v=31-Math.clz32(bit);if(adj[v]&x){yes=false;break}}if(yes){requireOn(mask);if(!best.length)return false}}
   if(best===null){totals.sol={r,rows,adj:adj.slice(),edges:e};return true}
   if(e===budget)return false;
   for(let [u,v] of best){adj[u]|=1<<v;adj[v]|=1<<u;if(dfs(e+1,k+1))return true;adj[u]^=1<<v;adj[v]^=1<<u}
   return false;
  }
  return dfs(cross+mandCount,0);
 }
 function gen(rows,parts,cross,mand,mandCount,lastSize){
  const i=rows.length;if(cross+mandCount+(s-i)*lastSize>budget)return false;
  if(i===s)return solveRows(rows,mand,cross,mandCount);
  // choose k vertices in each current equivalence class of independent-set columns
  function choose(j,mask,size,newParts){
   if(cross+size+mandCount+(s-i-1)*Math.max(lastSize,size)>budget)return false;
   if(j===parts.length){
    if(size<lastSize||size===0)return false;
    let forced=0;
    for(let v=0;v<i;v++){
     let a=rows[v],A=a&~mask,B=mask&~a;
     if((A&&B&&(a|mask)!==fullI)||pop(a|mask)<2)forced|=1<<v;
    }
    let mc=mandCount+pop(forced);
    if(cross+size+mc+(s-i-1)*size>budget)return false;
    return gen(rows.concat(mask),newParts,cross+size,mand.concat(forced),mc,size)
   }
   let p=parts[j];for(let k=0;k<=p.length;k++){
    let m=mask;for(let x=0;x<k;x++)m|=1<<p[x];
    let pp=newParts.slice();if(k)pp.push(p.slice(0,k));if(k<p.length)pp.push(p.slice(k));
    if(choose(j+1,m,size+k,pp))return true
   }return false;
  }
  return choose(0,0,0,[])
 }
 if(gen([], [Array.from({length:r},(_,i)=>i)],0,[],0,1))return totals;
}
return totals;
}
for(const [n,e] of [[10,8],[11,12],[12,17]])console.log(JSON.stringify({n,e,...go(n,e)}));