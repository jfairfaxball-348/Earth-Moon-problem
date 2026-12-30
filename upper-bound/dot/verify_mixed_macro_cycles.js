// Exact Boolean cycle-state check for all mixed uniform/neutral words up to length 14.
// This audits the parity formula, not a global graph-order scan.
const assert=require("assert");
let rows=[];
for(let n=3;n<=14;n++){let checked=0,locks=0;for(let mask=0;mask<1<<n;mask++){
 // bit=1 means a uniform region, right port color same as left. bit=0 means neutral.
 // transfer matrix encodes allowed distinct colors across next macro edge.
 let M=[[1,0],[0,1]];
 for(let i=0;i<n;i++){let uniform=mask>>i&1,E=uniform?[[0,1],[1,0]]:[[1,0],[0,1]];M=M.map(row=>[0,1].map(j=>Number(row.some((x,k)=>x&&E[k][j]))))}
 let colorable=!!(M[0][0]||M[1][1]);let k=mask.toString(2).replace(/0/g,"").length;
 assert(colorable===(k%2===0));if(!colorable)locks++;checked++;
}rows.push({n,checked,locks})}
console.log(JSON.stringify({rows,total:rows.reduce((s,x)=>s+x.checked,0),status:"passed"},null,2));