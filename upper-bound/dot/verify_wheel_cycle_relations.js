// Exact local 3-colour relation semigroup used in STATIONARY_WHEEL_PACKING.md.
// This is NOT a graph-order computation. Powers of the finite Boolean matrix
// alphabet stabilize, proving the assertion for every cycle length.
"use strict";
const states=[];
for(let a=0;a<3;a++) for(let b=0;b<3;b++) if(a!==b) states.push([a,b]);
const matrices=new Set;
for(let mask=1;mask<(1<<states.length);mask++){
  const R=states.filter((_,i)=>mask>>i&1);
  const bad=[];
  for(let c=0;c<3;c++) for(let d=0;d<3;d++)
    if(!R.some(([a,b])=>a!==c&&b!==d)) bad.push([c,d]);
  if(!(bad.length<2 || (bad.length===2&&bad[0][0]===bad[1][1]&&bad[0][1]===bad[1][0]))) continue;
  let M=0;
  for(let c=0;c<3;c++) for(let b=0;b<3;b++)
    if(R.some(([a,b2])=>a!==c&&b===b2)) M|=1<<(3*c+b);
  matrices.add(M);
}
function mul(A,B){
  let C=0;
  for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)
    if((A>>(3*i+k)&1)&&(B>>(3*k+j)&1)){C|=1<<(3*i+j);break}
  return C;
}
const trace=(1<<0)|(1<<4)|(1<<8);
const powers=[new Set(matrices)];
for(let t=1;;t++){
  const curr=powers[t-1];
  if([...curr].some(M=>!(M&trace))) throw Error("trace failure at power "+t);
  const next=new Set;
  for(const A of curr)for(const B of matrices)next.add(mul(A,B));
  console.log("power",t,"distinct products",curr.size,"all have Boolean trace");
  if(next.size===curr.size&&[...next].every(M=>curr.has(M))){
    console.log("stable at power",t,"therefore every subsequent power has trace");
    break;
  }
  if(t>512)throw Error("unexpected nonstabilization");
  powers.push(next);
}
if(matrices.size!==42||powers.length!==2||powers[1].size!==40)throw Error("unexpected counts");
