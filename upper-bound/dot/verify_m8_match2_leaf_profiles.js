function pc(x){let r=0;while(x){x&=x-1;r++}return r}
function canonical(a){let n=a.length,deg=a.map(pc),classes=[];for(let d=0;d<n;d++){let g=[];for(let i=0;i<n;i++)if(deg[i]==d)g.push(i);if(g.length)classes.push(g)}
let best=Infinity,bestA;function recur(k,perm){if(k===classes.length){let z=0,bit=1;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){if(a[perm[i]]&(1<<perm[j]))z+=bit;bit*=2}if(z<best){best=z;bestA=perm.map((x,i)=>perm.reduce((s,y,j)=>s+((a[x]&(1<<y))?1<<j:0),0))}return}
function p(g,pref){if(!g.length){recur(k+1,perm.concat(pref));return}for(let i=0;i<g.length;i++)p(g.slice(0,i).concat(g.slice(i+1)),pref.concat(g[i]))}p(classes[k],[])}recur(0,[]);return [best,bestA]}
function graphs(n){let cur=[[0]];for(let k=2;k<=n;k++){let next=new Map();for(let a of cur)for(let m=0;m<1<<(k-1);m++){let b=a.map((x,i)=>x+((m&(1<<i))?1<<(k-1):0));b.push(m);let [z,bb]=canonical(b);next.set(z,bb)}cur=[...next.values()]}return cur}
function matchings(a,k,avail=(1<<a.length)-1){let out=[];function f(rem,es){if(es.length===k){out.push(es.slice());return}if(pc(rem)<2*(k-es.length))return;let x=31-Math.clz32(rem&-rem),without=rem^(1<<x);f(without,es);for(let w=a[x]&without;w;w&=w-1){let y=31-Math.clz32(w&-w);es.push([x,y]);f(without^(1<<y),es);es.pop()}}f(avail,[]);return out}
function groups(n,m){let used=0,g=m.map(e=>{used|=(1<<e[0])|(1<<e[1]);return e});for(let i=0;i<n;i++)if(!(used&(1<<i)))g.push([i]);return g}
function failures(p,gg,t,r){let mask=0n;for(let i=0;i<gg.length;i++){let seen=0,ok=true;for(let row=0;row<t;row++){let rowset=0;for(let j=0;j<gg[i].length;j++){let cnt=0;for(let x of gg[i][j])if(p[x]&(1<<row))cnt++;if(cnt>1){ok=false;break}if(cnt)rowset|=1<<j}if(!ok||pc(rowset)!==r||(row&&rowset!==seen)){ok=false;break}seen=rowset}if(ok)mask|=1n<<BigInt(i)}return mask}
function patterns(a,ms,t,r,fullAllowed){let n=a.length,all=(1<<t)-1,cap=a.map(x=>pc(x)+1),gg=ms.map(m=>groups(n,m)),seen=new Map();
for(let g of gg){let p=Array(n).fill(0);
function rec(i,left,parts){if(left<0||left>g.length-i)return;if(i===g.length){if(left||(!parts&&!fullAllowed))return;for(let x=0;x<n;x++)if(pc(p[x])===2&&p[x]!==all){for(let y=0;y<n;y++)if(p[y]===all&&t>=3&&!(a[x]&(1<<y)))return}let key=p.join(",");if(seen.has(key))return;let mask=failures(p,gg,t,r);if(mask)seen.set(key,{p:p.slice(),mask});return}
let e=g[i];rec(i+1,left,parts);if(left===0)return;
for(let x of e)if(cap[x]>=t){p[x]=all;rec(i+1,left-1,parts);p[x]=0}
if(e.length===2&&t<=4)for(let m=1;m<all;m++)if(pc(m)<=2&&pc(all^m)<=2&&pc(m)<=cap[e[0]]&&pc(all^m)<=cap[e[1]]){p[e[0]]=m;p[e[1]]=all^m;rec(i+1,left-1,parts+1);p[e[0]]=p[e[1]]=0}}
rec(0,r,0)}
return [...seen.values()]}
let qs=graphs(7),stats={},unresolved=[],pairFail=[];let tested=0;
for(let a of qs){if(matchings(a,3).length)continue;let ms=matchings(a,2);if(!ms.length)continue;tested++;let all=(1n<<BigInt(ms.length))-1n;for(let [tag,t,r,full] of [["single3",3,5,true],["single4",4,4,false],["single5",5,3,false],["single6",6,2,false],["single7",7,1,false],["leaf2",2,5,true],["leaf3",3,4,false],["leaf4",4,3,false],["leaf5",5,2,false],["leaf6",6,1,false],["oddleaf4",4,5,true],["oddleaf6",6,5,true],["odd5",5,5,true],["odd7",7,5,true]]){let pp=patterns(a,ms,t,r,full);let st=stats[tag]??{patterns:0,allfail:0,maxfrac:0};st.patterns+=pp.length;for(let p of pp){let frac=0;for(let x=p.mask;x;x&=x-1n)frac++;st.maxfrac=Math.max(st.maxfrac,frac/ms.length);if(p.mask===all){st.allfail++;if(unresolved.length<50)unresolved.push({a,tag,p:p.p,ms})}}stats[tag]=st;
if(tag==="single3"){for(let i=0;i<pp.length;i++)for(let j=i;j<pp.length;j++)if((pp[i].mask|pp[j].mask)===all&&pp[i].p.every((x,k)=>pc(x)+pc(pp[j].p[k])<=1+pc(a[k]))){if(pairFail.length<20)pairFail.push({a,p:pp[i].p,q:pp[j].p,ms});break}}
}}
console.log(JSON.stringify({tested,total:qs.length,stats,unresolved,pairFail}));