// Independent standard-library replay of the literal graph hypotheses and exact-ten certificate.
// Run: node lower-bound/agent-c/2026-12-10-dense-donor-seam-obstruction/verify.js
function verify(j,i){
 const ck=(x,m)=>{if(!x)throw Error(m)};
 const ek=(a,b)=>a<b?`${a},${b}`:`${b},${a}`;
 const pair=(s)=>s.split(",").map(Number);
 const es=(arr)=>new Set(arr.map(([a,b])=>ek(a,b)));
 const equal=(A,B)=>A.size===B.size&&[...A].every(x=>B.has(x));
 const inter=(A,B)=>new Set([...A].filter(x=>B.has(x)));
 const vs=(E)=>new Set([...E].flatMap(pair));
 const canColor=(E,k)=>{
   const V=[...vs(E)].sort((a,b)=>a-b),idx=new Map(V.map((v,p)=>[v,p])),A=V.map(()=>new Set());
   for(const e of E){const [a,b]=pair(e).map(v=>idx.get(v));A[a].add(b);A[b].add(a)}
   const C=V.map(()=>-1);let calls=0;
   function rec(used,left){
     calls++;if(!left)return true;
     let u=-1,F=null;
     for(let v=0;v<V.length;v++)if(C[v]<0){
       const S=new Set([...A[v]].map(w=>C[w]).filter(c=>c>=0));
       if(u<0||S.size>F.size||(S.size===F.size&&A[v].size>A[u].size)){u=v;F=S}
     }
     for(let c=0;c<Math.min(k,used+1);c++)if(!F.has(c)){
       C[u]=c;if(rec(Math.max(used,c+1),left-1))return true;C[u]=-1;
     }
     return false;
   }
   return {colourable:rec(0,V.length),calls};
 };
 const E=es(j.edges),scopes=j.scopes.map(es),vertices=scopes.map(vs),union=new Set([ek(1,2),ek(4,5),...scopes.flatMap(s=>[...s])]),rows=[];
 ck(j.n===(i===1?76:74)&&E.size===(i===1?421:407)&&equal(E,union),"target");
 ck(j.word10.length===j.n&&j.word10.every(c=>Number.isInteger(c)&&c>=0&&c<10)&&[...E].every(e=>{let[a,b]=pair(e);return j.word10[a]!==j.word10[b]}),"ten-word");
 for(let k=0;k<4;k++){
   const m=j.maps[k],N=Object.keys(m).length,off=i===2?0:N-10,H=Array.from({length:10},(_,x)=>m[x+off]),R=new Set(H),[a,b,x,y,z,w]=H;
   ck(new Set(Object.values(m)).size===N&&equal(vertices[k],new Set(Object.values(m))),"literal cap vertices");
   ck(x===0&&y===1+Math.floor(k/2)&&z===3&&w===4+k%2,"scope");
   const missing=new Set([ek(a,b),ek(x,y),ek(z,w)]);
   const expected=new Set(H.flatMap((v,p)=>H.slice(p+1).map(q=>ek(v,q))).filter(e=>!missing.has(e)));
   const inside=new Set([...scopes[k]].filter(e=>pair(e).every(v=>R.has(v))));
   ck(equal(expected,inside),"K10 minus three disjoint edges");
   const D=new Set([...scopes[k]].filter(e=>!inside.has(e))),DV=vs(D);
   ck(equal(inter(DV,R),new Set([a,b])),"donor meets core only at private pair");
   const C=new Set([...D].map(e=>ek(...pair(e).map(v=>v===b?a:v))));
   ck(C.size===D.size&&[...C].every(e=>{const[u,v]=pair(e);return u!==v}),"identification simple; no duplicate edges");
   ck(D.size>6*(DV.size-1)-12,"contracted donor violates Euler");
   const col=canColor(C,9);ck(!col.colourable,"identified donor is not 9-colourable");
   for(let l=0;l<k;l++){
     const shared=new Set([0,3]);if(Math.floor(k/2)===Math.floor(l/2))shared.add(y);if(k%2===l%2)shared.add(w);
     ck(equal(inter(vertices[k],vertices[l]),shared),"exact three-site or two-site overlap");
   }
   rows.push({cap:k,private:[a,b],donor_n:DV.size,donor_m:D.size,contracted_limit:6*(DV.size-1)-12,colour_search_nodes:col.calls});
 }
 return {n:j.n,m:E.size,rows};
}
const fs=require("fs"), path=require("path");
for(const i of [1,2]){
 const file=path.join(__dirname,"../../agent-b/2026-12-10-signed-or-circuits",`target-${i}.json`);
 console.log(JSON.stringify(verify(JSON.parse(fs.readFileSync(file,"utf8")),i),null,2));
}


// Universal local obstruction, with private pair 4,5 and boundary literals 0,1 and 2,3.
// Each separating cut has a smaller side of at most two vertices:
// larger cuts force too many edges in the complementary planar bipartite graph.
const V=Array.from({length:10},(_,i)=>i), E=[];
for(let a=0;a<10;a++)for(let b=a+1;b<10;b++)
 if(!["0,1","2,3","4,5"].includes(`${a},${b}`))E.push([a,b]);
function cuts(a,b,h=-1){
 let W=V.filter(v=>v!==h),out=[];
 for(let u of [a,b])for(let r of [-1,...W.filter(v=>v!==a&&v!==b)]){
  let X=new Set([u,r]);
  out.push(E.filter(([p,q])=>p!==h&&q!==h&&X.has(p)!==X.has(q)).map(e=>e.join(",")))
 }
 return out
}
function k33(F){
 let adj=V.map(()=>new Set());
 for(let s of new Set(F)){let [a,b]=s.split(",").map(Number);adj[a].add(b);adj[b].add(a)}
 for(let a=0;a<10;a++)for(let b=a+1;b<10;b++)for(let c=b+1;c<10;c++)
  if([...adj[a]].filter(v=>adj[b].has(v)&&adj[c].has(v)).length>=3)return true;
 return false
}
function conn(F,a,b){
 let S=new Set([a]);
 for(let i=0;i<10;i++)for(let s of F){let [u,v]=s.split(",").map(Number);if(S.has(u))S.add(v);if(S.has(v))S.add(u)}
 return S.has(b)
}
let A=cuts(0,1,2),B=cuts(2,3,0),C=cuts(4,5);
let pairs=A.flatMap(F=>B.map(G=>[...F,...G])).filter(F=>!k33(F));
let opposite=A.flatMap(F=>A.map(G=>[F,G])).filter(([F,G])=>!F.some(e=>G.includes(e)));
const assert=require("node:assert/strict");
assert.equal(A.length,16);assert.equal(B.length,16);assert.equal(C.length,18);
assert.equal(pairs.length,9);
assert(pairs.every(F=>conn(F,4,5)));
assert.equal(pairs.flatMap(F=>C.map(G=>[...F,...G])).filter(F=>!k33(F)).length,0);
assert.equal(opposite.length,2);
assert(opposite.every(([F,G])=>conn(F,4,5)&&conn(G,4,5)));
console.log("Universal cut census: 256 same-sheet pairs, 9 without K3,3, 162 third-cut tests, zero survivors; 256 opposite-sheet pairs, 2 disjoint, both force two private paths.");
