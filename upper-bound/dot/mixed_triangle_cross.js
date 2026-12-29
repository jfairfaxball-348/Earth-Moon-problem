// Fixed three-terminal calculation from all-order mixed cut rate + cut >=18.
// Node 18+. All profiles are triangle vertices of degree 11 or 12.
function C(n,k){if(k<0||k>n)return 0;let v=1;for(let j=1;j<=k;j++)v=v*(n-j+1)/j;return v}
function rate(a,b,d){let r=0;for(let x=0;x<=d;x++)r+=11*C(11-a,x)*C(a,11-b-x)/(x+1)/C(11,b);return r}
const P=[];for(let deg=11;deg<=12;deg++)for(let a=0;a<=deg-2;a++)P.push([a,deg-2-a]);
const pop=Array(2048).fill(0),by=Array.from({length:12},()=>[]);
for(let m=0;m<2048;m++){pop[m]=pop[m>>1]+(m&1);by[pop[m]].push(m)}
const cache=new Map;
function pair(ab,cd){let key=[ab.join(","),cd.join(",")].sort().join(":");if(cache.has(key))return cache.get(key);
 const p=11-ab[0],r=11-ab[1],q=11-cd[0],s=11-cd[1];let max1=[0,1],max2=[0,1];
 for(let x=Math.max(0,p+q-11);x<=Math.min(p,q);x++){
  const A=(1<<p)-1,D=((1<<x)-1)|(((1<<(q-x))-1)<<p);
  const den=Array(12).fill(0),one=Array(12).fill(0),two=Array(12).fill(0);
  for(const B of by[r])for(const E of by[s]){const j=pop[B&E],X=A&B,Y=D&E;den[j]++;if(X===Y&&pop[X]===1)one[j]++;if(X&&Y&&pop[X|Y]<=2)two[j]++}
  for(let j=0;j<=11;j++)if(den[j]){
   if(one[j]*max1[1]>max1[0]*den[j])max1=[one[j],den[j]];
   if(two[j]*max2[1]>max2[0]*den[j])max2=[two[j],den[j]]
  }
 }let res={max1,max2};cache.set(key,res);return res
}
const out=[];
for(let W=0;W<=10;W++){let cnt=0,surv=[],max=0;
 for(let i=0;i<P.length;i++)for(let j=i;j<P.length;j++)for(let k=j;k<P.length;k++){
  const p=[P[i],P[j],P[k]];let ok=true;
  for(let zz=0;zz<27&&ok;zz++){let q=zz,z=[];for(let s=0;s<3;s++){z.push(q%3);q=Math.floor(q/3)}
   let c=W,rr=0,left=0;
   for(let s=0;s<3;s++){if(z[s])c+=p[s][z[s]===1?1:0];else{left++;const a=p[s][0]+z.filter(v=>v===1).length,b=p[s][1]+z.filter(v=>v===2).length,d=z.filter(v=>!v).length-1;rr+=rate(a,b,d)}}
   for(let s=0;s<3;s++)for(let t=s+1;t<3;t++)if(z[s]&&z[t]&&z[s]!=z[t])c++;
   if(left?c+rr<11-1e-9:c<18)ok=false
  }
  if(ok){cnt++;let pairs=[pair(p[0],p[1]),pair(p[0],p[2]),pair(p[1],p[2])];
    const frac=x=>x[0]/x[1],bd=pairs.reduce((t,x)=>t+frac(x.max1),0)+Math.min(...pairs.map(x=>frac(x.max2)));max=Math.max(max,bd);
    if(bd+W/11>=1-1e-9)surv.push({p,bd})
  }
 }out.push({W,cnt,max,survivors:surv.length,examples:surv})
}console.log(JSON.stringify(out));
