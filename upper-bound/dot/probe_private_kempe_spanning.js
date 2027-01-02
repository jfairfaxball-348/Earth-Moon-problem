// Targeted attempted falsification of the simultaneous private-witness /
// distinct-root spanning assertion (NOT PROVED), discussed in
// GLOBAL_KEMPE_PERMUTATION_COVER_RANK.md. Abstract binary products only,
// no graph-order enumeration or evidence of Earth-Moon upper bound.
function run(sizes,tries,initialSeed){
  let n=sizes.reduce((a,b)=>a+b), p=0;
  const groups=sizes.map(s=>Array.from({length:s},()=>p++));
  const options=groups.map(g=>[null,...g.flatMap((u,i)=>g.slice(i+1).flatMap(v=>[[u,v,0],[u,v,1]]))]);
  const N=1<<(n-groups.length);
  const bits=Array.from({length:N},(_,i)=>{let b=[],k=0; for(const g of groups){b.push(0);for(let t=1;t<g.length;t++)b.push((i>>k++)&1)}return b});
  const events=[];
  function enumerate(i,ed){if(i===options.length){if(!ed.length)return;let mask=0n;for(let j=0;j<N;j++)if(ed.every(([u,v,s])=>(bits[j][u]^bits[j][v])!==s))mask|=1n<<BigInt(j);events.push({e:ed,mask});return;}for(const e of options[i])enumerate(i+1,e?[...ed,e]:ed);}
  enumerate(0,[]);
  const full=(1n<<BigInt(N))-1n;let seed=initialSeed;
  const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed};
  function rank(es){let p=Array.from({length:n},(_,i)=>i),k=0;let find=x=>p[x]===x?x:(p[x]=find(p[x]));for(let [u,v] of es){u=find(u);v=find(v);if(u!==v){p[u]=v;k++}}return k}
  function spannable(fam,h){
    function rec(j,p,k){if(k>=h)return true;if(j===fam.length||k+fam.length-j<h)return false;
      for(let [u,v] of fam[j]){let find=x=>p[x]===x?x:find(p[x]);let a=find(u),b=find(v);if(a!==b){let q=p.slice();q[a]=b;if(rec(j+1,q,k+1))return true}}return rec(j+1,p,k)}
    return rec(0,Array.from({length:n},(_,i)=>i),0);
  }
  let tested=0,priv=0,fail=null;
  for(let it=0;it<tries&&!fail;it++){
    let cand=events.slice();
    for(let i=cand.length-1;i>0;i--){let j=rnd()%(i+1);[cand[i],cand[j]]=[cand[j],cand[i]]}
    let C=[],mask=0n;
    for(let e of cand){if((mask|e.mask)===mask)continue;C.push(e);mask|=e.mask;if(mask===full)break}
    for(let j=C.length-1;j>=0;j--){let m=0n;for(let i=0;i<C.length;i++)if(i!==j)m|=C[i].mask;if(m===full)C.splice(j,1)}
    const h=rank(C.flatMap(e=>e.e));tested++;
    for(let j=0;j<C.length&&!fail;j++){
      let m=0n;for(let k=0;k<C.length;k++)if(k!==j)m|=C[k].mask;
      let pm=(~m&C[j].mask);if(!pm)throw Error("not minimal");
      let ok=false;
      for(let i=0;i<N;i++)if((pm>>BigInt(i))&1n){
        priv++;let fam=C.filter((_,k)=>k!==j).map(e=>e.e.filter(([u,v,s])=>(bits[i][u]^bits[i][v])===s));
        if(spannable(fam,h)){ok=true;break}
      }
      if(!ok)fail={C:C.map(e=>e.e),j,h,privateMask:pm.toString()};
    }
  }
  return {sizes,events:events.length,tested,priv,fail};
}
console.log(run([3,3,2],2000,1907));
console.log(run([4,4,2],4000,11));
