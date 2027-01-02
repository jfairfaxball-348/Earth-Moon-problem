// Targeted witness that flat palette profiles and full vacancy orbits
// can coexist even in an irregular planar critical graph. Not an Earth-Moon
// search or a bounded-order exclusion.
const n=7,k=3,E=[[0,2],[0,3],[1,2],[1,3],[2,3],[4,5],[4,6],[5,6],[0,4],[1,5],[1,6]];
const N=Array.from({length:n},(_,v)=>E.filter(e=>e.includes(v)).map(e=>e[0]===v?e[1]:e[0]));
function check(ok,msg){if(!ok)throw Error(msg)}
function colorings(omit){
  const result=[],c=Array(n).fill(-1);
  function go(v){
    if(v===n){result.push(c.slice());return}
    if(v===omit){go(v+1);return}
    for(let a=0;a<k;a++)if(N[v].every(w=>c[w]!==a)){c[v]=a;go(v+1);c[v]=-1}
  }
  go(0);return result
}
const energy=c=>E.filter(([v,w])=>c[v]>=0&&c[w]>=0&&c[v]<2&&c[w]<2).length;
const profile=c=>Array.from({length:k},(_,a)=>c.filter(x=>x===a).length).sort((a,b)=>a-b).join(",");
check(colorings(-1).length===0,"not critical");
const per=Array.from({length:n},(_,v)=>colorings(v));
check(per.every(cs=>cs.length>0),"not vertex-critical");
check(per.every(cs=>cs.every(c=>profile(c)==="2,2,2")),"profile not flat");
check(per.every(cs=>Math.min(...cs.map(energy))===2),"energy not flat");
function components(states,leaf){
  let index=new Map(states.map((c,i)=>[c.join(","),i])),seen=new Set(),out=[];
  const grp=a=>a<2?0:1;
  for(let i=0;i<states.length;i++){
    if(seen.has(i))continue;
    let queue=[i],pos=new Set;seen.add(i);
    for(let j=0;j<queue.length;j++){
      const c=states[queue[j]],v=c.indexOf(-1);pos.add(v);
      for(let w of N[v]){
        if(N[v].filter(x=>c[x]===c[w]).length!==1)continue;
        if(leaf){
          let g=grp(c[w]),d=g===0?1:0;
          if(N[v].filter(x=>grp(c[x])===g).length!==d+1)continue;
          if(N[w].filter(x=>x!==v&&grp(c[x])===g).length!==d)continue;
        }
        let b=c.slice();b[v]=c[w];b[w]=-1;
        const h=index.get(b.join(","));
        check(h!==undefined,"illegal move or departed minimum energy");
        if(!seen.has(h)){seen.add(h);queue.push(h)}
      }
    }
    out.push({states:queue.length,positions:[...pos].sort((a,b)=>a-b)});
  }
  return out
}
const all=per.flat(),mins=all.filter(c=>energy(c)===2);
const ordinary=components(all,false),leaf=components(mins,true);
check(ordinary.length===1&&ordinary[0].positions.length===n,"ordinary support not full");
check(leaf.length===1&&leaf[0].positions.length===n,"leaf support not full");
console.log(JSON.stringify({n,edges:E,degrees:N.map(xs=>xs.length),deletionCounts:per.map(cs=>cs.length),profile:"2,2,2",minimumEnergy:2,ordinary,leaf},null,2));
