function pc(x){let r=0;while(x){x&=x-1;r++}return r}
function canonical(a){let n=a.length,deg=a.map(pc),classes=[];for(let d=0;d<n;d++){let g=[];for(let i=0;i<n;i++)if(deg[i]==d)g.push(i);if(g.length)classes.push(g)}
let best=Infinity,bestA;function recur(k,perm){if(k===classes.length){let z=0,bit=1;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){if(a[perm[i]]&(1<<perm[j]))z+=bit;bit*=2}if(z<best){best=z;bestA=perm.map((x,i)=>perm.reduce((s,y,j)=>s+((a[x]&(1<<y))?1<<j:0),0))}return}
function p(g,pref){if(!g.length){recur(k+1,perm.concat(pref));return}for(let i=0;i<g.length;i++)p(g.slice(0,i).concat(g.slice(i+1)),pref.concat(g[i]))}p(classes[k],[])}recur(0,[]);return [best,bestA]}
function graphs(n){let cur=[[0]];for(let k=2;k<=n;k++){let next=new Map();for(let a of cur)for(let m=0;m<1<<(k-1);m++){let b=a.map((x,i)=>x+((m&(1<<i))?1<<(k-1):0));b.push(m);let [z,bb]=canonical(b);next.set(z,bb)}cur=[...next.values()]}return cur}
function matchings(a,k,avail=(1<<a.length)-1){let out=[];function f(rem,es){if(es.length===k){out.push(es.slice());return}if(pc(rem)<2*(k-es.length))return;let x=31-Math.clz32(rem&-rem),without=rem^(1<<x);f(without,es);for(let w=a[x]&without;w;w&=w-1){let y=31-Math.clz32(w&-w);es.push([x,y]);f(without^(1<<y),es);es.pop()}}f(avail,[]);return out}
function groups(n,m){let used=0,g=m.map(e=>{used|=(1<<e[0])|(1<<e[1]);return e});for(let i=0;i<n;i++)if(!(used&(1<<i)))g.push([i]);return g}
function failures(p,gg,t,r){let mask=0n;for(let i=0;i<gg.length;i++){let seen=0,ok=true;for(let row=0;row<t;row++){let rowset=0;for(let j=0;j<gg[i].length;j++){let cnt=0;for(let x of gg[i][j])if(p[x]&(1<<row))cnt++;if(cnt>1){ok=false;break}if(cnt)rowset|=1<<j}if(!ok||pc(rowset)!==r||(row&&rowset!==seen)){ok=false;break}seen=rowset}if(ok)mask|=1n<<BigInt(i)}return mask}

// Targeted eight-site local profile probe for common-deletion M9.
// Run: node probe_m9_local_profiles.js matching3_only [indexStart] [indexEnd]
// Cases: matching3_only, matching4_all5, matching4_some6.
// Canonical graph indices are deterministic, zero-based. Each shard independent.
// No full K or general graph order search. Results are necessary interface patterns.
function opts(a,ms,t,r,full,shrink){
 let n=a.length,ar=(1<<t)-1,cap=a.map(x=>pc(x)-shrink),all=(1n<<BigInt(ms.length))-1n;
 let ev=Array(n*n).fill(0n),mv=Array(n).fill(0n),es=[];
 for(let x=0;x<n;x++)for(let y=x+1;y<n;y++)if(a[x]>>y&1)es.push([x,y]);
 for(let i=0;i<ms.length;i++){let bit=1n<<BigInt(i);for(let [x,y]of ms[i]){ev[x*n+y]|=bit;ev[y*n+x]|=bit;mv[x]|=bit;mv[y]|=bit}}
 let out=[],seen=new Set(),p=Array(n).fill(0);
 function emit(){let key=p.join();if(seen.has(key))return;seen.add(key);let mask=all;
 for(let x=0;x<n;x++){if(p[x]&&p[x]!==ar)mask&=mv[x];if(!mask)return}
 for(let [x,y]of es){let u=p[x],w=p[y],bad=false;if(u===ar||w===ar)bad=!!(u&&w);else if(u||w)bad=(u|w)!==ar||!!(u&w);
 if(bad)mask&=~ev[x*n+y];if(!mask)return}out.push({p:p.slice(),mask});}
 function select(av,k){if(!k){emit();return}if(pc(av)<k)return;for(let bits=av;bits;bits&=bits-1){let x=31-Math.clz32(bits&-bits);p[x]=ar;select(bits&(bits-1),k-1);p[x]=0}}
 function part(j,start,used){if(!j){let f=r-pc(used)/2,avail=((1<<n)-1)^used;for(let x=0;x<n;x++)if(cap[x]<t)avail&=~(1<<x);if(t>=3)for(let x=0;x<n;x++)if(pc(p[x])===2&&p[x]!==ar)avail&=a[x];if(f>=0)select(avail,f);return}
 for(let i=start;i<es.length;i++){let [x,y]=es[i],bits=(1<<x)|(1<<y);if(used&bits)continue;for(let b=1;b<ar;b++){if(pc(b)>2||pc(ar^b)>2||pc(b)>cap[x]||pc(ar^b)>cap[y])continue;p[x]=b;p[y]=ar^b;part(j-1,i+1,used|bits);p[x]=p[y]=0}}}
 for(let j=full?0:1;j<=Math.min(r,ms[0].length);j++)part(j,0,0);return out
}
const cases={matching3_only:{k:3,shrink:0},matching4_all5:{k:3,shrink:2},matching4_some6:{k:4,shrink:0}};
const name=process.argv[2]||"matching3_only",C=cases[name],start=+(process.argv[3]||0),end=+(process.argv[4]||12346);
if(!C)throw Error("bad case");let qs=graphs(8),s0={},count=0,worst=[];
for(let i=start;i<Math.min(end,qs.length);i++){let a=qs[i],m4=matchings(a,4);
 if(name==="matching3_only"&&m4.length||name!=="matching3_only"&&!m4.length)continue;let ms=C.k===4?m4:matchings(a,3);if(!ms.length)continue;if(C.shrink&&a.some(x=>pc(x)<2))continue;count++;
 let all=(1n<<BigInt(ms.length))-1n,f=a.reduce((s,x)=>s+pc(x),0)/2,budget=2*f-C.shrink*8;if(budget<7)continue;
 let kinds=C.k===4?[["single4",4,4,false],["leaf3",3,4,false],["leaf4",4,3,false]]:[["single3",3,5,true],["single4",4,4,false],["leaf2",2,5,true],["leaf3",3,4,false],["leaf4",4,3,false],["oddleaf4",4,5,true],["oddleaf6",6,5,true],["odd5",5,5,true],["odd7",7,5,true]];
 for(let [tag,t,r,full]of kinds){let pp=opts(a,ms,t,r,full,C.shrink);let st=s0[tag]??{patterns:0,allfail:0,maxfrac:0};st.patterns+=pp.length;for(let p of pp){let n=0;for(let x=p.mask;x;x&=x-1n)n++;st.maxfrac=Math.max(st.maxfrac,n/ms.length);if(p.mask===all){st.allfail++;if(worst.length<100)worst.push({a,tag,p:p.p,ms:ms.length,budget,index:i})}}s0[tag]=st}
 if(count%100===0)console.log(JSON.stringify({name,start,end,index:i,count,s0,worst}));
}
console.log(JSON.stringify({name,start,end,count,s0,worst,done:true,graphs:qs.length}));
