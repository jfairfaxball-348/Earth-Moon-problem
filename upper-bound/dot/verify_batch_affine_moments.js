// Independent coefficient/grid audit of DEGREE_AT_AFFINE_BATCH_MOMENTS.
"use strict";
function rank(A,n){
 A=A.map(a=>a.slice());let r=0;
 for(let j=0;j<n&&r<A.length;j++){
  let i=r;while(i<A.length&&Math.abs(A[i][j])<1e-8)i++;if(i===A.length)continue;
  [A[i],A[r]]=[A[r],A[i]];const p=A[r][j];for(let k=j;k<n;k++)A[r][k]/=p;
  for(let u=r+1;u<A.length;u++){const q=A[u][j];if(!q)continue;for(let k=j;k<n;k++)A[u][k]-=q*A[r][k]}r++;
 }return r
}
function polynomial(n,E){
 let M=new Map([[Array(n).fill(0).join(),1]]);
 for(const [u,v] of E){let Q=new Map();for(const [s,c] of M){const e=s.split(",").map(Number);
 for(const [i,sign] of [[u,1],[v,-1]]){let x=e.slice();x[i]++;const k=x.join();Q.set(k,(Q.get(k)||0)+c*sign)}}
 M=new Map([...Q].filter(([k,c])=>c));}return M
}
function adjacency(n,E){let g=Array.from({length:n},()=>[]);for(const [u,v] of E){g[u].push(v);g[v].push(u)}return g}
function colorings(g,L){let a=Array(g.length).fill(-1),out=[];function dfs(left){
 if(!left){out.push(a.slice());return}let v=-1,P=[];for(let i=0;i<g.length;i++)if(a[i]===-1){const C=L[i].filter(c=>g[i].every(j=>a[j]!==c));if(!C.length)return;if(v===-1||C.length<P.length){v=i;P=C}}
 for(const c of P){a[v]=c;dfs(left-1)}a[v]=-1;
 }dfs(g.length);return out}
let seed=0x763efd12;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
function audit(name,n,E,f,palette,N) {
 const g=adjacency(n,E),M=polynomial(n,E),t=f.map(x=>x-1);
 const alphas=[...M].map(([s,c])=>({a:s.split(",").map(Number),c})).filter(({a})=>a.every((x,i)=>x<=t[i]));
 if(!alphas.length)throw Error("not AT "+name);let checks=0,allS=0,ann=0;
 const coef=a=>a.some(x=>x<0)?0:(M.get(a.join())||0);
 const transfers=alphas.map(({a,c})=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,u)=>{let z=a.slice();z[i]++;z[u]--;return coef(z)})));
 const gammas=[];function gamma(i,left,a){if(i===n){if(!left)gammas.push(a);return}for(let k=0;k<=Math.min(left,t[i]);k++)gamma(i+1,left-k,[...a,k])}gamma(0,E.length+1,[]);
 for(let rep=0;rep<N;rep++){
  const L=f.map(k=>{let a=Array.from({length:palette},(_,i)=>i);for(let j=a.length-1;j>0;j--){const b=rng(j+1);[a[j],a[b]]=[a[b],a[j]]}return a.slice(0,k)});
  const S=colorings(g,L),base=S[0];if(!base)throw Error("AT list failure");
  allS+=S.length;let A=[];for(let j=1;j<S.length;j++)for(let c=0;c<palette;c++){let v=base.map((x,i)=>+(S[j][i]===c)-+(x===c));if(v.some(Boolean))A.push(v)}
  const r=rank(A,n);
  for(let j=0;j<alphas.length;j++)for(let c=0;c<palette;c++){
   const row=base.map((x,u)=>alphas[j].c*+(x===c)-transfers[j].reduce((s,a,i)=>s+a[u]*+L[i].includes(c),0));
   if(rank([...A,row],n)!==r)throw Error("moment transfer failed "+JSON.stringify({name,L,alphas:alphas[j],row}));checks++;
  }
  for(const a of gammas){let row=a.map((x,u)=>{let z=a.slice();z[u]--;return coef(z)});if(rank([...A,row],n)!==r)throw Error("annihilator failed");ann++;}
 }
 return {name,n,edges:E.length,alphas:alphas.length,listAssignments:N,colorings:allS,momentChecks:checks,annihilatorChecks:ann}
}
const cycle=n=>Array.from({length:n},(_,i)=>[i,(i+1)%n]);
function run(name,n,E,extra=[],N=200){let d=adjacency(n,E).map(x=>x.length);for(const v of extra)d[v]++;return audit(name,n,E,d,Math.max(...d)+2,N)}
const local=[run("C4",4,cycle(4)),run("C6",6,cycle(6)),run("diamond",4,[...cycle(4),[0,2]]),run("C6+opposite chord",6,[...cycle(6),[0,3]]),run("C6+same chord",6,[...cycle(6),[0,2]]),run("K2,3",5,[[0,2],[0,3],[0,4],[1,2],[1,3],[1,4]]),run("clique+surplus",4,[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],[0]),run("cycle-batch surplus",6,cycle(6),[2])];
function cycCoeff(e){let z=0;for(let r0=0;r0<2;r0++){let r=r0,s=0,ok=true;for(const x of e){r-=x-1;if(r<0||r>1){ok=false;break}s+=r}if(ok&&r===r0)z+=s%2?-1:1}return z}
function chordCoeff(ex,b){let a=ex.slice(),c=ex.slice();a[0]--;c[b]--;return cycCoeff(a)-cycCoeff(c)}
let formulas=0;
for(let n=4;n<=30;n+=2)for(let b=3;b<=n-2;b+=2){let t=Array(n).fill(1);t[0]++;t[b]++;for(let s=1;s<n;s++)if(s!==b){let e=t.slice();e[s]--;const c=chordCoeff(e,b);if(c!==-2*(s%2?-1:1))throw Error("base");for(let i=0;i<n;i++){
 let v=0;for(let u=0;u<n;u++){let a=e.slice();a[i]++;a[u]--;v+=chordCoeff(a,b)}
 if(v!==(i===s?0:c/2))throw Error("chord closed formula");formulas++;
}}}
console.log(JSON.stringify({local,chordFormulaChecks:formulas,allPassed:true},null,2));