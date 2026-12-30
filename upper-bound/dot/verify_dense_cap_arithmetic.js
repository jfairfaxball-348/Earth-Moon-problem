// Exact local arithmetic replay for dense precolored core theorem.
// No graph-order search: n is order of actual minimal list obstruction, forced <=18 by cap density.
function gLemma(t){if(!t)return 0;let best=Array(t).fill(-Infinity);best[0]=0;
for(let k=1;k<t;k++){for(let cost=1;cost<=k;cost++){
// clique block of increment <=7, or odd cycle block increment even >=4.
let e=-Infinity;if(cost<=7)e=(cost+1)*cost/2;if(cost>=4&&cost%2===0)e=Math.max(e,cost+1);
best[k]=Math.max(best[k],best[k-cost]+e)}}return best[t-1]}
let bounds={},tests=0;for(let n=3;n<=18;n++){for(let E=n*Math.max(0,10-n);E<=18-n;E++){for(let s=0;s<=Math.min(n,18-n-E);s++){let t=n-s;if(t>0&&9*(n-2*s)-2*gLemma(t)>18-n)continue;tests++;bounds[n]=Math.max(bounds[n]??-1,E)}}}
const expected={10:6,11:5,12:3,13:2,14:1};if(JSON.stringify(bounds)!==JSON.stringify(expected))throw Error(JSON.stringify(bounds));
let profiles=0;for(let n=10;n<=14;n++){let m=n-9;for(let E=0;E<=bounds[n];E++){profiles++;
if(n===12||n===13){let a=m-1,lower=n*(n-1)/2-4*n-9+E,upper=(2*(n-10)-1)*a+E;if(lower<=upper)throw Error("matching endpoint bound");}
if(n===14&&Math.ceil((n*(n-1)/2-4*n-9+E)/(n-10+E+1))<m)throw Error("Vizing");
for(let j=1;j<=9;j++){
let bad=j<=7?Math.floor(E/(8-j)):j===8?m+Math.floor(E/2):m+E;if(bad>=j)throw Error("SDR arithmetic");}
}}
console.log(JSON.stringify({bounds,feasibleArithmeticTriples:tests,matchingHallProfiles:profiles,verified:true}));
