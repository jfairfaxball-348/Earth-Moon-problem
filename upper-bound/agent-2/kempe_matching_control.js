// Exact small control of the disjoint-pair parity model, NOT a criticality proof.
// Run: node kempe_matching_control.js
const k=5,n=10,col=Array.from({length:n},(_,v)=>v>>1);
const edges=[];
for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)
  if(col[a]!==col[b]&&((a*7+b*11+a*b)%5===0))edges.push([a,b]);
const pairs=[];
for(let i=0;i<k;i++)for(let j=i+1;j<k;j++)pairs.push([i,j]);
const matchings=pairs.map(p=>[p]);
for(let a=0;a<pairs.length;a++)for(let b=a+1;b<pairs.length;b++)
  if(new Set([...pairs[a],...pairs[b]]).size===4)matchings.push([pairs[a],pairs[b]]);
const profiles=[];
for(let mask=0;mask<1<<n;mask++){
  const p=[];
  for(let v=0;v<n;v++)if(mask>>v&1)p.push(v);
  if(p.length===k)profiles.push(p);
}
let tests=0,states=0,compatible=0,defect2=0;
for(const M of matchings){
  let comp=Array(n).fill(-1),owner=Array(n).fill(-1),count=0;
  for(let t=0;t<M.length;t++){
    const [i,j]=M[t];
    for(let v=0;v<n;v++)if(col[v]===i||col[v]===j)owner[v]=t;
    for(let v=0;v<n;v++)if(owner[v]===t&&comp[v]===-1){
      const todo=[v];comp[v]=count;
      for(let h=0;h<todo.length;h++){
        const u=todo[h];
        for(const [a,b] of edges){
          let w=a===u?b:b===u?a:-1;
          if(w>=0&&owner[w]===t&&comp[w]===-1){comp[w]=count;todo.push(w);}
        }
      }
      count++;
    }
  }
  for(let mask=0;mask<1<<count;mask++){
    states++;
    const next=col.map((c,v)=>owner[v]<0||!(mask>>comp[v]&1)?c:M[owner[v]][0]+M[owner[v]][1]-c);
    for(const [a,b] of edges)if(next[a]===next[b])throw Error("improper swap");
    for(const A of profiles){
      tests++;
      const counts=Array(k).fill(0);
      for(const u of A)counts[col[u]]++;
      let ok=true;
      for(let c=0;c<k;c++)if(!M.some(p=>p.includes(c))&&counts[c]!==1)ok=false;
      for(const [i,j] of M)if(counts[i]+counts[j]!==2)ok=false;
      let predictsRainbow=ok;
      if(ok){
        compatible++;
        if(counts.filter(c=>c===0).length===2)defect2++;
        for(const [i,j] of M){
          const [x,y]=A.filter(v=>col[v]===i||col[v]===j);
          const xor=(mask>>comp[x]&1)^(mask>>comp[y]&1);
          if(xor===(col[x]!==col[y]?1:0))predictsRainbow=false;
        }
      }
      if(predictsRainbow!==(new Set(A.map(v=>next[v])).size===k))throw Error("clause mismatch");
    }
  }
}
console.log(JSON.stringify({k,n,edges:edges.length,matchings:matchings.length,profiles:profiles.length,swap_states:states,profile_swap_tests:tests,compatible_tests:compatible,two_defect_tests:defect2,mismatches:0}));
