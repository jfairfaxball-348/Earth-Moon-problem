// Probe only existing P29 controls for minimum-rank structure and layer-linked root-component pairs.
// Usage: node probe_minimum_rank_links.js gallai_bootstrap_controls.json bootstrap_P29_controls.json
const fs=require('fs');
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
function layer(input){let s=input.trim();if(s[0]!==':')throw Error('sparse6');const c=Array.from(s.slice(1),ch=>ch.charCodeAt(0)-63);let p=0;function get(k){if(p+k>6*c.length)return null;let v=0;while(k--){v=2*v+((c[Math.floor(p/6)]>>(5-p%6))&1);p++}return v}let n=get(6);if(n===63)n=get(18);let k=1;while(2**k<n)k++;let v=0,edges=[];while(p+1+k<=6*c.length){if(get(1))v++;let x=get(k);if(v>=n||x>=n)break;if(x>v)v=x;else if(x<v)edges.push([v,x]);else throw Error('loop')}return {n,edges}}
function makeGraph(layers){let l=layers.map(layer);let n=l[0].n;let A=l.map(L=>{if(L.n!==n)throw Error('order');let a=Array.from({length:n},()=>new Set);for(let [u,v] of L.edges){a[u].add(v);a[v].add(u)}return a});let G=Array.from({length:n},(_,i)=>new Set([...A[0][i],...A[1][i]]));return {n,A,G}}
function exactRank(G){
 const n=G.length,S=n,T=n+1,N=n+2,H=Array.from({length:N},()=>[]);
 function add(u,v,cap,cost){let e={v,cap,cost,rev:H[v].length},r={v:u,cap:0,cost:-cost,rev:H[u].length};H[u].push(e);H[v].push(r);return e}
 const edges=[],root=[],demand=[];let need=0;
 for(let u=0;u<n;u++){let b=12-G[u].size;if(b>0){if(b!==1)throw Error('control degree<11');root.push([u,add(S,u,1,0)])}else if(b<0){need-=b;demand.push([u,add(u,T,-b,0)])}for(let v of G[u])if(u<v){edges.push([u,v,add(u,v,1,1),add(v,u,1,1)])}}
 let flow=0,cost=0;
 while(flow<need){let ds=Array(N).fill(Infinity),pv=Array(N).fill(-1),pe=Array(N).fill(-1),inq=Array(N).fill(false),q=[S];ds[S]=0;inq[S]=true;
  for(let k=0;k<q.length;k++){let u=q[k];inq[u]=false;for(let i=0;i<H[u].length;i++){let e=H[u][i];if(e.cap&&ds[e.v]>ds[u]+e.cost){ds[e.v]=ds[u]+e.cost;pv[e.v]=u;pe[e.v]=i;if(!inq[e.v]){inq[e.v]=true;q.push(e.v)}}}}
  if(!Number.isFinite(ds[T]))throw Error('flow infeasible');
  for(let v=T;v!==S;v=pv[v]){let u=pv[v],e=H[u][pe[v]];e.cap--;H[v][e.rev].cap++}
  flow++;cost+=ds[T]
 }
 let unused=root.filter(([u,e])=>e.cap===1).map(([u])=>u),z=Array(n).fill(Infinity);for(let u of unused)z[u]=0;
 // Constraint arc u->v of cost c means z_v <= z_u+c.
 let con=[];for(let [u,v,e,f] of edges){let a=1-e.cap,b=1-f.cap;if(a&&b)throw Error('opposite flow');if(a){con.push([v,u,-1])}else if(b){con.push([u,v,-1])}else{con.push([u,v,1],[v,u,1])}}
 for(let i=0;i<n;i++){let change=false;for(let [u,v,c] of con)if(z[v]>z[u]+c){z[v]=z[u]+c;change=true}if(!change)break;if(i===n-1)throw Error('negative cycle')}
 if(z.some(x=>!Number.isInteger(x)||x<0)||unused.some(u=>z[u]!==0))throw Error('invalid z');
 let div=Array(n).fill(0);for(let [u,v,e,f] of edges){let a=1-e.cap,b=1-f.cap;div[u]+=a-b;div[v]+=b-a;if(a&&z[v]-z[u]<1||b&&z[u]-z[v]<1||!a&&!b&&Math.abs(z[u]-z[v])>1)throw Error('slack')}
 let phi=0;for(let u=0;u<n;u++){let b=12-G[u].size;if(div[u]>b||z[u]>0&&div[u]!==b)throw Error('vertex slack');phi+=b*z[u];let A=0;for(let v of G[u]){let d=z[v]-z[u];if(d>=2)A+=2;else if(d>=0)A++}if(A>11)throw Error('upper rank capacity')}
 for(let [u,v] of edges)phi+=Math.max(0,Math.abs(z[u]-z[v])-1);
 if(phi!==-cost)throw Error('duality gap');
 return {z,unused,cost,need,used:flow,dual:phi}
}
function comps(G,S){let rem=new Set(S),out=[];while(rem.size){let a=rem.values().next().value,q=[a];rem.delete(a);for(let v of q)for(let w of G[v])if(rem.delete(w))q.push(w);out.push(q.sort((a,b)=>a-b))}return out}
function probe(data){let {n,A,G}=makeGraph(data.layers_sparse6),rank=exactRank(G),X=rank.z.map((z,i)=>z===0?i:-1).filter(i=>i>=0),XS=new Set(X),C=comps(G,X),upper=comps(G,rank.z.map((z,i)=>z>0?i:-1).filter(i=>i>=0));
 let results=[],linked=0,pairs=0,rootsLinked=0;
 for(let Y of C){let set=new Set(Y),cc=A.map(a=>comps(a,Y)),index=cc.map(cs=>{let map=new Map;cs.forEach((c,i)=>c.forEach(v=>map.set(v,i)));return map});
  let contacts=A.map((a,i)=>{let map=new Map;for(let v of Y)for(let u of a[v])if(!set.has(u)){if(!map.has(u))map.set(u,new Set);map.get(u).add(index[i].get(v))}return map});
  let seen=new Set,first=null,rt=0;
  function meets(i,u,v){let a=contacts[i].get(u),b=contacts[i].get(v);return !!a&&!!b&&[...a].some(x=>b.has(x))}
  for(let x of Y){let N=[...G[x]].filter(v=>!set.has(v));let ok=false;for(let i=0;i<N.length;i++)for(let j=i+1;j<N.length;j++){let [u,v]=[N[i],N[j]];if(G[u].has(v)||!meets(0,u,v)||!meets(1,u,v))continue;ok=true;seen.add([Math.min(u,v),Math.max(u,v)].join(','));if(!first)first={root:x,pair:[u,v]}}if(ok)rt++}
  if(first)linked++;pairs+=seen.size;rootsLinked+=rt;results.push({size:Y.length,edges:Y.reduce((s,v)=>s+[...G[v]].filter(w=>set.has(w)).length,0)/2,layerComponents:cc.map(c=>c.length),linkedPairs:seen.size,rootsLinked:rt,first})
 }
 return {n,roots:X.length,unusedRoots:rank.unused.length,minComponents:C.length,upperComponents:upper.length,maxLevel:Math.max(...rank.z),flow:rank.need,cost:rank.cost,linkedComponents:linked,rootsLinked,pairs,components:results,z:rank.z}
}

