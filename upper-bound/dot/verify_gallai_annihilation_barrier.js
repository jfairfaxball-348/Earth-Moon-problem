// Independent local audits of MULTICONTACT_RAINBOW_CHANNELS and FULL_GALLAI_ANNIHILATION_BARRIER.
// node verify_gallai_annihilation_barrier.js
// These are targeted checks of proved identities, NOT graph-order enumeration.
function poly(n,E){
 let P=new Map([[Array(n).fill(0).join(''),1]]);
 for(const [a,b] of E){
  const Q=new Map();
  for(const [key,c] of P)if(c){
   for(const [i,s] of [[a,1],[b,-1]]){
    const z=key.split('').map(Number);z[i]++;
    const k=z.join('');Q.set(k,(Q.get(k)||0)+s*c);
   }
  }
  P=Q;
 }
 return P;
}
function coeff(P,e){return e.some(x=>x<0||x>9)?0:(P.get(e.join(''))||0)}
function auditMoments(){
 let cases=0,checks=0;
 for(let n=4;n<=12;n+=2){
  const cyc=Array.from({length:n},(_,i)=>[i,(i+1)%n]);
  for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){
   if(b===a+1||(a===0&&b===n-1))continue;
   const E=cyc.concat([[a,b]]),P=poly(n,E);
   for(const u of Array.from({length:n},(_,i)=>i)){
    const d=E.filter(([x,y])=>x===u||y===u).length;
    const alpha=Array(n).fill(1);alpha[u===a||u===b?u:a]++;
    if(alpha[u]!==d-1)throw Error('bad cap');
    const c=coeff(P,alpha);if(!c)throw Error('zero AT');
    const marks=[u,...E.filter(([x,y])=>x===u||y===u).map(([x,y])=>x===u?y:x)];
    let num=0;
    for(const j of marks){let t=alpha.slice();t[u]++;t[j]--;num+=coeff(P,t)}
    if(num!==0)throw Error('gate transfer');
    cases++;checks++;
   }
   // For chord endpoints at cyclic distance even, take u on 2-edge side, when present.
   if(b-a===2 || b-a===n-2){
    const u=b-a===2?a+1:(b+1)%n;
    const marks=[u,a,b];
    for(const t of [a,b]){
     const alpha=Array(n).fill(1);alpha[t]++;
     const c=coeff(P,alpha);if(!c)throw Error('zero AT pair');
     for(let i=0;i<n;i++){
      let num=0;
      for(const j of marks){let x=alpha.slice();x[i]++;x[j]--;num+=coeff(P,x)}
      if(num!==(i===t?c:0))throw Error('same cluster transfer');
      checks++;
     }
     cases++;
    }
   }
  }
  const P=poly(n,cyc),alpha=Array(n).fill(1);
  if(!coeff(P,alpha))throw Error('zero cycle AT');
  for(let u=0;u<n;u++){
   const marks=[u,(u+n-1)%n,(u+1)%n];
   let num=0;for(const j of marks){let x=alpha.slice();x[u]++;x[j]--;num+=coeff(P,x)}
   if(num!==0)throw Error('cycle gate transfer');cases++;checks++;
  }
 }
 return {cases,checks};
}
// Direct list-coloring DFS: independent of compression. Tests variable patches
// terminal lists have one surplus, interior lists degree or larger.
function solveLists(L,E,accept,limit=Infinity){
 const n=L.length,adj=Array.from({length:n},()=>[]);
 for(const [a,b] of E){adj[a].push(b);adj[b].push(a)}
 const f=Array(n).fill(-1);let sol=0;
 function dfs(){
  if(sol>=limit)return true;
  let v=-1,choices=[];
  for(let i=0;i<n;i++)if(f[i]<0){
   let C=L[i].filter(c=>!adj[i].some(j=>f[j]===c));
   if(!C.length)return false;
   if(v<0||C.length<choices.length){v=i;choices=C}
  }
  if(v<0){sol++;return !!accept(f.slice())}
  for(let c of choices){f[v]=c;if(dfs()){f[v]=-1;return true}f[v]=-1}
  return false;
 }
 dfs();return sol;
}
function analyse(S,E,L,Ks) {
 const n=S,actual=Array.from({length:n},()=>new Set()),patched=Array.from({length:n},()=>new Set());
 let dup=false;
 let sol=solveLists(L,E,f=>{for(let i=0;i<n;i++)actual[i].add(f[i]);if(new Set(f.slice(0,n)).size<n){dup=true;return true}return false});
 if(!sol||dup||new Set(actual.flatMap(a=>[...a])).size>n+1)return null;
 const physical=E.filter(([a,b])=>a<n&&b<n),M=Array.from({length:n},()=>new Set());
 for(const [a,b] of physical){M[a].add(b);M[b].add(a)}
 const unary=Array.from({length:n},()=>[]),multi=Array(n).fill(0);
 for(const K of Ks){
  let N=new Map();
  for(const [a,b] of E){if(a<n&&K.includes(b))N.set(a,(N.get(a)||[]).concat(b));if(b<n&&K.includes(a))N.set(b,(N.get(b)||[]).concat(a))}
  const T=[...N.keys()];
  if(T.length===1){
   let v=T[0],ports=N.get(v),F=[];
   const e=E.filter(([a,b])=>K.includes(a)&&K.includes(b)).map(([a,b])=>[K.indexOf(a),K.indexOf(b)]);
   for(const c of L[v]){
    const lists=K.map(x=>ports.includes(x)?L[x].filter(y=>y!==c):L[x]);
    if(!solveLists(lists,e,()=>true,1))F.push(c);
   }
   if(F.length>ports.length)throw Error('unary capacity');
   unary[v].push({r:ports.length,F});
  }else if(T.length>=2){
   for(const v of T){multi[v]+=N.get(v).length;for(const w of T)if(w!==v)M[v].add(w)}
  }
 }
 const effective=L.slice(0,n).map((ls,v)=>ls.filter(c=>!unary[v].some(K=>K.F.includes(c))));
 for(let v=0;v<n;v++){
  if(effective[v].some(c=>!actual[v].has(c))||[...actual[v]].some(c=>!effective[v].includes(c)))throw Error('effective label attainability');
  if(effective[v].length<M[v].size+1)throw Error('degree list');
  if(effective[v].length>M[v].size+2)throw Error('surplus');
  for(let w=v+1;w<n;w++)if(!M[v].has(w)&&effective[v].some(c=>effective[w].includes(c)))throw Error('support clique');
  const raw=physical.filter(e=>e.includes(v)).length;
  const e=multi[v]-(M[v].size-raw),l=L[v].length-1-raw-multi[v]-unary[v].reduce((a,K)=>a+K.r,0);
  const o=unary[v].reduce((a,K)=>a+K.F.length,0)-new Set(unary[v].flatMap(K=>K.F)).size;
  const d=unary[v].reduce((a,K)=>a+K.r-K.F.length,0);
  if(e<0||l<0||o<0||d<0||effective[v].length-M[v].size-1!==e+l+o+d)throw Error('unary saturation arithmetic');
 }
 if(new Set(effective.flat()).size>n+1)throw Error('palette');
 // Direct check every subset of 4 terminals forming effective clique is physical.
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)for(let d=c+1;d<n;d++){
  const V=[a,b,c,d],ps=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)ps.push([V[i],V[j]]);
  if(ps.every(([x,y])=>M[x].has(y))&&!ps.every(([x,y])=>physical.some(([p,q])=>(p===x&&q===y)||(p===y&&q===x))))throw Error('nonphysical K4');
 }
 // Direct classify components by checking all vertex bipartitions for a single bridge,
 // or deleting one common vertex, avoiding the proof's spare-support method.
 let seen=new Set(),nonclique=0;
 function clique(V){return V.every(x=>V.every(y=>x===y||M[x].has(y)))}
 for(let v=0;v<n;v++)if(!seen.has(v)){
  const V=[v];seen.add(v);for(let i=0;i<V.length;i++)for(const w of M[V[i]])if(!seen.has(w)){seen.add(w);V.push(w)}
  if(clique(V))continue;
  nonclique++;
  let valid=false,cut=-1;
  for(let mask=1;mask<(1<<V.length)-1;mask++){
   const A=V.filter((_,i)=>mask>>i&1),B=V.filter((_,i)=>!(mask>>i&1));
   if(clique(A)&&clique(B)&&A.reduce((s,a)=>s+B.filter(b=>M[a].has(b)).length,0)===1)valid=true;
  }
  for(const h of V){
   const W=V.filter(x=>x!==h);
   for(let mask=1;mask<(1<<W.length)-1;mask++){
    const A=W.filter((_,i)=>mask>>i&1),B=W.filter((_,i)=>!(mask>>i&1));
    if(clique(A.concat(h))&&clique(B.concat(h))&&A.every(a=>B.every(b=>!M[a].has(b)))){valid=true;cut=h}
   }
  }
  if(!valid)throw Error('component shape');
  const surplus=V.filter(v=>effective[v].length>M[v].size+1);
  if(surplus.length>1||surplus.some(x=>x!==cut))throw Error('nonclique surplus');
 }
 if(nonclique>1)throw Error('more than one nonclique');
 return {sol,unary:unary.flat().length,saturated:unary.flat().filter(K=>K.r===K.F.length).length};
}
function auditPatches(){
 let seed=1234567;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
 const shapes=[
 {s:2,E:[[0,2],[2,3],[3,1]],K:[[2,3]]},
 {s:2,E:[[0,2],[0,3],[2,3],[2,4],[3,4],[4,1]],K:[[2,3,4]]},
 {s:3,E:[[0,1],[1,2],[0,2],[0,3],[0,4],[3,4]],K:[[3,4]]},
 {s:3,E:[[0,1],[0,2],[1,2],[0,3],[1,3]],K:[[3]]},
 {s:3,E:[[0,3],[3,4],[4,1],[1,5],[5,6],[6,2],[2,7],[7,8],[8,0]],K:[[3,4],[5,6],[7,8]]},
 {s:4,E:[[0,1],[2,3],[1,4],[4,5],[5,2]],K:[[4,5]]},
 {s:4,E:[[0,1],[0,2],[0,3],[1,2],[1,3],[2,4],[4,5],[5,3]],K:[[4,5]]}
 ];
 let tested=0,locks=0,unary=0,saturated=0;
 function record(sh,L){
  tested++;const r=analyse(sh.s,sh.E,L,sh.K);if(r){locks++;unary+=r.unary;saturated+=r.saturated}
 }
 // hand-built nontrivial actual rainbow locks including full unary capacity
 record(shapes[0],[[0,1],[0,1],[0,1],[0,1]]);
 record(shapes[2],[[0,1,2,3,4],[0,1,2],[0,1,2],[3,4],[3,4]]);
 record(shapes[4],[[0,2,3],[0,1,3],[0,1,2],[0,3],[0,3],[0,1],[0,1],[0,2],[0,2]]);
 for(const sh of shapes){
  let n=Math.max(...sh.E.flat())+1,deg=Array(n).fill(0);
  for(let [a,b] of sh.E){deg[a]++;deg[b]++;}
  for(let k=0;k<9000;k++){
   const q=Math.max(sh.s+1+(k%3),...deg.map((d,v)=>d+(v<sh.s?1:0))),L=[];
   for(let v=0;v<n;v++){
    const cap=deg[v]+(v<sh.s?1:0),sz=Math.min(q,cap+(rnd()<0.07?1:0));
    if(sz<cap)throw Error('bad shape');
    const a=Array.from({length:q},(_,i)=>i);
    for(let i=a.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[a[i],a[j]]=[a[j],a[i]]}
    L.push(a.slice(0,sz));
   }
   record(sh,L);
  }
 }
 return {tested,locks,unaryComponentsInLocks:unary,saturatedUnaryComponents:saturated};
}
const result={moments:auditMoments(),patches:auditPatches()};
console.log(JSON.stringify(result,null,2));