"use strict";
// Exact multi-hub extension analysis using the block-incidence invariant.
const {graph,components,blocks,verifyLayers}=require("./hub_checker.js");
const {enumerateProfiles,independentExtend}=require("./hub_profiles.js");
function check(x,msg="assertion failed"){if(!x)throw Error(msg)}

function peel(B,vec){
  const a=vec.slice(),coef=Array(B.length).fill(0),active=new Set(B.keys()),inc=a.map((_,v)=>B.map((b,j)=>b.v.includes(v)?j:-1).filter(j=>j>=0));
  while(active.size){const v=inc.findIndex(js=>js.filter(j=>active.has(j)).length===1);check(v>=0,"block incidence is not a forest");const j=inc[v].find(j=>active.has(j));coef[j]=a[v];for(const w of B[j].v)a[w]-=coef[j];active.delete(j)}
  return {coef,residual:a};
}

function staticPalettes(B,inc,f,free,t,k){
  const ucap=t,fcap=k-t,memo=new Map();
  function vertex(v,parent,pu){
    const key=[v,parent,pu].join(",");if(memo.has(key))return memo.get(key);
    let states=new Map(),pF=parent<0?0:f[parent]-pu;
    if(pu<=ucap&&pF<=fcap)states.set(`${pu},${pF}`,{});
    for(const j of inc[v].filter(j=>j!==parent)){
      const choices=[];
      for(let u=0;u<=Math.min(ucap,f[j]);u++){
        if((!free[j]&&u!==0)||f[j]-u>fcap)continue;
        const merged={[j]:u};let ok=true;
        for(const w of B[j].v)if(w!==v){const z=vertex(w,j,u);if(z===null){ok=false;break}Object.assign(merged,z)}
        if(ok)choices.push([u,merged]);
      }
      const next=new Map();
      for(const [key,old] of states){const [a,b]=key.split(",").map(Number);for(const [u,z] of choices){const x=a+u,y=b+f[j]-u;if(x<=ucap&&y<=fcap&&!next.has(`${x},${y}`))next.set(`${x},${y}`,{...old,...z})}}
      states=next;
    }
    const out=states.size?states.values().next().value:null;memo.set(key,out);return out;
  }
  const choices=vertex(0,-1,0);if(choices===null)return null;
  const P=Array(B.length);
  function fill(v,parent){
    const used=new Set(parent<0?[]:P[parent]);
    for(const j of inc[v].filter(j=>j!==parent)){
      const n=choices[j];const a=Array.from({length:t},(_,c)=>c).filter(c=>!used.has(c)).slice(0,n);
      const b=Array.from({length:k-t},(_,c)=>t+c).filter(c=>!used.has(c)).slice(0,f[j]-n);
      check(a.length===n&&b.length===f[j]-n,"palette DP construction");P[j]=a.concat(b);P[j].forEach(c=>used.add(c));
      for(const w of B[j].v)if(w!==v)fill(w,j);
    }
  }
  fill(0,-1);return P;
}

