/* Formal coefficient verifier, no evaluations or permutations of values.
 * For r=4, the coefficient of X0^3 X1^2 X2 in the alternant is K.
 */
const fs=require("fs");let rows=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
const pairs=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pairs.push([i,j]);
function formal(e,t){let P=new Map([[t.join(","),1]]);for(let k=0;k<6;k++)for(let a=0;a<e[k];a++){let [i,j]=pairs[k],Q=new Map;for(let [str,val]of P){let x=str.split(",").map(Number);for(let [p,s]of [[i,1],[j,-1]]){let y=x.slice();y[p]++;let key=y.join(",");Q.set(key,(Q.get(key)||0)+s*val)}}P=Q}let K=0;for(let [str,val]of P){let x=str.split(",").map(Number);if([...x].sort((a,b)=>a-b).join(",")!=="0,1,2,3")continue;let inv=0;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(x[i]<x[j])inv++;K+=(inv%2?-1:1)*val}return K}
function* comps(n,k,p=[]){if(k===1){yield [...p,n];return}for(let i=0;i<=n;i++)yield*comps(n-i,k-1,[...p,i])}
let seen=new Set;for(let r of rows){let key=r.e.join(",")+"|"+r.t.join(",");if(seen.has(key)||r.e.reduce((a,b)=>a+b,0)+r.t.reduce((a,b)=>a+b,0)!==6||formal(r.e,r.t)!==r.K)throw Error(JSON.stringify(r));seen.add(key)}
let expected=0;for(let m=0;m<=6;m++)for(let e of comps(m,6))for(let t of comps(6-m,4)){expected++;if(!seen.has(e.join(",")+"|"+t.join(",")))throw Error("omitted")}
if(expected!==seen.size)throw Error("coverage");console.log(expected,"formal alternant coefficients verified");