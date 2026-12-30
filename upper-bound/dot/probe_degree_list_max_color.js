// Targeted counterexample probe for the degree-list maximum c-class lemma.
// No result here is used as proof: the analytical augmenting proof is
// DEGREE_LIST_MAX_COLOR_CLASS.md. Exact deterministic pilot, not order enumeration.
let seed=983427;
function rnd(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/2**32}
function pc(x){let r=0;while(x){x&=x-1;r++}return r}
function run(n,ed,ls){
 let adj=Array(n).fill(0);for(let [u,v]of ed){adj[u]|=1<<v;adj[v]|=1<<u}
 let elig=0;for(let i=0;i<n;i++)if(ls[i]&1)elig|=1<<i;
 let target=0;
 for(let m=elig;;m=(m-1)&elig){if(pc(m)>target){let ok=true;for(let x=m;x;x&=x-1){let v=31-Math.clz32(x&-x);if(adj[v]&m){ok=false;break}}if(ok)target=pc(m)}if(!m)break}
 let col=Array(n).fill(-1),best=-1,sol=null;
 function dfs(rem,num){if(num+pc(rem&elig)<=best)return;if(!rem){best=num;sol=col.slice();return}
 let bv=-1,bl=0,z=99;for(let m=rem;m;m&=m-1){let v=31-Math.clz32(m&-m),a=ls[v];for(let q=adj[v]&~rem;q;q&=q-1){let w=31-Math.clz32(q&-q);a&=~(1<<col[w])}let k=pc(a);if(k<z){z=k;bv=v;bl=a;if(!k)return}}
 for(let b=bl;b;b&=b-1){let c=31-Math.clz32(b&-b);col[bv]=c;dfs(rem^(1<<bv),num+(c===0));col[bv]=-1;if(best===target)return}}
 dfs((1<<n)-1,0);return {target,best,sol}
}
let tested=0,found=null;
outer:for(let n=4;n<=12;n++)for(let t=0;t<5000;t++){
 let ed=[],d=Array(n).fill(0),pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
 for(let i=pairs.length-1;i>0;i--){let j=(rnd()*(i+1))|0;[pairs[i],pairs[j]]=[pairs[j],pairs[i]]}
 for(let [u,v]of pairs)if(d[u]<4&&d[v]<4&&rnd()<.6){d[u]++;d[v]++;ed.push([u,v])}
 if(d.some(x=>!x))continue;
 let ls=d.map(k=>{let l=0;while(pc(l)<k)l|=1<<((rnd()*4)|0);return l});
 let r=run(n,ed,ls);tested++;if(r.best>=0&&r.best<r.target){found={n,ed,ls,r,tested};break outer}
}
console.log(JSON.stringify({tested,found}));
// Observed V8 pilot: {"tested":41798,"found":null}
