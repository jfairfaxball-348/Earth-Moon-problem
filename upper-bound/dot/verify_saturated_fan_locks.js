// Targeted local list-lock audit for HUB_SATURATED_FAN_LOCKS.md.
// Tests list classifications; it is NOT a graph-order exclusion.
function pop(x){let n=0;while(x){x&=x-1;n++}return n}
function bits(x){let a=[];while(x){let b=x&-x;a.push(b);x^=b}return a}
function result(S,L,c){
  const r=L.length, A=L.slice(); A[0]&=~c;A[r-1]&=~c;
  const center=S&~c;let path=false,good=false;
  function dfs(i,prev,used){
    if(good)return;
    if(i===r){path=true;if(center&~used)good=true;return}
    let choices=A[i]&~prev;
    for(const b of bits(choices))dfs(i+1,b,used|b)
  }
  dfs(0,0,0);return good?0:path?2:1 // 1 path bad, 2 center bad
}
let stats={cases:0,double:0,pathBad:0,oversized:0,canonical:0};
function check(S,L,mask,expected=null){
  stats.cases++;
  const r=L.length,bad=bits(mask).filter(c=>result(S,L,c));
  if(bad.some(c=>result(S,L,c)===1)){stats.pathBad++;if(bad.length!==1)throw Error('path bad plus another '+JSON.stringify({S,L,bad}))}
  if(bad.length>2)throw Error('too many bad '+JSON.stringify({S,L,bad}));
  if(pop(S)>r+1||L.some(x=>pop(x)>2)){stats.oversized++;if(bad.length>1)throw Error('oversized double bad')}
  if(expected!==null){stats.canonical++;if(bad.reduce((a,b)=>a|b,0)!==expected)throw Error('canonical mismatch')}
  if(bad.length===2){
    stats.double++;
    if(pop(S)!==r+1||L.some(x=>pop(x)!==2))throw Error('bad non-tight');
    for(const c of bits(mask)){
      const pos=L.map((x,i)=>x&c?i:-1).filter(i=>i>=0);
      if(!(S&c)){if(pos.length)throw Error('outside palette');continue}
      if(bad.includes(c)){if(pos.length!==1||!(pos[0]===0||pos[0]===r-1))throw Error('singleton bad');}
      else if(pos.length!==2||pos[1]!==pos[0]+1)throw Error('double adjacent');
    }
  }
}
function subsets(mask,ns){return Array.from({length:mask+1},(_,i)=>i).filter(i=>ns.includes(pop(i)))}
// Exhaustive 3-rim private path on five-color palette, lists size 2 or 3,
// center size 4 or 5. All h labels tested, including outside center palette.
const smallMask=31,ls=subsets(smallMask,[2,3]);
for(const S of subsets(smallMask,[4,5]))for(const a of ls)for(const b of ls)for(const c of ls)check(S,[a,b,c],smallMask)
let seed=773;function rand(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function sample(list,n){let a=list.slice();for(let i=a.length-1;i>0;i--){let j=rand(i+1);[a[i],a[j]]=[a[j],a[i]]}return a.slice(0,n).reduce((a,b)=>a|b,0)}
for(const r of [5,7,9]){
  const colors=Array.from({length:r+2},(_,i)=>1<<i),mask=colors.reduce((a,b)=>a|b,0);
  for(let i=0;i<20000;i++){
    const S=sample(colors,r+1+(rand(4)===0?1:0));
    const L=Array.from({length:r},()=>sample(colors,2+(rand(5)===0?1:0)));
    check(S,L,mask);
  }
  for(let j=0;j<500;j++){
    const order=colors.slice();for(let i=order.length-1;i>0;i--){let t=rand(i+1);[order[i],order[t]]=[order[t],order[i]]}
    const S=order.slice(0,r+1).reduce((a,b)=>a|b,0);
    const chain=Array.from({length:r},(_,i)=>order[i]|order[i+1]);check(S,chain,mask,order[0]|order[r])
    const match=[order[0]|order[1]];for(let i=2;i<r+1;i+=2)match.push(order[i]|order[i+1],order[i]|order[i+1]);check(S,match,mask,order[0]|order[1])
  }
}
console.log(JSON.stringify(stats));