function analyze(input){
  const {low_n:n,high_n:t,low_edges:E,high_edges:F,cross_edges:X,k=11}=input;check(Number.isInteger(n)&&n>0&&Number.isInteger(t)&&t>0&&Number.isInteger(k)&&k>0,"bad order");
  const low=graph(n,E),high=graph(t,F);
  check(components(low).length===1&&components(high).length===1,"both patches must be connected");
  const B=blocks(low);check(B.every(b=>b.d!==null),"low patch must be Gallai");
  const mark=Array.from({length:t},()=>Array(n).fill(0));
  for(const [v,h] of X){check(Number.isInteger(v)&&v>=0&&v<n&&Number.isInteger(h)&&h>=0&&h<t&&!mark[h][v],"bad cross edge");mark[h][v]=1}
  const m=Array.from({length:n},(_,v)=>mark.reduce((s,row)=>s+row[v],0)),low_min=low.map((ns,v)=>ns.length+m[v]),high_min=input.high_min||high.map(ns=>ns.length+1);
  check(high_min.length===t&&high_min.every((x,h)=>Number.isInteger(x)&&x>=high[h].length+1),"hub lower lists must be >= high degree+1");
  const signatures=mark.map(row=>peel(B,row).residual),nonzero=signatures.some(s=>s.some(Boolean)),base={signatures,low_min,high_min};
  const result=(status,reason,extra={})=>({status,reason,...base,...extra});
  if([...low_min,...high_min].some(x=>x>k))return result("VACUOUS","list sizes exceed palette");
  if(!nonzero)return result("UNRESOLVED","all marker signatures zero");
  if(high.some(ns=>ns.length!==t-1))return result("REDUCIBLE","nonclique high patch");
  if(signatures.some(s=>s.some((x,v)=>x!==signatures[0][v])))return result("REDUCIBLE","different signatures");
  if(high_min.some(x=>x>t))return result("REDUCIBLE","extra hub slack");
  const delta=mark.map(row=>peel(B,mark[0].map((x,v)=>x-row[v])));
  check(delta.every(x=>x.residual.every(y=>!y)),"signature mismatch");
  const J=[];
  for(let j=0;j<B.length;j++){
    const vals=delta.map(x=>x.coef[j]),lo=Math.min(...vals),hi=Math.max(...vals);
    if(hi-lo>1)return result("REDUCIBLE","block indicator range",{block:B[j].v,coefficients:vals});
    J[j]=hi===lo?[]:vals.map((x,h)=>x===hi?h:-1).filter(h=>h>=0);
    if(J[j].length>B[j].d)return result("REDUCIBLE","variable block capacity",{block:B[j].v,required:J[j].length,capacity:B[j].d,assigned_hubs:J[j]});
  }
  const inc=low.map((_,v)=>B.map((b,j)=>b.v.includes(v)?j:-1).filter(j=>j>=0)),variable=inc.map(js=>js.some(j=>J[j].length>0)),touch=variable.map((x,v)=>x||m[v]>0);
  for(let v=0;v<n;v++)if(variable[v]){
    for(let h=0;h<t;h++)if(inc[v].filter(j=>J[j].includes(h)).length!==1-mark[h][v])return result("REDUCIBLE","variable blocks do not partition missing hubs",{vertex:v,hub:h});
  }
  const f=B.map((b,j)=>b.d-J[j].length),free=B.map((b,j)=>J[j].length===0&&b.v.every(v=>!touch[v])),P=staticPalettes(B,inc,f,free,t,k);
  if(P===null)return result("REDUCIBLE","static palette capacity");
  const U=Array.from({length:t},(_,i)=>i),L=inc.map((js,v)=>[...new Set(js.flatMap(j=>P[j]).concat(touch[v]?U:[]))].sort((a,b)=>a-b));
  check(L.every((p,v)=>p.length===low_min[v]),"wrong constructed low list sizes");
  check(inc.every(js=>{const s=js.flatMap(j=>P[j]);return new Set(s).size===s.length}),"static overlap");
  for(let v=0;v<n;v++){
    const p=inc[v].flatMap(j=>P[j]);if(touch[v])check(p.every(c=>c>=t),"touched static palette uses hub colour");
    if(variable[v])for(let h=0;h<t;h++)check(inc[v].filter(j=>J[j].includes(h)).length===1-mark[h][v],"variable symbolic witness");
    if(!variable[v])check(mark.every(row=>row[v]===mark[0][v]),"constant marker mismatch");
  }
  return result("ABSTRACT_OBSTRUCTION","exact clique exception",{blocks:B,variable_hubs:J,static_palettes:P,lists:L.concat(Array.from({length:t},()=>U.slice()))});
}

function fullEdges(c){return c.low_edges.concat(c.high_edges.map(([u,v])=>[u+c.low_n,v+c.low_n]),c.cross_edges.map(([v,h])=>[v,c.low_n+h]))}

function sample(name,n,E,t,F,neighbors,k=11,high_min){
  return {name,low_n:n,high_n:t,low_edges:E,high_edges:F,cross_edges:neighbors.flatMap((vs,h)=>vs.map(v=>[v,h])),k,...(high_min?{high_min}:{})};
}

function runTests(){
  const p3=[[0,1],[1,2]],p4=p3.concat([[2,3]]),p5=p4.concat([[3,4]]),tri=[[0,1],[1,2],[2,0]],edge=[[0,1]],star=[[0,1],[0,2],[0,3]],cycle5=p5.concat([[4,0]]);
  const cases=[
    sample("P3_different",3,p3,2,edge,[[0,2],[0,1]]),
    sample("P4_opposite",4,p4,2,edge,[[0,2],[1,3]]),
    sample("P3_identical",3,p3,2,edge,[[0,2],[0,2]]),
    sample("triangle_different",3,tri,2,edge,[[0,1],[0,2]]),
    sample("P5_three_hubs_capacity",5,p5,3,tri,[[0,2],[0,4],[2,4]],5),
    sample("star_three_hubs_obstruction",4,star,3,tri,[[1,2],[1,3],[2,3]],4),
    sample("high_path_nonclique",3,p3,3,p3,[[0,2],[0,2],[0,2]],5),
    sample("high_odd_cycle_nonclique",3,p3,5,cycle5,Array.from({length:5},()=>[0,2]),6),
    sample("P3_extra_hub_slack",3,p3,2,edge,[[0,2],[0,2]],5,[3,2])
  ];
  const records=[];
  function audit(c,budget=1000000){
    const a=analyze(c),sizes=a.low_min.concat(a.high_min),e=fullEdges(c),n=c.low_n+c.high_n;let fails=0,first=null;
    check(a.status!=="VACUOUS","unexpected vacuous test");
    if(a.status==="ABSTRACT_OBSTRUCTION")check(!independentExtend(n,e,a.lists),"constructed list witness extends");
    const res=enumerateProfiles(c.k,sizes,L=>{if(!independentExtend(n,e,L)){fails++;if(!first)first=L.map(p=>p.slice());check(a.status!=="REDUCIBLE",`reducibility false: ${c.name}`)}},budget);
    if(res.complete&&a.status==="ABSTRACT_OBSTRUCTION")check(fails>0,"enumeration missed constructed witness");
    return {input:c,analysis:a,...res,fails,first};
  }
  for(const c of cases)records.push(audit(c));
  check(records[4].analysis.reason==="variable block capacity","expected variable capacity");
  check(records[5].analysis.status==="ABSTRACT_OBSTRUCTION","expected star obstruction");
  const small=[];
  for(const [n,E] of [[3,p3],[4,p4]]){
    const pairs=[];for(let u=0;u<n;u++)for(let v=u+1;v<n;v++)pairs.push([u,v]);
    for(const x of pairs)for(const y of pairs){
      const c=sample(`P${n}_${x.join("")}_${y.join("")}`,n,E,2,edge,[x,y],4);small.push(audit(c,100000));
    }
  }
  check(records.every(r=>r.complete)&&small.every(r=>r.complete),"incomplete test");
  return {records,small,summary:{named_cases:records.length,named_profiles:records.reduce((s,r)=>s+r.count,0),small_cases:small.length,small_profiles:small.reduce((s,r)=>s+r.count,0),small_classified:small.filter(r=>r.analysis.status!=="UNRESOLVED").length}};
}

