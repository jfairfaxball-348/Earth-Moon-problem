// Independent literal cycle-polynomial versus 2x2 transfer check.
// Exact integer arithmetic. node verify_plateau_double_wheel.js
const M={'0':[1,-1,0,-1],'1':[1,0,1,-1],'2':[0,0,1,0],'-1':[0,-1,0,0]};
function mul(a,b){return [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]]}
function tr(word){let a=[1,0,0,1];for(const w of word)a=mul(a,M[w]);return a[0]+a[3]}
function direct(word){
 const n=word.length,t=word.reduce((a,b)=>a+b,0);if(t<0)return 0;
 let sum=0;
 // Enumerate literally all choices of terms in cycle polynomial.
 for(let mask=0;mask<(1<<n);mask++){
  let r=0,s=1,ok=true;
  for(let i=0;i<n;i++){
   const bit=(mask>>i)&1,prev=(mask>>((i+n-1)%n))&1;
   if(bit)s=-s;
   // chosen rim spoke indicator q determined by actual cycle exponent
   const q=word[i]+bit-prev;
   if(q<0||q>1){ok=false;break}
   r+=q;
  }
  if(ok&&r===t)sum+=s;
 }
 return sum;
}
let tests=0,evenNoZero=0,oddNoZero=0,oddOneMark=0,oddTwoMarksNonadj=0;
for(let n=3;n<=12;n++){
 for(let mask=0;mask<(1<<n);mask++){
  const word=Array.from({length:n},(_,i)=>(mask>>i)&1);
  const a=tr(word),b=direct(word);if(a!==b)throw Error('transfer mismatch');
  tests++;if(n%2===0){if(!a)throw Error('even zero');evenNoZero++}else{if(a)throw Error('odd nonzero');oddNoZero++}
 }
 if(n%2===1){
  for(let a=0;a<n;a++)for(let z=0;z<n;z++)if(a!==z){
   let w=Array(n).fill(0);w[a]=1;w[z]=-1;
   if(!tr(w)||tr(w)!==direct(w))throw Error('odd one mark');
   tests++;oddOneMark++;
  }
  for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(b-a>1&&b-a<n-1){
   const oddArc=(b-a)%2===1?Array.from({length:b-a-1},(_,i)=>a+1+i):Array.from({length:n-(b-a)-1},(_,i)=>(b+1+i)%n);
   if(!oddArc.length)throw Error('no interior');
   for(let z of oddArc){
    let w=Array(n).fill(0);w[a]=w[b]=1;w[z]=-1;
    if(!tr(w)||tr(w)!==direct(w))throw Error('odd two nonadj marks');
    tests++;oddTwoMarksNonadj++;
   }
  }
 }
}
let cross=0,chord=0;
for(let n of [4,6,8])for(let m of [4,6,8]) {
 for(let a=0;a<n;a++)for(let b=0;b<m;b++)for(let x=0;x<n;x++){
  const A1=Array(n).fill(0),B1=Array(m).fill(0),A2=Array(n).fill(0),B2=Array(m).fill(0);
  A1[x]++;B1[b]++;A2[x]++;A2[a]++;
  const c=direct(A1)*direct(B1)-direct(A2)*direct(B2);
  if(c!==tr(A1)*tr(B1)-tr(A2)*tr(B2)||Math.abs(c)!==3)throw Error('cross coefficient');
  cross++;
 }
 for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(b-a!==1&&b-a!==n-1)for(let x=0;x<n;x++){
  const A1=Array(n).fill(0),A2=Array(n).fill(0),B=Array(m).fill(0);
  A1[x]++;A1[b]++;A2[x]++;A2[a]++;
  const c=(direct(A1)-direct(A2))*direct(B);
  if(c!==(tr(A1)-tr(A2))*tr(B))throw Error('chord trace');
  if((b-a)%2===1&&Math.abs(c)!==6)throw Error('chord nonzero');
  if((b-a)%2===0&&c!==0)throw Error('chord same parity');
  chord++;
 }
}
console.log(JSON.stringify({tests,evenNoZero,oddNoZero,oddOneMark,oddTwoMarksNonadj,cross,chord},null,2));