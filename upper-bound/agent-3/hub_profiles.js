"use strict";
// Enumerate exact degree-list profiles up to global colour symmetry, with a separate direct backtracker.
function enumerateProfiles(k,sizes,visit,budget=50000){
  if(!Number.isInteger(k)||k<1||sizes.some(s=>!Number.isInteger(s)||s<0||s>k)||!Number.isInteger(budget)||budget<1)throw Error("invalid profile domain");
  const lists=Array(sizes.length);let count=0,complete=true;
  function row(i,groups){
    if(!complete)return;
    if(i===sizes.length){if(count===budget){complete=false;return}count++;visit(lists);return}
    const take=Array(groups.length).fill(0),suffix=Array(groups.length+1).fill(0);
    for(let j=groups.length-1;j>=0;j--)suffix[j]=suffix[j+1]+groups[j].length;
    function select(j,left){
      if(!complete)return;
      if(j===groups.length){if(left!==0)return;const next=[],list=[];for(let p=0;p<groups.length;p++){const g=groups[p],yes=g.slice(0,take[p]),no=g.slice(take[p]);if(no.length)next.push(no);if(yes.length){next.push(yes);list.push(...yes)}}lists[i]=list;row(i+1,next);return}
      for(let t=Math.max(0,left-suffix[j+1]);t<=Math.min(left,groups[j].length)&&complete;t++){take[j]=t;select(j+1,left-t)}
    }
    select(0,sizes[i]);
  }
  row(0,[Array.from({length:k},(_,i)=>i)]);return {count,complete};
}

function independentExtend(n,edges,lists){
  const order=Array.from({length:n},(_,i)=>i).sort((u,v)=>lists[u].length-lists[v].length),prior=order.map((v,i)=>order.slice(0,i).filter(w=>edges.some(([a,b])=>a===v&&b===w||b===v&&a===w))),colors=Array(n).fill(-1);
  function rec(i){if(i===n)return true;const v=order[i];for(const c of lists[v])if(prior[i].every(w=>colors[w]!==c)){colors[v]=c;if(rec(i+1))return true}colors[v]=-1;return false}
  return rec(0);
}

function exactBad(n,edges,N,lists,k){
  return Array.from({length:k},(_,i)=>i).filter(c=>!independentExtend(n,edges,lists.map((p,v)=>N.includes(v)?p.filter(x=>x!==c):p)));
}

function runProfileTests(){
  const path3=[[0,1],[1,2]],path4=[[0,1],[1,2],[2,3]],tri=[[0,1],[1,2],[2,0]],cycle=[[0,1],[1,2],[2,3],[3,4],[4,0]],K4=[];for(let u=0;u<4;u++)for(let v=u+1;v<4;v++)K4.push([u,v]);
  const cases=[
    ["isolated",1,[],[0],1],["edge_full",2,[[0,1]],[0,1],2],["even_path_pair",3,path3,[0,2],1],["path_three",3,path3,[0,1,2],1],["odd_path_pair",4,path4,[0,3],2],["path_four",4,path4,[0,1,2,3],2],["star_three",4,[[0,1],[0,2],[0,3]],[1,2,3],1],["triangle_partial",3,tri,[0,1],1],["triangle_full",3,tri,[0,1,2],3],["K4_partial",4,K4,[0,1,2],1],["K4_full",4,K4,[0,1,2,3],4],["C5_three",5,cycle,[0,1,3],1],["C5_all",5,cycle,[0,1,2,3,4],3]
  ];const records=[];
  for(const [name,n,edges,N,cap] of cases){
    const sizes=Array.from({length:n},(_,i)=>edges.filter(e=>e.includes(i)).length+Number(N.includes(i)));let max=0,witness=null;
    const result=enumerateProfiles(11,sizes,L=>{const bad=exactBad(n,edges,N,L,11);if(bad.length>cap)throw Error("bound failed: "+name);if(bad.length>max){max=bad.length;witness={lists:L.map(p=>p.slice()),bad}}},50000);
    records.push({name,n,edges,N,sizes,cap,...result,max,witness});
  }
  const e=[[0,1],[1,2],[2,0],[2,3],[3,4],[4,5],[5,3]],N=[0,1,4,5],L=Array.from({length:6},()=>[0,1,2]);const b=exactBad(6,e,N,L,11);if(JSON.stringify(b)!=="[0,1,2]")throw Error("signed two-triangle sharpness");
  return {records,linked_triangles_sharpness:{n:6,edges:e,N,lists:L,bad:b},complete_profiles:records.reduce((s,r)=>s+r.count,0)};
}

if(typeof module!=="undefined"){module.exports={enumerateProfiles,independentExtend,exactBad,runProfileTests};if(require.main===module)console.log(JSON.stringify(runProfileTests(),null,2));}