let seed=0x123abcde;function rnd(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n}
function pop(x){let r=0;while(x){x&=x-1;r++}return r}
function rainbowCount(G,X,color){let counts={};for(let x of X){let mask=0;for(let v of G[x])mask|=1<<color[v];counts[x]=pop(mask)}return counts}
function colorUpper(G,X,x,randomMode,near){
 let n=G.length,xs=new Set(X),U=Array.from({length:n},(_,i)=>i).filter(i=>!xs.has(i)),color=Array(n).fill(-1),fixed=new Set(G[x]),labels=Array.from({length:11},(_,i)=>i);
 for(let i=labels.length-1;i>0;i--){let j=rnd(i+1);[labels[i],labels[j]]=[labels[j],labels[i]]}
 [...G[x]].forEach((v,i)=>color[v]=labels[i]);
 for(let k=0;k<U.length-fixed.size;k++){
  let best=-1,bscore=-1,avail=0;for(let v of U)if(color[v]<0){let mask=0,d=0;for(let w of G[v])if(!xs.has(w)){d++;if(color[w]>=0)mask|=1<<color[w]}let score=pop(mask)*100+d;if(score>bscore){best=v;bscore=score;avail=((1<<11)-1)&~mask}}
  if(best<0||!avail)return null;
  let A=[];for(let c=0;c<11;c++)if(avail>>c&1)A.push(c);color[best]=randomMode?A[rnd(A.length)]:A[0]
 }
 if(near){
  let room=U.filter(v=>!fixed.has(v)&&[...G[v]].some(w=>xs.has(w)&&w!==x));
  function score(v,c){let s=0;for(let y of G[v])if(xs.has(y)&&y!==x){let mask=1<<c;for(let w of G[y])if(w!==v)mask|=1<<color[w];let k=pop(mask);s+=k===11?-100:k}return s}
  for(let t=0;t<3000&&room.length;t++){let v=room[rnd(room.length)],mask=0;for(let w of G[v])if(!xs.has(w))mask|=1<<color[w];let old=color[v],best=old,bscore=score(v,old);for(let c=0;c<11;c++)if(!(mask>>c&1)){let s=score(v,c);if(s>bscore){best=c;bscore=s}}color[v]=best}
 }
 for(let v of U)for(let w of G[v])if(!xs.has(w)&&color[v]===color[w])throw Error('bad upper coloring');
 return color
}
function solvePair(G,X,color,a,b){
 let xs=new Set(X),n=G.length,S=Array.from({length:n},(_,i)=>i).filter(i=>!xs.has(i)&&(color[i]===a||color[i]===b)),cc=comps(G,S),id=Array(n).fill(-1);cc.forEach((C,i)=>C.forEach(v=>id[v]=i));
 let eq=[],neq=[],badRoots=[],potentialGoodTransfers=0,untyped=0;
 const counts=rainbowCount(G,X,color);
 for(let x of X){
  let N=[...G[x]],P=N.filter(v=>color[v]===a||color[v]===b),other=N.filter(v=>color[v]!==a&&color[v]!==b);
  if(P.length!==2||new Set(other.map(v=>color[v])).size!==other.length){if(counts[x]===11)throw Error('bad root accounting');untyped++;continue}
  let [u,v]=P,i=id[u],j=id[v];
  if(color[u]===color[v]){if(i!==j){eq.push([i,j]);potentialGoodTransfers++}}
  else{neq.push([i,j]);badRoots.push(x)}
 }
 const parent=cc.map((_,i)=>i);function find(i){while(parent[i]!==i){parent[i]=parent[parent[i]];i=parent[i]}return i}
 for(let [i,j] of eq){i=find(i);j=find(j);if(i!==j)parent[j]=i}
 let H=cc.map(()=>new Set),impossible=false;
 for(let [i,j] of neq){i=find(i);j=find(j);if(i===j){impossible=true;break}H[i].add(j);H[j].add(i)}
 if(impossible)return {ok:false,reason:'equality-lock',potentialGoodTransfers};
 let bits=cc.map(()=>-1);for(let i=0;i<bits.length;i++)if(find(i)===i&&bits[i]===-1){bits[i]=0;let q=[i];for(let v of q)for(let w of H[v]){if(bits[w]===-1){bits[w]=bits[v]^1;q.push(w)}else if(bits[w]===bits[v])return {ok:false,reason:'odd-cut',potentialGoodTransfers}}}
 let out=color.slice(),swaps=[];for(let i=0;i<cc.length;i++)if(bits[find(i)]===1){swaps.push(i);for(let v of cc[i])out[v]=a+b-color[v]}
 for(let x of X){let mask=0;for(let v of G[x])mask|=1<<out[v];let c=0;while(c<11&&(mask>>c&1))c++;if(c===11)throw Error('XOR gave bad root');out[x]=c}
 for(let v=0;v<n;v++)for(let w of G[v])if(out[v]===out[w])throw Error('XOR coloring conflict');
 return {ok:true,swaps:swaps.length,potentialGoodTransfers,colors:new Set(out).size}
}
function runControl(name,data){
 let {G}=makeGraph(data.layers_sparse6),{z}=exactRank(G),X=z.map((v,i)=>v===0?i:-1).filter(i=>i>=0),xs=new Set(X);
 if(X.some(v=>[...G[v]].some(w=>xs.has(w))))throw Error('not independent control');
 let rows=[],failures=0;
 for(let root of X)for(let mode of [0,1,2]){
  let color=colorUpper(G,X,root,mode!==0,mode===2);if(!color){failures++;continue}
  let counts=rainbowCount(G,X,color),bad=Object.values(counts).filter(v=>v===11).length,near=Object.values(counts).filter(v=>v===10).length,goodPairs=0,lock=0,odd=0,minSwaps=Infinity,maxTransfer=0,first=null;
  for(let a=0;a<11;a++)for(let b=a+1;b<11;b++){let r=solvePair(G,X,color,a,b);maxTransfer=Math.max(maxTransfer,r.potentialGoodTransfers);if(r.ok){goodPairs++;if(r.swaps<minSwaps){minSwaps=r.swaps;first={a,b,...r}}}else if(r.reason==='equality-lock')lock++;else odd++}
  rows.push({root,mode,bad,near,goodPairs,lock,odd,minSwaps:Number.isFinite(minSwaps)?minSwaps:null,maxTransfer,first})
 }
 return {n:G.length,roots:X.length,failedUpper:failures,rows}
}
const controls=Object.assign({},...process.argv.slice(2).map(read));const out={};for(let name of ['tbA','p78bar'])out[name]=runControl(name,controls[name]);console.log(JSON.stringify(out));
