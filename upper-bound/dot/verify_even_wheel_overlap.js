/* Independent explicit rim-edge expansion of representative segments.
 * Even/odd segments represented by lengths 2/3: compression theorem proves parity suffices.
 * No shared implementation of the compressed polynomial producer.
 * Node 18: node verify_even_wheel_overlap.js even_wheel_overlap_witnesses.json
 */
const fs=require("fs"),rows=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
function direct(h,ord,par){let seg=par.map(p=>p?3:2),rim=[];for(let i=0;i<h;i++){rim.push(ord[i]);for(let j=1;j<seg[i];j++)rim.push(-1)}let l=rim.length,full=(1<<l)-1,M=new Map;for(let bits=0;bits<=full;bits++){let ex=Array(l).fill(0),sign=-1n;for(let i=0;i<l;i++){if((bits>>i)&1){ex[(i+1)%l]++;sign=-sign}else ex[i]++}for(let mark=0;mark<l;mark++){ex[mark]++;let valid=true;for(let j=0;j<l;j++)if(rim[j]<0&&ex[j]!==1){valid=false;break}if(valid){let a=Array(h).fill(0);for(let j=0;j<l;j++)if(rim[j]>=0)a[rim[j]]=ex[j];let key=a.join(","),z=(M.get(key)||0n)+sign;if(z)M.set(key,z);else M.delete(key)}ex[mark]--}}return M}
function perms(a){if(!a.length)return [[]];return a.flatMap((v,i)=>perms(a.filter((_,j)=>j!==i)).map(p=>[v,...p]))}
const cache=new Map,seen=new Set;
function get(ord,par){let key=ord.join(",")+"|"+par.join(",");if(!cache.has(key))cache.set(key,direct(ord.length,ord,par));return cache.get(key)}
function key(h,p,o,q){return [h,p.join(","),o.join(","),q.join(",")].join("|")}
for(let r of rows){let base=Array.from({length:r.h},(_,i)=>i),k=key(r.h,r.p,r.order,r.q);if(seen.has(k))throw Error("duplicate");seen.add(k);let P=get(base,r.p),Q=get(r.order,r.q),target=r.exp.split(",").map(Number);if(target.length!==r.h||target.some(x=>x<0||x>4)||target.reduce((a,b)=>a+b,0)!==2*r.h+2)throw Error("target");let sum=0n;for(let [a,s]of P){let b=a.split(",").map((x,i)=>target[i]-Number(x));if(b.some(x=>x<0))continue;sum+=s*(Q.get(b.join(","))||0n)}if(!sum||sum.toString()!==r.coef)throw Error(JSON.stringify({r,sum:sum.toString()}))}
let expected=0;for(let h=1;h<=4;h++){let base=Array.from({length:h},(_,i)=>i),orders=perms(base.slice(1)).map(p=>[0,...p]),pars=[];for(let m=0;m<2**h;m++){let p=base.map(i=>m>>i&1);if(p.reduce((a,b)=>a+b,0)%2===0)pars.push(p)}for(let p of pars)for(let o of orders)for(let q of pars){expected++;if(!seen.has(key(h,p,o,q)))throw Error("missing")}}
if(seen.size!==expected)throw Error("coverage");console.log(expected,"independent explicit rim coefficients verified");
