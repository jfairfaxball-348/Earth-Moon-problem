// Agent C independent audit; Node.js, no packages.
// From this folder or repository root: node research/shared/2026-12-08-agent-c-six-port-flexibility/verify.js
const fs=require("fs"), path=require("path");
function audit(g,words) {
 const assert=(x,msg)=>{if(!x)throw Error(msg);};
 const n=g.n, E=g.pages.flat(), key=(a,b)=>Math.min(a,b)*n+Math.max(a,b);
 assert(n===55&&E.length===316,"input size");
 const edges=new Set(E.map(([u,v])=>key(u,v)));
 assert(edges.size===316&&E.every(([u,v])=>u>=0&&u<n&&v>=0&&v<n&&u!==v),"simple disjoint layers");
 const adj=Array.from({length:n},()=>[]);
 for(const [u,v] of E){adj[u].push(v);adj[v].push(u);}
 const geometry=[];
 for(let j=0;j<2;j++){
  const page=g.pages[j],rot=g.rotations[j],P=new Set(page.map(([u,v])=>key(u,v)));
  assert(rot.length===n,"rotation order");
  let darts=0;
  for(let u=0;u<n;u++){
   assert(new Set(rot[u]).size===rot[u].length,"duplicate neighbour");
   for(const v of rot[u])assert(P.has(key(u,v))&&rot[v].includes(u),"rotation incidence");
   darts+=rot[u].length;
  }
  assert(darts===2*page.length,"rotation coverage");
  const reached=new Set([0]),q=[0];
  for(let i=0;i<q.length;i++)for(const v of rot[q[i]])if(!reached.has(v)){reached.add(v);q.push(v);}
  assert(reached.size===n,"connected page");
  const seen=new Set();let faces=0;
  for(let u=0;u<n;u++)for(const v of rot[u]){
   if(seen.has(u*n+v))continue;
   let a=u,b=v;faces++;
   do {assert(!seen.has(a*n+b),"face permutation");seen.add(a*n+b);const r=rot[b];const c=r[(r.indexOf(a)+1)%r.length];a=b;b=c;}while(a!==u||b!==v);
  }
  assert(seen.size===darts&&n-page.length+faces===2,"sphere Euler characteristic");
  geometry.push({edges:page.length,faces});
 }
 assert(Math.min(...adj.map(x=>x.length))===9,"minimum degree");
 assert(g.word.length===n&&E.every(([u,v])=>g.word[u]!==g.word[v])&&g.word.every(c=>Number.isInteger(c)&&c>=0&&c<9),"original nine-word");
 assert(words.length>0,"empty word family");
 for(const w of words)assert(w.length===n&&w.every(c=>Number.isInteger(c)&&c>=0&&c<7)&&E.every(([u,v])=>w[u]!==w[v]),"invalid seven-word");
 const unseen=[];
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
  assert(words.some(w=>w[i]!==w[j]),"pair separation");
  if(!edges.has(key(i,j))&&!words.some(w=>w[i]===w[j]))unseen.push([i,j]);
 }
 for(let i=0;i<unseen.length;i++)for(let j=i+1;j<unseen.length;j++)for(let k=j+1;k<unseen.length;k++)
  assert(new Set([...unseen[i],...unseen[j],...unseen[k]]).size<6,"three disjoint unseen nonedges");
 const pop=new Uint8Array(128);for(let i=1;i<128;i++)pop[i]=pop[i>>1]+(i&1);
 const cover=(t,k)=>{
  let count=0,A=new Int32Array(t);
  function f(d,start){
   if(d===t){count++;for(const w of words){let bits=0;for(let i=0;i<t;i++)bits|=1<<w[A[i]];if(pop[bits]>=k)return;}throw Error("uncovered set "+Array.from(A));}
   for(let v=start;v<=n-(t-d);v++){A[d]=v;f(d+1,v+1);}
  }
  f(0,0);return count;
 };
 const cover4=cover(4,3),cover6=cover(6,4);
 // Exhaustive six-colour backtracking, with colour-name symmetry only.
 const k=6,col=Array(n).fill(-1),m=Array.from({length:n},()=>new Uint8Array(k)),mask=new Uint16Array(n);let nodes=0;
 function search(rem,used){
  nodes++;if(!rem)return true;let v=-1,bs=-1,bd=-1;
  for(let i=0;i<n;i++)if(col[i]<0){let s=pop[mask[i]];if(s>bs||(s===bs&&adj[i].length>bd)){v=i;bs=s;bd=adj[i].length;}}
  if(bs>=k)return false;
  for(let c=0;c<Math.min(k,used+1);c++)if(!m[v][c]){
   col[v]=c;for(const u of adj[v])if(!m[u][c]++)mask[u]|=1<<c;
   if(search(rem-1,Math.max(used,c+1)))return true;
   for(const u of adj[v])if(!--m[u][c])mask[u]&=~(1<<c);col[v]=-1;
  }
  return false;
 }
 assert(!search(n,0),"six-colouring found");
 return {geometry,minDegree:9,exactChromatic:7,sixColourNodes:nodes,words:words.length,pairChecks:n*(n-1)/2,unseen,cover4,cover6,allProperBoundaryPartitionsThroughSix:true};
}
const g=JSON.parse(fs.readFileSync(process.argv[2]||path.join(__dirname,"../../ai-agent-b/2026-12-08-mixed-native-nine-core/55-316.json"),"utf8"));
const words=JSON.parse(fs.readFileSync(path.join(__dirname,"words.json"),"utf8")).map(w=>Array.from(w,Number));
console.log(JSON.stringify(audit(g,words),null,2));
