// Run: node double_triple_checks.mjs
import assert from 'node:assert/strict';
for(let t of [4,5]){
 let sols=[];
 const recur=(arr,left)=>{
  if(arr.length===t){
   let b=[...arr,left];
   let incid=b.reduce((s,n,i)=>s+n*i,0);
   let triples=b.reduce((s,n,i)=>s+n*i*(i-1)*(i-2)/6,0);
   if(incid>=7*t&&triples<=t*(t-1)*(t-2)/6)sols.push(b);
   return;
  }
  for(let j=0;j<=left;j++)recur([...arr,j],left-j);
 };
 recur([],12);
 assert.deepEqual(sols,t===4?[[0,0,8,4,0]]:[]);
 console.log(t,'members:',sols);
}
const sols=[];
for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)for(let c=0;c<=2;c++)
for(let d=0;d<=2;d++)for(let e=0;e<=2;e++)for(let f=0;f<=2;f++){
 if(a+b+c!==4||a+d+e!==4||b+d+f!==4||c+e+f!==4)continue;
 assert(a===f&&b===e&&c===d);
 let weights=[a,b,c].sort((x,y)=>x-y).join('');
 if(!sols.includes(weights))sols.push(weights);
}
assert.deepEqual(sols.sort(),['022','112']);
console.log('opposite-edge patterns:',sols);
