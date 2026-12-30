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
   if(check()){out.found={r,rows,A:A.slice(),edges:c};return true}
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
for(let [n,b] of [[10,8],[11,12],[12,17]])console.log(JSON.stringify(run(n,b)));