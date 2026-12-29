/* Independent formal degree-three alternant verifier, no point evaluation.
 * Node 18: node verify_unique_three_patch.js unique_three_patch_table.json
 */
const fs=require("fs");
const rows=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
const perms=[[0,1,2,1],[0,2,1,-1],[1,0,2,-1],[1,2,0,1],[2,0,1,1],[2,1,0,-1]];
function formal(edges,marks){
 let P=new Map([[marks.join(","),1n]]);
 for(let [k,[i,j]] of [[0,1],[0,2],[1,2]].entries())for(let t=0;t<edges[k];t++){
   let Q=new Map;for(let [key,val]of P){let x=key.split(",").map(Number);for(let [v,s]of [[i,1n],[j,-1n]]){let y=x.slice();y[v]++;let z=y.join(",");Q.set(z,(Q.get(z)||0n)+s*val)}}P=Q
 }
 let A=new Map;for(let [key,val]of P){let exp=key.split(",").map(Number);for(let [i,j,k,sgn]of perms){let w=[exp[i],exp[j],exp[k]].join(",");A.set(w,(A.get(w)||0n)+BigInt(sgn)*val)}}
 let K=A.get("2,1,0")||0n;
 for(let [i,j,k,sgn]of perms){let y=[2,1,0];let w=[y[i],y[j],y[k]].join(",");if((A.get(w)||0n)!==BigInt(sgn)*K)throw Error("not a Vandermonde multiple");A.delete(w)}
 if([...A.values()].some(v=>v!==0n))throw Error("unexpected alternating term");
 return Number(K)
}
let seen=new Set;for(let r of rows){let key=r.edges.join(",")+"|"+r.marks.join(",");if(seen.has(key))throw Error("duplicate");seen.add(key);if(r.edges.reduce((a,b)=>a+b,0)!==r.m||r.marks.reduce((a,b)=>a+b,0)!==3-r.m||formal(r.edges,r.marks)!==r.K)throw Error(JSON.stringify(r))}
let expected=0;for(let m=0;m<=3;m++)for(let a=0;a<=m;a++)for(let b=0;b<=m-a;b++)for(let i=0;i<=3-m;i++)for(let j=0;j<=3-m-i;j++){expected++;if(!seen.has([a,b,m-a-b].join(",")+"|"+[i,j,3-m-i-j].join(",")))throw Error("omitted")}
if(seen.size!==expected)throw Error("coverage");console.log(expected,"exact formal alternants verified");