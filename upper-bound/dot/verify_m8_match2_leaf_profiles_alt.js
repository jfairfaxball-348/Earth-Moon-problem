// Alternate local m8 verifier: cover by four Tutte-Berge host graphs,
// choose partial pair sites before full sites; test matchings independently.
function pc(x){let z=0;while(x){x&=x-1;z++}return z}
function pairs(a){let e=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)if(a[i]>>j&1)e.push([i,j]);return e}
function host(edges){let arr=[];for(let m=0;m<1<<edges.length;m++){let a=Array(7).fill(0);for(let k=0;k<edges.length;k++)if(m>>k&1){let [i,j]=edges[k];a[i]|=1<<j;a[j]|=1<<i}arr.push(a)}return arr}
function clique(a,b){let e=[];for(let i=a;i<b;i++)for(let j=i+1;j<b;j++)e.push([i,j]);return e}
let h1=clique(0,5),h2=clique(0,3).concat(clique(3,6)),h3=clique(1,4),h4=[[0,1]];
for(let i=1;i<7;i++)h3.push([0,i]);for(let i=2;i<7;i++){h4.push([0,i],[1,i])}
let as=new Map();for(let h of [h1,h2,h3,h4])for(let a of host(h))as.set(a.join(),a);
function masks(a){let e=pairs(a),ms=[];for(let i=0;i<e.length;i++)for(let j=i+1;j<e.length;j++){let t=(1<<e[i][0])|(1<<e[i][1]),s=(1<<e[j][0])|(1<<e[j][1]);if(!(t&s))ms.push([e[i],e[j]])}return ms}
function fail(p,ms,t,r){let all=0n;for(let mi=0;mi<ms.length;mi++){let grp=Array.from({length:7},(_,i)=>i);for(let [x,y]of ms[mi])grp[y]=x;let old=-1,ok=true;
for(let row=0;row<t;row++){let g=0;for(let x=0;x<7;x++)if(p[x]>>row&1){let b=1<<grp[x];if(g&b){ok=false;break}g|=b}if(!ok||pc(g)!==r||(old!==-1&&g!==old)){ok=false;break}old=g}if(ok)all|=1n<<BigInt(mi)}return all}
function gen(a,ms,t,r,fullAllowed){let cap=a.map(x=>1+pc(x)),all=(1<<t)-1,edges=pairs(a),seen=new Map(),p=Array(7).fill(0);
function selectFull(allowed,left){if(!left){let k=p.join(),mask=fail(p,ms,t,r);if(mask)seen.set(k,{p:p.slice(),mask});return}
if(pc(allowed)<left)return;for(let z=allowed;z;z&=z-1){let x=31-Math.clz32(z&-z);p[x]=all;selectFull(z&(z-1),left-1);p[x]=0}}
function partPairs(j,st,used){if(!j){let left=r-pc(used)/2;if(left<0)return;let allowed=127^used;for(let x=0;x<7;x++)if(cap[x]<t)allowed&=~(1<<x);if(t>=3)for(let x=0;x<7;x++)if(pc(p[x])===2&&p[x]!==all)allowed&=a[x];selectFull(allowed,left);return}
for(let k=st;k<edges.length;k++){let [x,y]=edges[k],bits=(1<<x)|(1<<y);if(used&bits)continue;for(let m=1;m<all;m++){if(pc(m)>2||pc(all^m)>2||pc(m)>cap[x]||pc(all^m)>cap[y])continue;p[x]=m;p[y]=all^m;partPairs(j-1,k+1,used|bits);p[x]=p[y]=0}}}
for(let j=fullAllowed?0:1;j<=2;j++)partPairs(j,0,0);return [...seen.values()]}
function goodK25(a){let c=[];for(let x=0;x<7;x++)if(pc(a[x])>=5)c.push(x);if(c.length!==2)return null;let oth=127^((1<<c[0])|(1<<c[1]));if(c.some(x=>(a[x]&oth)!==oth))return null;for(let x=0;x<7;x++)if(oth>>x&1&&a[x]!==((1<<c[0])|(1<<c[1])))return null;return c}
let count=0,stat={},bad=[],exceptions={single3:0,leaf2:0,mixed:0,leaf2pair:0,single3pair:0};
for(let a of as.values()){let ms=masks(a);if(!ms.length)continue;count++;let all=(1n<<BigInt(ms.length))-1n,cap=a.map(x=>pc(x)+1),opt={};
for(let [tag,t,r,full] of [["single3",3,5,true],["single4",4,4,false],["single5",5,3,false],["single6",6,2,false],["single7",7,1,false],["leaf2",2,5,true],["leaf3",3,4,false],["leaf4",4,3,false],["leaf5",5,2,false],["leaf6",6,1,false],["oddleaf4",4,5,true],["oddleaf6",6,5,true],["odd5",5,5,true],["odd7",7,5,true]]){
let pp=gen(a,ms,t,r,full);let b=pp.filter(p=>p.mask===all);opt[tag]=pp;stat[tag]??={patterns:0,allfail:0};stat[tag].patterns+=pp.length;stat[tag].allfail+=b.length;
if(!["single3","leaf2"].includes(tag)&&b.length)bad.push({tag,a,b:b.map(z=>z.p)});
if(tag==="single3")for(let p of b){exceptions.single3++;let centers=goodK25(a);if(!centers||p.p.some((x,k)=>x!==(centers.includes(k)?0:7)))bad.push({tag,a,p:p.p})}}
let p3=opt.single3;for(let i=0;i<p3.length;i++)for(let j=i;j<p3.length;j++)if((p3[i].mask|p3[j].mask)===all&&p3[i].p.every((x,k)=>pc(x)+pc(p3[j].p[k])<=cap[k])){exceptions.single3pair++;bad.push({tag:"single3pair",a,p:p3[i].p,q:p3[j].p})}
let pp=opt.leaf2.filter(p=>p.mask===all);exceptions.leaf2+=pp.length;
for(let i=0;i<pp.length;i++){let p=pp[i].p;for(let j=i;j<pp.length;j++)if(p.every((x,k)=>pc(x)+pc(pp[j].p[k])<=cap[k])){exceptions.leaf2pair++;bad.push({tag:"leaf2pair",a,p,q:pp[j].p})}
for(let x=0;x<7;x++)for(let y=x+1;y<7;y++){if(!ms.every(m=>m.every(e=>e.filter(z=>z===x||z===y).length===1)))continue;
if(!p.every((z,k)=>pc(z)+(k===x||k===y?0:1)<=cap[k]))continue;
exceptions.mixed++;let centers=goodK25(a);if(!centers||!centers.includes(x)||!centers.includes(y)||p.some((z,k)=>z!==(centers.includes(k)?0:3)))bad.push({tag:"mixed",a,p,x,y})}}
}
console.log(JSON.stringify({hostsSubgraphs:as.size,tested:count,stat,exceptions,bad}))