function literalObstruction(){
  const c=sample("same_endpoint_pair",3,[[0,1],[1,2]],2,[[0,1]],[[0,2],[0,2]],11),a=analyze(c);
  const targets=[[0,1,2],[2,3],[0,1,3],[0,1],[0,1]];
  check(!independentExtend(5,fullEdges(c),targets),"literal witness lists extend");
  const layers=[fullEdges(c),[]],rotations=[[[1,3,4],[0,2],[1,4,3],[0,2,4],[0,3,2]],Array.from({length:5},()=>[])],colors=Array(5).fill(null),full=[0,1,0,1,2];
  for(let v=0;v<5;v++)for(let col=0;col<11;col++)if(!targets[v].includes(col)){const w=colors.length;colors.push(col);layers[0].push([v,w]);rotations[0][v].push(w);rotations[0].push([v]);rotations[1].push([]);full.push((full[v]+1)%3)}
  const n=colors.length,edges=layers.flat(),interior=[0,1,2,3,4],g=graph(n,edges);
  check(g.slice(0,5).every((ns,v)=>ns.length===(v<3?11:12)),"literal degrees");
  check(edges.every(([u,v])=>full[u]!==full[v]),"literal proper colouring");
  const sphere=verifyLayers(n,layers,rotations);
  return {n,edges,layers,rotations,interior,colors,lists:targets,proper_three_coloring:full,sphere,low_vertices:[0,1,2],hubs:[3,4],analysis:a};
}

function detectSmallPatches(n,edges){
  const G=graph(n,edges),L=G.map((a,v)=>a.length===11?v:-1).filter(v=>v>=0),lowSet=new Set(L),seen=new Set(),counts={low_triples:0,hub_components:0,reducible:0,obstruction:0,unresolved:0};let first=null;
  for(const mid of L){const ns=G[mid].filter(w=>lowSet.has(w));for(let i=0;i<ns.length;i++)for(let j=i+1;j<ns.length;j++){
    const C=[mid,ns[i],ns[j]].sort((a,b)=>a-b),key=C.join(",");if(seen.has(key))continue;seen.add(key);counts.low_triples++;
    const candidates=G.map((a,h)=>a.length>=12&&C.filter(v=>a.includes(v)).length>=a.length-10?h:-1).filter(h=>h>=0);
    const comps=components(G,candidates);
    for(const S of comps){
      counts.hub_components++;const e=(V)=>{const out=[];for(let u=0;u<V.length;u++)for(let v=u+1;v<V.length;v++)if(G[V[u]].includes(V[v]))out.push([u,v]);return out};
      const X=[];for(let i=0;i<C.length;i++)for(let j=0;j<S.length;j++)if(G[C[i]].includes(S[j]))X.push([i,j]);
      const high_min=S.map((h,j)=>11-G[h].length+S.filter(w=>G[h].includes(w)).length+X.filter(x=>x[1]===j).length);
      const a=analyze({low_n:C.length,high_n:S.length,low_edges:e(C),high_edges:e(S),cross_edges:X,high_min});
      if(a.status==="REDUCIBLE"){counts.reducible++;if(!first)first={C,S,analysis:a}}else if(a.status==="ABSTRACT_OBSTRUCTION")counts.obstruction++;else counts.unresolved++;
    }
  }}return {counts,first};
}

module.exports={analyze,detectSmallPatches,runTests,literalObstruction};
if(require.main===module){const args=process.argv.slice(2),fs=require("fs");if(args[0]==="--analyze")console.log(JSON.stringify(analyze(JSON.parse(fs.readFileSync(args[1],"utf8"))),null,2));else if(args[0]==="--literal")console.log(JSON.stringify(literalObstruction(),null,2));else if(args[0]==="--scan"){const g=JSON.parse(fs.readFileSync(args[1],"utf8"));console.log(JSON.stringify(detectSmallPatches(g.n||g.num_vertices,g.edges||g.edges_part1.concat(g.edges_part2)),null,2));}else console.log(JSON.stringify(runTests(),null,2));}
