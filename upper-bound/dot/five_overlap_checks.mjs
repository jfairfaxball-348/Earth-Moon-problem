// Exact small-parameter checks for FIVE_OVERLAP_SINGLETON_TRIPLES.md.
// Run: node five_overlap_checks.mjs
import assert from 'node:assert/strict';
let minByEdges=[Infinity,Infinity,Infinity,Infinity];
let examples=0;
for(let mask=1;mask<8;mask++){
 const edges=[[0,1],[0,2],[1,2]].filter((_,i)=>mask>>i&1);
 let d=[0,0,0];for(const [i,j] of edges){d[i]++;d[j]++}
 for(let k0=3;k0<=5;k0++)for(let k1=3;k1<=5;k1++)for(let k2=3;k2<=5;k2++){
  let k=[k0,k1,k2];
  // For any unsafe triple vertex the pair intersections with R
  // cannot both have size 3: 2+2+4<9.
  if(edges.some(([i,j])=>k[i]===3&&k[j]===3))continue;
  let lower=d.reduce((s,di,i)=>s+(di?(k[i]-di)*(7-k[i]):0),0);
  minByEdges[edges.length]=Math.min(minByEdges[edges.length],lower);
  examples++;
 }
}
assert.deepEqual(minByEdges.slice(1),[16,20,16]);
console.log('safe-open-pair bounds, 1/2/3 unsafe edges:',minByEdges.slice(1),'across',examples,'parameter cases');
for(const [minN,q] of [[17,70],[15,62]]){
 let possible=[];
 for(let a=1;a<=10;a++)for(let b=0;b<=20;b++){
  if(10*(a-1)-6*b<0)continue;
  if((13*minN-83)*a+42*b>7*(q-22))continue;
  possible.push([a,b]);
 }
 assert.deepEqual(possible,[[1,0],[2,0],[2,1]]);
 console.log('witness counts for',minN,q,possible);
}
let count=0;
for(let s=0;s<=12;s++)for(let d=0;d<=12;d++)for(let e=0;e<=12;e++){
 if(s+d+e>12||s+2*d<21)continue;
 assert(s+2*e<=3);count++;
}
console.log('deferred-seed constraints verified:',count,'cases');
