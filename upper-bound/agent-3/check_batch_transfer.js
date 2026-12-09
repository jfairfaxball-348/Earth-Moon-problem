// Exact finite corroboration of GENERAL_SIGNED_BATCH_TRANSFER.md.
// Run: node check_batch_transfer.js. BigInt arithmetic, no dependencies.
// Row-span tests certify the formula for every invariant weight on each enumerated list grid, not just sampled weights.
function main(){
  const assert=(b,m)=>{if(!b)throw Error(m)};
  const sum=a=>a.reduce((s,x)=>s+x,0n);
  const abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){const r=a%b;a=b;b=r}return a};
  const normalize=a=>{const g=a.reduce(gcd,0n);return g?a.map(x=>x/g):a};
  const span=n=>{
    const basis=Array(n).fill(null);
    function reduce(a){a=a.slice();for(let i=0;i<n;i++)if(a[i]&&basis[i]){const b=basis[i],p=b[i],q=a[i];a=normalize(a.map((x,j)=>p*x-q*b[j]))}return a}
    return {add(a){a=reduce(a);const i=a.findIndex(x=>x!==0n);if(i>=0)basis[i]=normalize(a)},contains(a){return reduce(a).every(x=>!x)},rank(){return basis.filter(Boolean).length}}
  };
  function polynomial(n,edges){
    let p=new Map([[Array(n).fill(0).join(","),1n]]);
    for(const [i,j] of edges){const q=new Map();for(const [key,c] of p){if(!c)continue;const a=key.split(",").map(Number);for(const [v,s] of [[i,1n],[j,-1n]]){a[v]++;const k=a.join(",");q.set(k,(q.get(k)||0n)+s*c);a[v]--}}p=q}
    return a=>a.some(x=>x<0)?0n:p.get(a.join(","))||0n;
  }
  const cycle=n=>Array.from({length:n},(_,i)=>[i,(i+1)%n]);
  function subsets(k,min){let out=[];for(let m=1;m<2**k;m++){const a=Array.from({length:k},(_,i)=>i).filter(i=>m>>i&1);if(a.length>=min)out.push(a)}return out}
  function grid(sets,fn,a=[]){if(a.length===sets.length){fn(a);return}for(const x of sets[a.length])grid(sets,fn,[...a,x])}
  function check(name,edges,t,k){
    const n=t.length,p=polynomial(n,edges),c=p(t);assert(c!==0n,"zero reference "+name);
    const A=t.map((_,i)=>t.map((_,j)=>{const a=t.slice();a[i]++;a[j]--;return p(a)}));
    let total=0,nontrivial=0,basisCount=0;
    grid(t.map(x=>subsets(k,x+1)),L=>{
      const D=span(n);let base=null;
      grid(L,f=>{if(edges.some(([i,j])=>f[i]===f[j]))return;if(base===null){base=f;return}for(let h=0;h<k;h++)D.add(f.map((x,i)=>BigInt(+(x===h)-+(base[i]===h))))});
      assert(base!==null,"extension "+name);
      total++;if(D.rank()<n){nontrivial++;basisCount+=n-D.rank()}
      for(let i=0;i<n;i++)if(L[i].length>t[i]+1)assert(D.contains(A[i]),"surplus "+name);
      for(let h=0;h<k;h++){
        const row=base.map((x,j)=>c*BigInt(+(x===h))-sum(A.map((a,i)=>L[i].includes(h)?a[j]:0n)));
        assert(D.contains(row),"transfer "+name);
      }
    });
    console.log(name,{total,nontrivial,basisCount});
  }
  check("C4",cycle(4),[1,1,1,1],4);
  check("diamond",[...cycle(4),[0,2]],[2,1,1,1],4);
  check("strict C5",cycle(5),[2,0,1,1,1],3);
  check("strict clique",[[0,1],[0,2],[1,2]],[2,1,0],4);
  check("strict tree",[[0,1],[0,2],[0,3]],[3,0,0,0],4);
  let supports=0,targets=0;
  for(const n of [5,7,9,11]){
    const p=polynomial(n,cycle(n));
    const B=a=>{let s=0n;for(let i=0;i<n;i++){const b=a.slice();b[i]--;s+=p(b)}return s};
    let nS=0,nT=0;
    for(let m=0;m<2**n;m++){
      const S=Array.from({length:n},(_,i)=>i).filter(i=>m>>i&1);
      if(S.length<3||!S.every((x,i)=>((S[(i+1)%S.length]-x+n)%n)%2))continue;
      nS++;let found=0;
      for(let i=0;i<S.length;i++){
        const T=Array.from({length:3},(_,j)=>S[(i+j)%S.length]),d=(T[2]+1)%n;
        if(T.includes(d))continue;
        const e=Array(n).fill(1);T.forEach(x=>e[x]++);e[d]--;
        let v=0n;for(const x of S){const a=e.slice();a[x]--;v+=B(a)}
        assert(v===1n,"odd witness "+[n,S,T,d,v]);found++;nT++;
      }
      assert(found>0,"no triple");
    }
    supports+=nS;targets+=nT;console.log("odd witness",n,nS,nT);
  }
  console.log("odd all-gap supports",supports,"unit witnesses",targets);
}
main();
