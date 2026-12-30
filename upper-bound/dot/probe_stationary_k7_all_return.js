function feasible(n,A,e) {
 const pc=x=>{let c=0;while(x){x&=x-1;c++}return c}, V=(1<<n)-1,partMin=n===11?7:5;
 for(let g=V;g>0;g=(g-1)&V){
  let gs=pc(g);if(gs<partMin||gs>7)continue;
  let parts=[],seen=0,ok=true;
  for(let v=0;v<n;v++)if(g>>v&1&&!(seen>>v&1)){
   let P=(A[v]&g)|(1<<v);for(let w=0;w<n;w++)if(P>>w&1){if(((A[w]&g)|(1<<w))!==P)ok=false}
   if(pc(P)>3)ok=false;seen|=P;parts.push(P)
  }
  if(!ok)continue;
  let ns=parts.filter(m=>pc(m)>1),single=parts.filter(m=>pc(m)===1);
  if(ns.length>2||(ns.length===2&&single.length)||(ns.length===2&&ns.every(m=>pc(m)===3))||parts.length>6)continue;
  let allowedZ=0;for(let v=0;v<n;v++)if(g>>v&1){
    let N=A[v];if(pc(N)<=2){let xs=[];for(let w=0;w<n;w++)if(N>>w&1)xs.push(w);if(xs.length<2||A[xs[0]]>>xs[1]&1)allowedZ|=1<<v}
  }
  for(let z=allowedZ;z;z=(z-1)&allowedZ){
    let roots=g&~z;
    if(gs===7){if(ns.length!==1)continue;if(pc(ns[0])===3&&roots)continue;if(pc(ns[0])===2&&(roots&~ns[0]))continue;}
    for(let t of n===11?[14]:[13,14]){
     if((11-n)*n-gs+2*e+21-2*t>12)continue;
     let pairs=[];for(let v=0;v<n;v++){pairs.push(1<<v);for(let w=v+1;w<n;w++)if(A[v]>>w&1)pairs.push((1<<v)|(1<<w))}
     for(let i=0;i<pairs.length;i++)for(let j=i+1;j<pairs.length;j++){
      let a=pairs[i],b=pairs[j];if(a&b)continue;let Q=a|b;if(pc(Q)<3||pc(Q)>4||t===14&&pc(Q)!==4)continue;
      let patterns=[];for(let v=0;v<n;v++)if(a>>v&1)for(let w=0;w<n;w++)if(b>>w&1)patterns.push((1<<v)|(1<<w));
      let counts=Array(n).fill(0),rows=[];
      function check(){
       if(counts.some(c=>c>6))return false;
       for(let i of patterns){let vv=31-Math.clz32(i&-i),ww=31-Math.clz32(i^(i&-i));if(!(A[vv]>>ww&1)&&rows.filter(r=>r===i).length>=6)return false}
       let SU=0;
       for(let v=0;v<n;v++){
        let d=pc(A[v]),h;
        if(z>>v&1){let hi=12-n+d-counts[v];h=Math.max(0,hi-2);if(hi<0||h>4)return false;SU+=h;}
        else {h=11-n+d-counts[v];if(h<0||h>4)return false;SU+=Math.max(0,h-((roots>>v)&1));}
       }
       if(SU+21-t>12)return false;
       for(let RA=127;RA>=0;RA--){
        if(28-t-pc[RA]+SU>12)continue;
        let ok=true;
        for(let v=0;v<n;v++)if(roots>>v&1){let c=0;for(let i=0;i<7;i++)if(RA>>i&1&&rows[i]>>v&1)c++;
          if(c>=2&&c!==pc[RA]||c===7){ok=false;break}}
        if(ok)return {n,e,A,g,z,t,Q,rows:rows.slice(),counts:counts.slice(),SU,RA}
       }
       return false;
      }
      function rec(start,left){if(!left){if(t===14)return check();for(let v=0;v<n;v++)if(Q>>v&1){rows.push(1<<v);counts[v]++;let x=check();counts[v]--;rows.pop();if(x)return x}return false}
       for(let j=start;j<patterns.length;j++){let p=patterns[j];rows.push(p);for(let v=0;v<n;v++)if(p>>v&1)counts[v]++;let x=counts.some(c=>c>6)?false:rec(j,left-1);for(let v=0;v<n;v++)if(p>>v&1)counts[v]--;rows.pop();if(x)return x}return false;
      }
      let ans=rec(0,t===14?7:6);if(ans)return ans;
     }
    }
  }
 }
 return null;
}
function run(n,B){
const pc=Array(1<<n).fill(0);for(let i=1;i<pc.length;i++)pc[i]=pc[i>>1]+(i&1);
let out={n,B,counts:{},found:null};
for(let r=Math.ceil(n*n/(2*B+n));r<=6;r++){
 const s=n-r,full=(1<<r)-1,fullN=(1<<n)-1;let count={rows:0,graphs:0};out.counts[r]=count;
 const inds=[];for(let m=0;m<=fullN;m++)if(pc[m]===r+1)inds.push(m);
 function verify(rows,req,cost){
  count.rows++;
  let A=Array(n).fill(0),opt=[];
  function add(v,w){A[v]|=1<<w;A[w]|=1<<v}
  for(let a=0;a<s;a++){
   for(let i=0;i<r;i++)if(rows[a]>>i&1)add(r+a,i);
   for(let b=0;b<a;b++)if(req[a]>>b&1)add(r+a,r+b);else opt.push([r+a,r+b]);
  }
  function check(){
   count.graphs++;
   // Direct test complement of forbidden induced graph, via endpoints masks.
   for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)if(A[a]>>b&1){
    let X=fullN&~((1<<a)|(1<<b)|A[a]|A[b]);
    for(let c=0;c<n;c++)if(X>>c&1)for(let d=c+1;d<n;d++)if((X>>d&1)&&(A[c]>>d&1)){
     if(X&~((1<<c)|(1<<d)|A[c]|A[d]))return false;
    }
   }
   for(let m of inds){let y=m;for(let i=0;i<n;i++)if((m>>i&1)&&(A[i]&m)){y=0;break}if(y)return false}
   return true;
  }
  function dfs(start,c){
   if(check()){let f=feasible(n,A,c);if(f){out.found=f;return true}}
   if(c===B)return false;
   for(let j=start;j<opt.length;j++){let [a,b]=opt[j];add(a,b);if(dfs(j+1,c+1))return true;A[a]^=1<<b;A[b]^=1<<a}
   return false;
  }
  return dfs(0,cost)
 }
 function rowsGo(rows,req,cost,minSize){
  if(cost+(s-rows.length)*minSize>B)return false;
  let a=rows.length;if(a===s)return verify(rows,req,cost);
  let cls=new Map;for(let j=0;j<r;j++){let sig=rows.map(m=>(m>>j)&1).join('');if(!cls.has(sig))cls.set(sig,[]);cls.get(sig).push(j)}
  for(let m=1;m<=full;m++){
   let sz=pc[m];if(sz<minSize||cost+sz*(s-a)>B)continue;
   let good=true;for(let vs of cls.values()){let miss=false;for(let j of vs){if(!(m>>j&1))miss=true;else if(miss){good=false;break}}if(!good)break}if(!good)continue;
   let f=0;
   for(let b=0;b<a;b++){let old=rows[b];if((m|old)!==full&&(m&~old)&&(old&~m)||pc[m|old]<2)f|=1<<b}
   if(rowsGo(rows.concat(m),req.concat(f),cost+sz+pc[f],sz))return true;
  }
  return false
 }
 if(rowsGo([],[],0,1))break;
}
return out;
}
for(let [n,b] of [[11,13],[12,19]])console.log(JSON.stringify(run(n,b)));