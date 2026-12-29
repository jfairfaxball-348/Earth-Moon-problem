/* Independent reverse fixed-flow verifier of the forward certificate search.
 * Usage: node verify_two_source_flow.js gallai_bootstrap_controls.json two_source_flow_controls.json
 */
const fs=require("fs");const {loadLayers}=require("./two_source_flow.js");
const check=(()=>{function revCheck(G,c){let D=[...c.D].reverse(),pos=new Map(D.map((v,i)=>[v,i])),supply=new Map;for(let v of c.sinks)supply.set(v,(supply.get(v)||0)+1);supply.set(c.x,(supply.get(c.x)||0)-1);supply.set(c.y,(supply.get(c.y)||0)-Math.max(0,G[c.y].size-11));
let edgeOpts=D.map((v,i)=>[...G[v]].filter(w=>pos.has(w)&&pos.get(w)>i).map(w=>pos.get(w)));
let memo=new Map;function rec(i,p){if(i===D.length)return p.length===0?1n:0n;let key=i+":"+p.join(",");if(memo.has(key))return memo.get(key);let j=0;while(j<p.length&&p[j]===i)j++;let rest=p.slice(j);let count=j+(supply.get(D[i])||0);let ans=0n;if(count===0)ans=rec(i+1,rest);else if(count===1){for(let u of edgeOpts[i])ans-=rec(i+1,[...rest,u].sort((a,b)=>a-b))}else if(count===2){for(let a=0;a<edgeOpts[i].length;a++)for(let b=a+1;b<edgeOpts[i].length;b++)ans+=rec(i+1,[...rest,edgeOpts[i][a],edgeOpts[i][b]].sort((a,b)=>a-b))}memo.set(key,ans);return ans}let cval=rec(0,[]);if(cval.toString()!==c.coefficient)throw Error(JSON.stringify({c,cval:cval.toString()}));let n=c.D.length,ix=new Map(c.D.map((v,i)=>[v,i]));let S=new Set(c.D);if(S.size!==n||c.D[0]!==c.x||c.D[1]!==c.y||G[c.x].size!==11||!G[c.x].has(c.y)||G[c.y].size>12)throw Error("order");let sinkCounts=new Map;for(let v of c.sinks)sinkCounts.set(v,(sinkCounts.get(v)||0)+1);let sum=0,ed=0;for(let i=0;i<n;i++){let v=c.D[i],out=[...G[v]].filter(w=>ix.has(w)&&ix.get(w)>i).length,int=[...G[v]].filter(w=>S.has(w)).length;ed+=out;let t=out-(i===0?1:i===1?Math.max(0,G[c.y].size-11):0)+(sinkCounts.get(v)||0);if(t<0||t>=11-G[v].size+int)throw Error("exponent");sum+=t}if(sum!==ed||cval===0n)throw Error("certificate");return memo.size}; return revCheck;})();
const input=JSON.parse(fs.readFileSync(process.argv[2],"utf8")),data=JSON.parse(fs.readFileSync(process.argv[3],"utf8"));
for(let [name,d] of Object.entries(data)){
 let G=loadLayers(input[name].layers_sparse6.join("\n")),expected=new Set,seen=new Set;
 for(let x=0;x<G.length;x++)if(G[x].size===11)for(let y of G[x])if(G[y].size<=12)expected.add(x+","+y);
 let maxMemo=0;
 for(let c of d.certs){let key=c.x+","+c.y;if(!expected.has(key)||seen.has(key))throw Error("missing/duplicate seed");seen.add(key);maxMemo=Math.max(maxMemo,check(G,c))}
 if(seen.size!==expected.size)throw Error("incomplete");
 console.log(name,seen.size,"all exact coefficients and exponents verified, max memo",maxMemo)
}
