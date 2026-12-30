// Targeted calibration of newly proved all-order actual-list stopping tests on
// the same six existing controls and 239 independently checked root histories.
// No graph-order/candidate search. Node input files: partial_bootstrap_probe_results.json,
// bootstrap_P29_controls.json, gallai_bootstrap_controls.json.
// Fixed-control audit of partial-payment free-closure propagation.
// Loads existing bootstrap_P29_controls.json and gallai_bootstrap_controls.json.
// Run via node or inject fixtures in hosted V8. No larger-order search.
"use strict";
function sparse6(s){let z=Array.from(s.slice(1),c=>c.charCodeAt(0)-63),n;if(z[0]<63){n=z.shift()}else{z.shift();n=z.shift()*4096+z.shift()*64+z.shift()}let k=0;while(2**k<n)k++;let bits=z.flatMap(a=>Array.from({length:6},(_,i)=>(a>>(5-i))&1)),v=0,g=Array.from({length:n},()=>new Set());
 for(let j=0;j+k<bits.length;){const b=bits[j++];let x=0;for(let i=0;i<k;i++)x=x*2+bits[j++];if(b)v++;if(x>=n||v>=n)break;if(x>v)v=x;else if(v!==x){g[v].add(x);g[x].add(v)}}return g
}
function cycCoeff(e){let C=0;for(let a=0;a<2;a++){let r=a,s=0,ok=true;for(const x of e){r-=x-1;if(r<0||r>1){ok=false;break}s+=r}if(ok&&r===a)C+=s%2?-1:1}return C}
function chordCoeff(e,a,b){if(a===-1)return cycCoeff(e);let p=e.slice(),q=e.slice();p[a]--;q[b]--;return cycCoeff(p)-cycCoeff(q)}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let q=a%b;a=b;b=q}return a}
function normal(P){let d=0n;for(const x of P)d=gcd(d,x);if(d>1n)for(let i=0;i<P.length;i++)P[i]/=d}

