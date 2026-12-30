const fs=require('fs'),input={...JSON.parse(fs.readFileSync(process.argv[2])),...JSON.parse(fs.readFileSync(process.argv[3]))};const cert=JSON.parse(fs.readFileSync(process.argv[4]));
// Independent verifier for exact_plateau_routing_controls.json.
// node verify_exact_plateau_routing.js gallai_bootstrap_controls.json bootstrap_P29_controls.json exact_plateau_routing_controls.json
function decodeLayer(str){
 let words=[...str].slice(1).map(c=>c.charCodeAt(0)-63),n,start;
 if(words[0]===63){n=words[1]*4096+words[2]*64+words[3];start=4}else{n=words[0];start=1}
 let seq=[];for(let w of words.slice(start))for(let b=5;b>=0;b--)seq.push((w>>b)&1);
 let k=0;while((1<<k)<n)k++;
 let v=0,E=[];for(let i=0;i+1+k<=seq.length;i+=1+k){v+=seq[i];let x=0;for(let j=1;j<=k;j++)x=2*x+seq[i+j];if(x>=n||v>=n)break;if(x>v)v=x;else if(x!==v)E.push([x,v]);}
 return {n,E};
}
let certCount=0,pathCount=0,edges=0,nontrivial=0,maxKKT=0;
for(let [name,raw] of Object.entries(input)){
 const A=raw.layers_sparse6.map(decodeLayer),n=A[0].n,adj=Array.from({length:n},()=>new Set());
 for(const layer of A)for(const [a,b] of layer.E){adj[a].add(b);adj[b].add(a)}
 const d=adj.map(x=>x.size),f=cert[name],c=f.c;
 if(c.length!==n||c.some(x=>x<1-1e-7||!Number.isFinite(x)))throw Error('weights');
 let M=c.flatMap((v,i)=>v<=1+1e-7?[i]:[]),S=new Set(M);
 for(let v=0;v<n;v++){let L=[...adj[v]].reduce((a,w)=>a+1/(1+c[v]/c[w]),0),err=S.has(v)?Math.max(0,L-6):Math.abs(L-6);maxKKT=Math.max(maxKKT,err);if(err>1e-7)throw Error('KKT')}
 let roots=d.flatMap((v,i)=>v===11?[i]:[]),high=d.flatMap((v,i)=>v>=13?[i]:[]),Q=high.reduce((a,h)=>a+d[h]-12,0);
 if(f.plateau!==M.length||f.plateauRoots!==roots.filter(r=>S.has(r)).length)throw Error('plateau');
 if(high.length!==f.routes.length||new Set(f.routes.map(x=>x.target)).size!==f.routes.length)throw Error('targets');
 for(const C of f.routes){
  if(!high.includes(C.target)||C.paths.length!==Q+1)throw Error('target demand');
  let source=new Set(),used=new Set(),cnt=Array(n).fill(0);
  for(let p of C.paths){
   if(p.length<2||source.has(p[0])||d[p[0]]!==11||d[p[p.length-1]]<13||new Set(p).size!==p.length)throw Error('path endpoints');
   source.add(p[0]);cnt[p[p.length-1]]++;pathCount++;if(p.length>2)nontrivial++;
   for(let i=1;i<p.length;i++){let a=p[i-1],b=p[i],key=Math.min(a,b)*n+Math.max(a,b);if(!adj[a].has(b)||used.has(key)||c[b]<c[a]-1e-7)throw Error('path step');used.add(key);edges++;}
  }
  for(let h of high)if(cnt[h]!==d[h]-12+(h===C.target?1:0))throw Error('sink count');
  let unused=roots.filter(r=>!source.has(r));
  if(unused.some(r=>!S.has(r))||JSON.stringify(unused)!==JSON.stringify(C.unused)||used.size!==C.edgeCount)throw Error('unused or edge count');
  certCount++;
 }
}
console.log(JSON.stringify({certCount,pathCount,edges,nontrivial,maxKKT},null,2));