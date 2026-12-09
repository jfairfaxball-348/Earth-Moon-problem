"use strict";
// Agent 3: exact colour-class reduction; see COLOUR_CLASS_OBSTRUCTIONS.md.
// Standalone, no dependencies. k<=16 is a bitmask implementation limit.
function library(){
  "use strict";
  const assert=(x,msg="assertion failed")=>{if(!x)throw Error(msg)};
  const seq=n=>Array.from({length:n},(_,i)=>i);
  const pop=x=>{let n=0;for(;x;x&=x-1)n++;return n};
  const bits=(x,k)=>seq(k).filter(c=>x&(1<<c));
  const mask=(a,k)=>{assert(Array.isArray(a)&&a.every(c=>Number.isInteger(c)&&c>=0&&c<k)&&new Set(a).size===a.length,"invalid list");return a.reduce((s,c)=>s|(1<<c),0)};
  function graph(n,edges){
    assert(Number.isInteger(n)&&n>=1,"bad order");const g=seq(n).map(()=>[]);
    for(const [u,v] of edges){assert(Number.isInteger(u)&&Number.isInteger(v)&&u>=0&&v>=0&&u<n&&v<n&&u!==v&&!g[u].includes(v),"bad edge");g[u].push(v);g[v].push(u)}
    const seen=new Set([0]),q=[0];for(const v of q)for(const w of g[v])if(!seen.has(w)){seen.add(w);q.push(w)}
    assert(q.length===n,"patch must be connected");return g;
  }
  function blocks(g){
    let tick=0;const disc=g.map(()=>0),low=g.map(()=>0),stack=[],out=[];
    function dfs(v,p){disc[v]=low[v]=++tick;
      for(const w of g[v])if(!disc[w]){stack.push([v,w]);dfs(w,v);low[v]=Math.min(low[v],low[w]);if(low[w]>=disc[v]){
        const e=[];let a;do{a=stack.pop();e.push(a)}while(a[0]!==v||a[1]!==w);
        const vs=[...new Set(e.flat())].sort((a,b)=>a-b),deg=vs.map(u=>e.filter(x=>x.includes(u)).length),s=vs.length;
        out.push({v:vs,d:deg.every(x=>x===s-1)?s-1:s%2===1&&deg.every(x=>x===2)?2:null});
      }}else if(w!==p&&disc[w]<disc[v]){stack.push([v,w]);low[v]=Math.min(low[v],disc[w])}
    }dfs(0,-1);assert(!stack.length);return out;
  }
  function peel(B,vec){
    const a=vec.slice(),coef=B.map(()=>0),active=new Set(seq(B.length));
    while(active.size){let v=-1,j=-1;for(let u=0;u<a.length;u++){const js=[...active].filter(b=>B[b].v.includes(u));if(js.length===1){v=u;j=js[0];break}}assert(v>=0,"block incidence cycle");coef[j]=a[v];for(const w of B[j].v)a[w]-=coef[j];active.delete(j)}
    return {coef,res:a};
  }
  function greedy(g,A){
    const p=[];for(let v=0;v<g.length;v++){let a=A[v];for(const w of g[v])if(w<v)a&=~(1<<p[w]);assert(a,"greedy slack failure");p[v]=Math.log2(a&-a)}return p;
  }
  function degreeObstruction(g,B,A,k){
    if(A.some((a,v)=>pop(a)!==g[v].length)||B.some(b=>b.d===null))return false;
    const count=B.map(()=>0);
    for(let c=0;c<k;c++){const z=peel(B,A.map(a=>(a>>c)&1));if(z.res.some(Boolean)||z.coef.some(x=>x!==0&&x!==1))return false;z.coef.forEach((x,j)=>count[j]+=x)}
    return count.every((x,j)=>x===B[j].d);
  }
  function problem(input){
    const {low_n:n,high_n:t,low_edges:E,high_edges:F,cross_edges:X,k=11}=input;assert(Number.isInteger(k)&&k>=1&&k<=16,"k must be 1..16");
    const G=graph(n,E),H=graph(t,F),B=blocks(G),HB=blocks(H);assert(B.every(b=>b.d!==null),"low patch not Gallai");
    const marks=seq(t).map(()=>seq(n).map(()=>0));for(const [v,h] of X){assert(Number.isInteger(v)&&Number.isInteger(h)&&v>=0&&v<n&&h>=0&&h<t&&!marks[h][v],"bad cross edge");marks[h][v]=1}
    const inc=seq(n).map(v=>seq(B.length).filter(b=>B[b].v.includes(v))),P=marks.map(m=>peel(B,m)),lm=G.map((ns,v)=>ns.length+marks.reduce((s,m)=>s+m[v],0)),hm=input.high_min||H.map(ns=>ns.length+1);
    assert(hm.length===t&&hm.every((s,h)=>Number.isInteger(s)&&s>=H[h].length+1),"bad high_min");
    return {n,t,k,G,H,B,HB,marks,inc,P,lm,hm};
  }
  function fixed(p,A){
    const {n,t,k,H,B,HB,marks,inc,P,lm,hm}=p;assert(A.length===t&&A.every((a,h)=>pop(a)>=hm[h]&&a<(1<<k)),"bad high lists");
    const no=(reason,extra={})=>({status:"REDUCIBLE",reason,...extra});
    if(lm.some(s=>s>k))return {status:"VACUOUS",reason:"low list minimum exceeds palette"};
    const phi=greedy(H,A),on=B.map(()=>0),off=B.map(()=>0),blocked=seq(n).map(()=>0);
    for(let h=0;h<t;h++)for(let v=0;v<n;v++)if(marks[h][v]){const b=1<<phi[h];if(blocked[v]&b)return no("baseline repeated hub colour",{v,h});blocked[v]|=b}
    for(let c=0;c<k;c++){
      const ref=seq(t).filter(h=>phi[h]===c),eligible=seq(t).filter(h=>A[h]&(1<<c));
      const sum=(I,key,len)=>seq(len).map(i=>I.reduce((s,h)=>s+P[h][key][i],0));
      const r0=sum(ref,"res",n),w0=sum(ref,"coef",B.length),lo=w0.slice(),hi=w0.slice();
      let fail=null;
      function visit(I){if(fail)return;const r=sum(I,"res",n);if(r.some((x,i)=>x!==r0[i])){fail=no("colour-class quotient varies",{c,I,ref});return}
        const w=sum(I,"coef",B.length);for(let j=0;j<B.length;j++){lo[j]=Math.min(lo[j],w[j]);hi[j]=Math.max(hi[j],w[j]);if(hi[j]-lo[j]>1){fail=no("colour-class coefficient width",{c,block:B[j].v,lo:lo[j],hi:hi[j],I,ref});return}}
      }
      if(!degreeObstruction(H,HB,A.map(a=>a&~(1<<c)),k))visit([]);
      for(let i=0;i<eligible.length&&!fail;i++){const h=eligible[i];visit([h]);for(let j=i+1;j<eligible.length&&!fail;j++){const l=eligible[j];if(H[h].includes(l))continue;visit([h,l]);for(let z=j+1;z<eligible.length&&!fail;z++){const u=eligible[z];if(!H[h].includes(u)&&!H[l].includes(u))visit([h,l,u])}}}
      if(fail)return fail;
      for(let j=0;j<B.length;j++){if(hi[j]>w0[j])on[j]|=1<<c;if(lo[j]<w0[j])off[j]|=1<<c;}
    }
    const choices=B.map((b,j)=>{const forbid=off[j]|b.v.reduce((s,v)=>s|blocked[v],0),out=[];
      for(let a=0;a<(1<<k);a++)if(pop(a)===b.d&&(a&on[j])===on[j]&&!(a&forbid))out.push(a);
      return out});
    if(choices.some(a=>!a.length))return no("forced block palette capacity",{block:B[choices.findIndex(a=>!a.length)].v});
    const memo=new Map();
    function vertex(v,parent,pm){
      const key=[v,parent,pm].join(",");if(memo.has(key))return memo.get(key);
      let states=new Map([[pm,[]]]);
      for(const j of inc[v].filter(j=>j!==parent)){
        const sub=[];for(const a of choices[j]){let rows=[[j,a]],ok=true;for(const w of B[j].v)if(w!==v){const child=vertex(w,j,a);if(child===null){ok=false;break}rows=rows.concat(child)}if(ok)sub.push([a,rows])}
        const next=new Map();for(const [used,rows] of states)for(const [a,child] of sub)if(!(used&a)&&!next.has(used|a))next.set(used|a,rows.concat(child));states=next;if(!states.size)break;
      }
      const ans=states.size?states.values().next().value:null;memo.set(key,ans);return ans;
    }
    const solution=vertex(0,-1,0);if(solution===null)return no("block-incidence palette packing");
    const base=B.map(()=>0);for(const [j,a] of solution)base[j]=a;
    const L=inc.map((js,v)=>js.reduce((a,j)=>a|base[j],blocked[v]));
    assert(L.every((a,v)=>pop(a)===lm[v]),"incorrect witness sizes");
    return {status:"ABSTRACT_OBSTRUCTION",reason:"exact colour-class test",high_lists:A.map(a=>bits(a,k)),low_lists:L.map(a=>bits(a,k)),baseline:phi,block_palettes:base.map(a=>bits(a,k))};
  }
  function analyzeFixed(input){const p=problem(input);assert(input.high_lists,"high_lists required");return fixed(p,input.high_lists.map(a=>mask(a,p.k)))}
  function all(input,budget=100000){
    const p=problem(input),{k,hm,lm}=p;if([...hm,...lm].some(s=>s>k))return {status:"VACUOUS",profiles:0};
    let count=0,answer=null,aborted=false;const A=[];
    function rec(h,groups){
      if(answer||aborted)return;
      if(h===p.t){if(count>=budget){aborted=true;return}count++;const z=fixed(p,A);if(z.status==="ABSTRACT_OBSTRUCTION")answer=z;return}
      function choose(i,left,a,next){if(answer||aborted)return;if(i===groups.length){if(!left){A[h]=a;rec(h+1,next)}return}
        const g=groups[i],s=groups.slice(i+1).reduce((z,x)=>z+x.length,0);
        for(let j=Math.max(0,left-s);j<=Math.min(g.length,left);j++){const take=g.slice(0,j),rest=g.slice(j);choose(i+1,left-j,a|take.reduce((z,c)=>z|(1<<c),0),next.concat(take.length?[take]:[],rest.length?[rest]:[]))}}
      choose(0,hm[h],0,[]);
    }
    rec(0,[seq(k)]);
    return answer?{...answer,profiles:count}:aborted?{status:"UNKNOWN",profiles:count}:{status:"REDUCIBLE",reason:"all canonical high-list profiles excluded",profiles:count};
  }
  function direct(input,L){
    const n=input.low_n,t=input.high_n,g=seq(n+t).map(()=>[]),E=input.low_edges.concat(input.high_edges.map(([a,b])=>[a+n,b+n]),input.cross_edges.map(([v,h])=>[v,h+n]));
    for(const [v,w] of E){g[v].push(w);g[w].push(v)}
    const a=seq(n+t).map(()=>-1);
    function dfs(){let u=-1,opt=null;for(let v=0;v<a.length;v++)if(a[v]<0){const f=L[v].filter(c=>g[v].every(w=>a[w]!==c));if(!f.length)return false;if(opt===null||f.length<opt.length){u=v;opt=f}}
      if(u<0)return true;for(const c of opt){a[u]=c;if(dfs())return true}a[u]=-1;return false}
    return dfs();
  }
  function tests(){
    const p3=[[0,1],[1,2]],p4=p3.concat([[2,3]]),edge=[[0,1]],tri=[[0,1],[1,2],[2,0]],path3=[[0,1],[1,2]];
    function sample(n,E,t,F,marks,k,high_min){return {low_n:n,low_edges:E,high_n:t,high_edges:F,cross_edges:marks.flatMap((vs,h)=>vs.map(v=>[v,h])),k,...(high_min?{high_min}:{})}}
    const named=[
      ["opposed_bridge",sample(4,p4,2,edge,[[0,3],[1,2]],11)],
      ["same_bridge",sample(3,p3,2,edge,[[0,1],[0,1]],11)],
      ["different_bridges",sample(3,p3,2,edge,[[0,1],[1,2]],11)],
      ["same_nonzero",sample(3,p3,2,edge,[[0,2],[0,2]],11)],
      ["mixed_nonzero",sample(3,p3,2,edge,[[0,2],[0,1]],11)],
      ["nonclique_opposed",sample(4,p4,3,path3,[[0,3],[1,2],[0,3]],11)],
      ["triangle_all_zero",sample(3,tri,2,edge,[[0,1,2],[0,1,2]],5)],
      ["high_slack",sample(4,p4,2,edge,[[0,3],[1,2]],11,[3,2])]
    ];
    const output=named.map(([name,x])=>{const z=all(x);if(z.status==="ABSTRACT_OBSTRUCTION")assert(!direct(x,z.low_lists.concat(z.high_lists)),name+" witness colours");assert(z.status!=="UNKNOWN");return {name,...z}});
    assert(output[0].status==="REDUCIBLE"&&output[1].status==="ABSTRACT_OBSTRUCTION"&&output[3].status==="ABSTRACT_OBSTRUCTION"&&output[4].status==="REDUCIBLE"&&output[5].status==="REDUCIBLE");
    // Independent exhaustive fixed-high-list comparisons for all pairs of 2-mark
    // low P3/P4 hubs, k=4. No high-list symmetry used in this test.
    let fixedProfiles=0,lowProfiles=0,obstructions=0,reducible=0;
    for(const [n,E] of [[3,p3],[4,p4]]){
      const pairs=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)pairs.push([i,j]);
      for(const x of pairs)for(const y of pairs){const inp=sample(n,E,2,edge,[x,y],4),p=problem(inp);
        if(p.lm.some(s=>s>4))continue;
        const masks=s=>seq(16).filter(a=>pop(a)===s);
        for(const a of masks(2))for(const b of masks(2)){
          const A=[a,b],z=fixed(p,A),low=p.lm.map(masks),rows=[],high=A.map(v=>bits(v,4));let bad=false;
          function visit(v){if(v===n){lowProfiles++;if(!direct(inp,rows.concat(high)))bad=true;return}for(const m of low[v]){rows[v]=bits(m,4);visit(v+1)}}
          visit(0);fixedProfiles++;assert((z.status==="ABSTRACT_OBSTRUCTION")===bad,"fixed profile mismatch "+JSON.stringify({inp,A,z}));if(bad){obstructions++;assert(!direct(inp,z.low_lists.concat(high)))}else reducible++;
        }
      }
    }
    // Check the small-set extrema lemma over all 5-vertex graphs and weights {-1,0,1} on eligible vertices, using a bounded deterministic sample.
    let smallSetChecks=0;
    let seed=0x19b4;function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
    for(let it=0;it<6000;it++){
      const t=6,w=seq(t).map(()=>rnd(7)-3),E=[];for(let i=0;i<t;i++)for(let j=i+1;j<t;j++)if(rnd(3)===0)E.push([i,j]);const empty=!!rnd(2),small=[],large=[];
      for(let a=empty?0:1;a<(1<<t);a++)if(E.every(([i,j])=>!((a>>i&1)&&(a>>j&1)))){const z=seq(t).reduce((s,i)=>s+((a>>i&1)?w[i]:0),0);large.push(z);if(pop(a)<=3)small.push(z)}
      const width=x=>Math.max(...x)-Math.min(...x);if(width(small)<=1)assert(Math.min(...small)===Math.min(...large)&&Math.max(...small)===Math.max(...large),"small-set extrema failure");smallSetChecks++;
    }
    return {named:output,fixedProfiles,lowProfiles,obstructions,reducible,smallSetChecks};
  }
  return {analyzeFixed,all,tests};
}
const api=library();module.exports=api;
if(require.main===module){const fs=require("fs");const a=process.argv.slice(2);console.log(JSON.stringify(a[0]==="--fixed"?api.analyzeFixed(JSON.parse(fs.readFileSync(a[1],"utf8"))):a[0]==="--all"?api.all(JSON.parse(fs.readFileSync(a[1],"utf8")),a[2]?Number(a[2]):100000):api.tests(),null,2))}