function probe(fixtures,histories){
 const result={};
 for(let [name,obj] of Object.entries(fixtures)){
  let layers=obj.layers_sparse6.map(sparse6),n=layers[0].length,g=layers[0].map((x,i)=>new Set([...x,...layers[1][i]])),d=g.map(x=>x.size);
  let count={},wins=[],checked=0,bestScore=-1e9;
  for(let H of histories[name].results){
   let p=Array(n).fill(0n),removed=new Uint8Array(n),deg=d.slice(),prefix=0;
   const remove=v=>{removed[v]=1;for(let u of g[v])if(!removed[u])deg[u]--};
   const aggregate=v=>{let w=0n;for(let u of g[v])if(removed[u])w+=p[u];return w};
   p[H.root]=1n;remove(H.root);prefix++;
   function port(){
    for(let v=0;v<n;v++)if(removed[v]&&p[v]){
     let U=[...g[v]].filter(u=>!removed[u]),f=11-U.length,m=U.length;if(f<0)continue;
     if(m<4)continue;let nb=U.map(u=>U.reduce((s,w,i)=>s|(g[u].has(w)?1<<i:0),0));
     let N=1<<m,es=new Uint8Array(N),ts=new Uint8Array(N),ns=new Uint8Array(N),ds=new Uint16Array(N),om=new Uint8Array(N),cl=new Uint8Array(N);cl[0]=1;
     function pop(x){let k=0;while(x){x&=x-1;k++}return k}
     for(let mask=1;mask<N;mask++){
      let b=mask&-mask,i=31-Math.clz32(b),r=mask^b,Q=r&nb[i];ns[mask]=ns[r]+1;ds[mask]=ds[r]+Math.max(0,deg[U[i]]-11);es[mask]=es[r]+pop(Q);let t=0;
      for(let z=Q;z;z&=z-1){let b2=z&-z,j=31-Math.clz32(b2);t+=pop(nb[j]&(z^b2))}
      ts[mask]=ts[r]+t;cl[mask]=cl[r]&&Q===r?1:0;om[mask]=Math.max(om[r],cl[mask]?ns[mask]:0,om[Q]+1);
      let omega=Math.max(2,om[mask]),margin=2*(es[mask]-ns[mask]-ds[mask])-omega*f-3*ts[mask];bestScore=Math.max(bestScore,margin);
      if(margin>0)return {kind:"rainbow_port",port:v,vertices:U.filter((_,i)=>mask>>i&1),f,e:es[mask],delta:ds[mask],triangles:ts[mask],omega,margin};
     }
    }
   }
   function blocks(){
    let groups=new Map;for(let v=0;v<n;v++)if(!removed[v]&&deg[v]<=11){let w=aggregate(v);if(w){w=String(w);if(!groups.has(w))groups.set(w,[]);groups.get(w).push(v)}}
    for(let [w,U]of groups){
     // greedily examine original component and three deterministic bipartite
     // induced subgraphs. Independent checker only needs returned B.
     let V=new Set(U),seen=new Set;
     for(let start of U)if(!seen.has(start)){
      let Q=[start],col=new Map([[start,0]]),bip=true;seen.add(start);
      for(let i=0;i<Q.length;i++)for(let z of g[Q[i]])if(V.has(z)){
       if(!col.has(z)){col.set(z,1-col.get(Q[i]));seen.add(z);Q.push(z)}
       else if(col.get(z)===col.get(Q[i]))bip=false;
      }
      if(Q.length<4)continue;let S=new Set(Q),e=Q.reduce((s,u)=>s+[...g[u]].filter(v=>S.has(v)).length,0)/2,t=0;
      for(let u of Q)for(let v of g[u])if(S.has(v)&&u<v)for(let z of g[v])if(S.has(z)&&v<z&&g[u].has(z))t++;
      if(bip&&e>Q.length)return {kind:"uniform_bicycle",vertices:Q,w,e};
      if(!t&&2*e>3*Q.length)return {kind:"uniform_frozen_density",vertices:Q,w,e};
      for(let k=0;k<3;k++){
       let order=Q.slice().sort((u,v)=>k===0?u-v:k===1?v-u:g[v].size-g[u].size||u-v),chosen=new Set;
       for(let u of order){let ok=true;for(let v of g[u])if(chosen.has(v)&&col.get(v)===col.get(u)){ok=false;break}if(ok)chosen.add(u)}
       let done=new Set;
       for(let u of chosen)if(!done.has(u)){let P=[u];done.add(u);for(let i=0;i<P.length;i++)for(let z of g[P[i]])if(chosen.has(z)&&!done.has(z)){done.add(z);P.push(z)}
        let S=new Set(P),e=P.reduce((s,v)=>s+[...g[v]].filter(z=>S.has(z)).length,0)/2;
        if(e>P.length)return {kind:"uniform_bicycle",vertices:P,w,e};
       }
      }
     }
    }
   }
   let win=null;
   for(let ri=1;ri<H.records.length;ri++){
    checked++;win=port()||blocks();
    if(win){wins.push({root:H.root,prefix,priorRecords:H.records.slice(0,ri),...win});count[win.kind]=(count[win.kind]||0)+1;break}
    let B=H.records[ri];
    if(B.greedy!==undefined){if(B.current<=9&&aggregate(B.greedy)!==0n)break;p[B.greedy]=-aggregate(B.greedy);remove(B.greedy);prefix++}
    else if(B.cycle){
     let C=B.cycle,[a,b]=B.chord||[-1,-1],alpha=C.map((_,i)=>1+(i===a||i===b?1:0));if(B.alpha>=0)alpha[B.alpha]--;
     let c=chordCoeff(alpha,a,b),w=C.map(aggregate),x=C.map((_,i)=>-w.reduce((s,z,j)=>{let t=alpha.slice();t[i]++;t[j]--;return s+z*BigInt(chordCoeff(t,a,b))},0n));
     if(c<0){c=-c;x=x.map(z=>-z)}
     for(let v=0;v<n;v++)if(removed[v])p[v]*=BigInt(c);
     for(let i=0;i<C.length;i++){p[C[i]]=x[i];remove(C[i]);prefix++}normal(p)
    }
   }
   if(!win)count.noEarlierNewStop=(count.noEarlierNewStop||0)+1;
  }
  result[name]={roots:histories[name].roots,prefixesChecked:checked,bestPortMargin2:bestScore,counts:count,winners:wins};
 }
 return result;
}
if(typeof require!=="undefined"&&require.main===module){const fs=require("fs"),[hp,...files]=process.argv.slice(2);let f={};for(let p of files)Object.assign(f,JSON.parse(fs.readFileSync(p,"utf8")));console.log(JSON.stringify(probe(f,JSON.parse(fs.readFileSync(hp,"utf8"))),null,2))}
