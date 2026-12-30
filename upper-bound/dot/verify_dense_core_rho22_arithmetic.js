// Exact local arithmetic check for rho22 dense-core extension. No graph search.
function g(t){if(!t)return 0;let dp=Array(t).fill(-Infinity);dp[0]=0;for(let h=1;h<t;h++)for(let b=1;b<=h;b++){let e=-Infinity;if(b<=7)e=(b+1)*b/2;if(b>=4&&b%2===0)e=Math.max(e,b+1);dp[h]=Math.max(dp[h],dp[h-b]+e)}return dp[t-1]}
let B={},triples=0;for(let n=3;n<=20;n++)for(let E=n*Math.max(0,10-n);E<=20-n;E++)for(let s=0;s<=Math.min(n,20-n-E);s++){if(n-s&&9*(n-2*s)-2*g(n-s)>20-n)continue;triples++;B[n]=Math.max(B[n]??-1,E)}
let exceptional=[],tested=0;for(let n=10;n<=16;n++)for(let E=0;E<=B[n];E++){let m=n-9;tested++;
if(n>=12&&Math.ceil((n*(n-1)/2-4*n-10)/(n-9))<m)throw Error("Vizing bound");
for(let j=1;j<=9;j++){let bound=0;for(let a=0;a<=m;a++)for(let b=0;b<=9-m;b++)if(a*Math.max(0,8-j)+b*Math.max(0,10-j)<=E)bound=Math.max(bound,a+b);if(bound>=j)exceptional.push([n,E,j]);}}
const expected=[[10,7,1],[10,8,1],[10,8,9],[11,7,1],[11,7,9]];if(JSON.stringify(exceptional)!==JSON.stringify(expected))throw Error(JSON.stringify(exceptional));console.log(JSON.stringify({bounds:B,arithmeticTriples:triples,matchingHallProfiles:tested,exceptional,exceptionTreatment:"empty pair and full Hall handled analytically; n17 E0 via Beyond Ohba; n9 K9",verified:true}));
