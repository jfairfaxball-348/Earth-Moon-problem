// Sanity audit of the all-order prefix contraction in
// GLOBAL_ASYMMETRIC_ANCHORED_PAGE_CONTRACTIONS.md, section 2.
// This enumerates binary words, NOT biplanar graphs, and is not a proof.
let words=0, constructed=0, notCompressible=0, sharedPatterns=0;
const agree=a=>a.filter((v,i)=>v===a[(i+1)%a.length]).length;
for(let n=5;n<=13;n+=2) for(let bits=0;bits<(1<<n);bits++){
  words++;
  const a=Array.from({length:n},(_,i)=>(bits>>i)&1), same=agree(a);
  if(same===1){
    notCompressible++;
    const candidates=[];
    for(let j=0;j<n;j++){const b=a.slice(); b[j]^=1; if(agree(b)===1)candidates.push(j);}
    if(candidates.length!==2)throw Error("single share positions");
    for(let j of candidates)for(let k of candidates)if(j<k){
      const b=a.slice();b[j]^=1;b[k]^=1;
      if(agree(b)!==3)throw Error("double share");
      sharedPatterns++;
    }
    continue;
  }
  const start=a.findIndex((v,i)=>v!==a[(i+n-1)%n]);
  const clusters=[],used=new Set();
  let left=2;
  if(start===-1){clusters.push({page:a[0],v:[0,1,2],anchor:0});left=0;}
  else{
    let pos=0;
    while(pos<n){
      const j=(start+pos)%n,p=a[j];
      let l=1;
      while(pos+l<n&&a[(start+pos+l)%n]===p)l++;
      const c=Math.min(l-1,left);
      if(c){clusters.push({page:p,v:Array.from({length:c+1},(_,i)=>(j+i)%n),anchor:j});left-=c;}
      pos+=l;
    }
  }
  if(left)throw Error("unable to select two prefix contractions");
  for(const C of clusters)for(const v of C.v){if(used.has(v))throw Error("overlap");used.add(v);}
  const map=new Map();let id=0;
  for(const C of clusters){for(const v of C.v)map.set(v,{id,pg:C.page,anchor:C.anchor});id++;}
  for(let v=0;v<n;v++)if(!map.has(v))map.set(v,{id:id++,pg:-1,anchor:v});
  if(id!==n-2)throw Error("size");
  const edges=new Set();
  for(let i=0;i<n;i++){
    const j=(i+1)%n,x=map.get(i),y=map.get(j);
    if(x.id===y.id)continue;
    if(!(x.pg===a[i]||x.anchor===i)||!(y.pg===a[i]||y.anchor===j))throw Error("boundary lost");
    edges.add([x.id,y.id].sort((a,b)=>a-b).join(","));
  }
  if(edges.size!==n-2)throw Error("cycle lost");
  constructed++;
}
console.log({words,constructed,notCompressible,sharedPatterns});
