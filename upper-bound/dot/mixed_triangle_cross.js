// Fixed three-terminal calculation from all-order mixed cut rate + cut >=18.
// Node 18+. All profiles are triangle vertices of degree 11 or 12.
function C(n,k){if(k<0||k>n)return 0;let v=1;for(let j=1;j<=k;j++)v=v*(n-j+1)/j;return v}
function gcd(a,b){while(b){let t=a%b;a=b;b=t}return a}
let SCALE=1n;
for(let b=0;b<=11;b++)for(let x=0;x<=2;x++){const n=BigInt(C(11,b)*(x+1));SCALE=SCALE/gcd(SCALE,n)*n}
function rate(a,b,d){a=Math.min(11,a);b=Math.min(11,b);let r=0n;for(let x=0;x<=d;x++)r+=BigInt(11*C(11-a,x)*C(a,11-b-x))*(SCALE/BigInt((x+1)*C(11,b)));return r}
function add(u,v){return [u[0]*v[1]+v[0]*u[1],u[1]*v[1]]}
function less(u,v){return u[0]*v[1]<v[0]*u[1]}
function big(x){return x.map(BigInt)}
const P=[];for(let deg=11;deg<=12;deg++)for(let a=0;a<=deg-2;a++)P.push([a,deg-2-a]);
const pop=Array(2048).fill(0),by=Array.from({length:12},()=>[]);
for(let m=0;m<2048;m++){pop[m]=pop[m>>1]+(m&1);by[pop[m]].push(m)}
const cache=new Map;
function pair(ab,cd){let key=[ab.join(","),cd.join(",")].sort().join(":");if(cache.has(key))return cache.get(key);
 const p=11-ab[0],r=11-ab[1],q=11-cd[0],s=11-cd[1];let max1=[0,1],max2=[0,1],diff1=[0,1],diff2=[0,1];
 for(let x=Math.max(0,p+q-11);x<=Math.min(p,q);x++){
  const A=(1<<p)-1,D=((1<<x)-1)|(((1<<(q-x))-1)<<p);
  const den=Array(12).fill(0),one=Array(12).fill(0),two=Array(12).fill(0);
  for(const B of by[r])for(const E of by[s]){const j=pop[B&E],X=A&B,Y=D&E;den[j]++;if(X===Y&&pop[X]===1)one[j]++;if(X&&Y&&pop[X|Y]<=2)two[j]++}
  for(let j=0;j<=11;j++)if(den[j]){
   if(one[j]*max1[1]>max1[0]*den[j])max1=[one[j],den[j]];
   if(two[j]*max2[1]>max2[0]*den[j])max2=[two[j],den[j]];
   if(x!==p||x!==q||j!==r||j!==s){if(one[j]*diff1[1]>diff1[0]*den[j])diff1=[one[j],den[j]];if(two[j]*diff2[1]>diff2[0]*den[j])diff2=[two[j],den[j]]}
  }
 }let res={max1,max2,diff1,diff2};cache.set(key,res);return res
}
const out=[];
for(let W=0;W<=10;W++){let cnt=0,surv=[],max=0;
 for(let i=0;i<P.length;i++)for(let j=i;j<P.length;j++)for(let k=j;k<P.length;k++){
  const p=[P[i],P[j],P[k]];let ok=true;
  for(let zz=0;zz<27&&ok;zz++){let q=zz,z=[];for(let s=0;s<3;s++){z.push(q%3);q=Math.floor(q/3)}
   let c=W,rr=0n,left=0;
   for(let s=0;s<3;s++){if(z[s])c+=p[s][z[s]===1?1:0];else{left++;const a=p[s][0]+z.filter(v=>v===1).length,b=p[s][1]+z.filter(v=>v===2).length,d=z.filter(v=>!v).length-1;rr+=rate(a,b,d)}}
   for(let s=0;s<3;s++)for(let t=s+1;t<3;t++)if(z[s]&&z[t]&&z[s]!=z[t])c++;
   if(left?BigInt(c)*SCALE+rr<11n*SCALE:c<18)ok=false
  }
  if(ok){cnt++;let pairs=[pair(p[0],p[1]),pair(p[0],p[2]),pair(p[1],p[2])];
    let one=[0n,1n],two=big(pairs[0].max2);for(const x of pairs){one=add(one,big(x.max1));if(less(big(x.max2),two))two=big(x.max2)}
    const bd=add(one,two),decimal=Number(bd[0])/Number(bd[1]);max=Math.max(max,decimal);
    if(!less(bd,[BigInt(11-W),11n]))surv.push({p,bd:decimal})
  }
 }out.push({W,cnt,max,survivors:surv.length,examples:surv})
}console.log(JSON.stringify({out,uniform:[3,4,5,6,7].map(a=>({a,...pair([a,10-a],[a,10-a])}))}));
