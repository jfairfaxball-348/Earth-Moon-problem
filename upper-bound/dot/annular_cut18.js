// Exact local annular interface verifier, palette-independent weighted stable sets.
// Node 18+. Enumerates cyclic run compositions via binary cut-position masks.
// Each witness is monotone annular zipper path; independent sets checked by DP.
function comps(n){
 const found=new Map();for(let cuts=0;cuts<(1<<(n-1));cuts++){
  const arr=[];let start=0;for(let j=1;j<n;j++)if(cuts>>(j-1)&1){arr.push(j-start);start=j}arr.push(n-start);
  if(arr.length<3)continue;
  const key=ori(arr).map(w=>w.join(",")).sort()[0];if(!found.has(key))found.set(key,key.split(",").map(Number))
 }return [...found.values()];
}
function ori(w){const s=new Map();for(const z of [w,[...w].reverse()])for(let i=0;i<w.length;i++){const k=z.slice(i).concat(z.slice(0,i));s.set(k.join(","),k)}return [...s.values()]}
function cyc(w){
 const n=w.length,N=1<<n,M=N-1,best=Array(N).fill(0),inds=[];
 for(let m=0;m<N;m++){let valid=true;for(let i=0;i<n;i++)if((m>>i&1)&&(m>>((i+1)%n)&1)){valid=false;break}
 if(!valid)continue;let s=0;for(let i=0;i<n;i++)if(m>>i&1)s+=w[i];best[m]=s;inds.push([m,s])}
 for(let i=0;i<n;i++)for(let m=0;m<N;m++)if(m>>i&1)best[m]=Math.max(best[m],best[m^(1<<i)]);
 inds.sort((a,b)=>b[1]-a[1]);return {best,inds,M,n}
}
function solve(A,B,target,mixed){
 const n=A.length,m=B.length,edge=Array(n).fill(0);let win;
 for(const aw of ori(A))for(const bw of ori(B)){
 const aa=cyc(aw),bb=cyc(bw);
 function check(){
  for(const [mask,s] of aa.inds){if(mixed&&!mask)continue;let f=0;for(let i=0;i<n;i++)if(mask>>i&1)f|=edge[i];
   const z=bb.best[bb.M^f];if((!mixed||z)&&s+z>target)return false}
  win={aw,bw,edge:[...edge]};return true;
 }
 function walk(i,j){if(i===n&&j===m)return check();const ii=i%n,jj=j%m,old=edge[ii];edge[ii]|=1<<jj;const ok=(i<n&&walk(i+1,j))||(j<m&&walk(i,j+1));edge[ii]=old;return ok}
 if(walk(0,0)){
  // Independently verify witness by explicit pairs of cycle stable sets, no best-mask DP.
  let mx=0;for(const [u,wu] of aa.inds)for(const [v,wv] of bb.inds){
    if(mixed&&(!u||!v))continue;
    let ok=true;for(let i=0;i<n;i++)if((u>>i&1)&&(win.edge[i]&v)){ok=false;break}
    if(ok)mx=Math.max(mx,wu+wv);
  }if(mx>target)throw Error("bad witness");
  return {...win,mx};
 }
 }return null;
}
let totals=[],fails=[],wins=[];
for(let a=6;a<=9;a++)for(let b=a;a+b<=15;b++){
 let count=0,fail=0;
 for(const A of comps(a))for(const B of comps(b)){
  count++;let win=solve(A,B,a+b-8,false);
  if(!win){fail++;fails.push({mode:"big-big",a,b,A,B})}
  else wins.push({mode:"big-big",a,b,A,B,win})
 }totals.push({mode:"big-big",a,b,count,fail})
}
// All pair cases rather than filtering by largest run: actual labels may recur across runs.
for(let a=6;a<=13;a++)for(let b=5;a+b<=18;b++){
 let count=0,fail=0;
 for(const A of comps(a))for(let i=2;i<=Math.floor(b/2);i++){
  const B=[i,b-i];count++;let win=solve(A,B,a+b-8,true);
  if(!win){fail++;fails.push({mode:"big-pair",a,b,A,B})}
  else wins.push({mode:"big-pair",a,b,A,B,win});
 }totals.push({mode:"big-pair",a,b,count,fail})
}
console.log(JSON.stringify({totals,fails,wins: wins.length}));
