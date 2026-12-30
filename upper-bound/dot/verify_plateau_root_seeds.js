// Local source seed & exceptional clique-link checks, not graph-order enumeration.
let obligations=0,capacity=0,choices=[];
const n=8,dist=(a,b)=>Math.min((a-b+n)%n,(b-a+n)%n),adj=(a,b)=>a!==b&&dist(a,b)<=2;
for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(!adj(a,b))for(let c=0;c<n;c++)if(adj(a,c)&&adj(b,c))obligations++;
for(let a=0;a<n;a++){
 let best=0;
 for(let c=0;c<n;c++)if(adj(a,c)){let x=0;for(let b=0;b<n;b++)if(b!==a&&!adj(a,b)&&adj(b,c))x++;best=Math.max(best,x)}
 capacity+=best;
}
if(obligations!==24||capacity!==16)throw Error('square charge');
// Direct full 4-vertex polynomial moments for the clique-link diamond.
const E=[[0,1],[0,2],[0,3],[1,2],[1,3]],P0=new Map([['0000',1]]);
let P=P0;
for(let [a,b] of E){let Q=new Map;for(let [k,c] of P)for(let [i,s]of [[a,1],[b,-1]]){let z=k.split('').map(Number);z[i]++;let j=z.join('');Q.set(j,(Q.get(j)||0)+s*c)}P=Q;}
const moments=[];
for(const alpha of [[2,1,1,1],[1,2,1,1]]){
 const c=P.get(alpha.join('')),T=[];
 for(let i=0;i<4;i++){let sum=0;for(let j=0;j<4;j++){let z=alpha.slice();z[i]++;z[j]--;if(z.every(x=>x>=0))sum+=P.get(z.join(''))||0}T.push(sum/c)}
 if(!c||T.join(',')!=='0,0,1,1')throw Error('diamond transfer');moments.push({alpha,c,T});
}
// All weighted-degree-compatible cross patterns on mandatory 5+6 clique interface.
// The degree<=2 per row follows analytically from missing-edge common-neighbor charge.
const opts=[];for(let m=0;m<64;m++){let d=m.toString(2).replace(/0/g,'').length;if(d<=2)opts.push({m,d})}
let checked=0,compatible=0,badK8=0,zero=0,single=0,star=0,C4=0,diamond=0;
function verify(rows,deg,cols){
 checked++;
 for(let a=0;a<5;a++)for(let b=0;b<6;b++)if(!(rows[a]>>b&1)&&deg[a]+cols[b]>2)return;
 compatible++;
 // if >=2 b universal to A then x+A+these is low K8.
 if(cols.filter(x=>x===5).length>=2){badK8++;return}
 let count=deg.reduce((a,b)=>a+b,0);
 if(count===0){zero++;return}if(count===1){single++;return}
 if(count===5&&cols.some(x=>x===5)){star++;return}
 function ed(a,b){return (a<5)===(b<5)|| (a<5?rows[a]>>(b-5)&1:rows[b]>>(a-5)&1)}
 let hasC=false,hasD=false;
 for(let a=0;a<11;a++)for(let b=a+1;b<11;b++)for(let c=b+1;c<11;c++)for(let d=c+1;d<11;d++){
  let S=[a,b,c,d],ds=[0,0,0,0];
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(ed(S[i],S[j])){ds[i]++;ds[j]++}
  const t=ds.reduce((a,b)=>a+b,0);
  if(t===8&&ds.every(x=>x===2))hasC=true;
  if(t===10)hasD=true;
 }
 if(!hasC&&!hasD)throw Error('unclassified cross');
 if(hasD)diamond++;else C4++;
}
function rec(rows,deg,cols){if(rows.length===5){verify(rows,deg,cols);return}
 for(const x of opts){let c=cols.slice();for(let j=0;j<6;j++)if(x.m>>j&1)c[j]++;rec(rows.concat(x.m),deg.concat(x.d),c)}
}
rec([],[],[0,0,0,0,0,0]);
console.log(JSON.stringify({obligations,capacity,moments,checked,compatible,badK8,zero,single,star,C4,diamond},null,2));