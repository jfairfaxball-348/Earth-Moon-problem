// Independent local graph-polynomial expansion audit for alternate annihilation batches.
// No graph-order search; checks coefficient identities proved for arbitrary lengths.
const assert=require("assert");
function polynomial(n,e){
 let P=new Map([[Array(n).fill(0).join(","),1]]);
 for(let[u,v] of e){let N=new Map();for(let[k,c] of P){if(!c)continue;let a=k.split(",").map(Number);a[u]++;let s=a.join(",");N.set(s,(N.get(s)||0)+c);a[u]--;a[v]++;s=a.join(",");N.set(s,(N.get(s)||0)-c)}P=N}
 return P;
}
function cycle(n){return Array.from({length:n},(_,i)=>[i,(i+1)%n])}
function check(n,e,a,w,expected){let P=polynomial(n,e),c=P.get(a.join(","))||0;assert(c!==0,"zero AT");let T=a.map((_,i)=>w.reduce((s,z,j)=>{let b=a.slice();b[i]++;b[j]--;return s+z*(P.get(b.join(","))||0)},0)/c);
 assert(expected(T),"wrong transfer "+JSON.stringify({n,T,a,w}));return {c,T};}
let cases=[];
cases.push({type:"diamond",...check(4,[[0,1],[0,2],[0,3],[1,2],[2,3]],[1,1,2,1],[1,1,1,1],T=>T.join()==="0,1,0,1")});
for(let n=4;n<=14;n+=2){let e=cycle(n),a=Array(n).fill(1),w=Array(n).fill(0);w[0]=w[1]=w[n-1]=1;let x=check(n,e,a,w,T=>T.reduce((s,v)=>s+v,0)===1.5);cases.push({type:"even_cycle_through_gate",n,c:x.c});
 // All two- and three-contact patterns at fixed local lengths.
 let count=0,Pcycle=polynomial(n,e);
 for(let mask=1;mask<1<<n;mask++){
  let marks=Array.from({length:n},(_,i)=>mask>>i&1);let k=marks.reduce((s,x)=>s+x,0);if(k>3)continue;
  let D=marks.reduce((s,x,i)=>s+x*(i%2?-1:1),0);
  let P=Pcycle,c=P.get(a.join(",")),T=a.map((_,i)=>marks.reduce((s,z,j)=>{let b=a.slice();b[i]++;b[j]--;return s+z*(P.get(b.join(","))||0)},0)/c);
  assert(T.reduce((s,x)=>s+x,0)===k/2);assert(marks.reduce((s,z,i)=>s+z*T[i],0)===(k+D*D)/2);count++;
 }
 cases.push({type:"even_cycle_external_gate",n,count});
 for(let b=2;b<=n-2;b+=2){let a=Array(n).fill(1),w=Array(n).fill(0);a[b]++;for(let i of [0,b,1,n-1])w[i]=1;let x=check(n,e.concat([[0,b]]),a,w,T=>T[b]===0&&T.reduce((s,v)=>s+v,0)===2);cases.push({type:"same_parity_chord",n,b,c:x.c})}
 for(let b=3;b<=n-3;b+=2){let a=Array(n+1).fill(1),w=Array(n+1).fill(0);a[0]++;w[0]=w[b]=w[n]=1;let g=e.concat([[n,0],[n,b]]);let x=check(n+1,g,a,w,T=>T[0]===1&&T.slice(1).every(v=>v===0));cases.push({type:"paired_odd_path_theta",n,b,c:x.c})}
}
console.log(JSON.stringify({cases,identityChecks:cases.reduce((s,x)=>s+(x.count||1),0),status:"passed"},null,2));