// Standalone Node >=18, no packages. 4-separator boundary list compatibility.
const processMode = globalThis.process?.argv?.[2] || "hall";
const parts=[];
function part(a,m){
 if(a.length===4){const g=Array(m+1).fill(0);a.forEach((x,i)=>g[x]|=1<<i);parts.push(g);return}
 for(let j=0;j<=m+1;j++)part([...a,j],Math.max(m,j));
}
part([0],0);
const P=new Map(),counts=Array(16).fill(0);
let canonical=0,nonempty=0;
function profile(){
 canonical++;
 const ls=[0,0,0,0];let c=0;
 for(let mask=0;mask<16;mask++)for(let n=0;n<counts[mask];n++,c++)
  for(let v=0;v<4;v++)if(mask>>v&1)ls[v]|=1<<c;
 if(ls.some(x=>!x))return;
 nonempty++;
 let code=0;
 if (processMode === "hall") {
 for(let j=0;j<parts.length;j++){
   const g=parts[j];let ok=true;
   for(let sub=1;sub<(1<<g.length);sub++){
     let n=0,t=0;for(let j=0;j<g.length;j++)if(sub>>j&1)t++;
     for(let i=0;i<16;i++)if(counts[i])for(let j=0;j<g.length;j++)if((sub>>j&1)&&((i&g[j])===g[j])){n+=counts[i];break}
     if(n<t){ok=false;break}
   }
   if(ok)code|=1<<j;
 }
 } else {
 // Independently enumerate actual list assignments, rather than Hall.
 for(let a=0;a<7;a++)if(ls[0]>>a&1)
 for(let b=0;b<7;b++)if(ls[1]>>b&1)
 for(let c=0;c<7;c++)if(ls[2]>>c&1)
 for(let d=0;d<7;d++)if(ls[3]>>d&1){
  const z=[a,b,c,d];
  const masks=[];
  for(let i=0;i<4;i++)if(z.indexOf(z[i])===i){let m=0;for(let j=i;j<4;j++)if(z[j]===z[i])m|=1<<j;masks.push(m)}
  for(let j=0;j<parts.length;j++)if(parts[j].length===masks.length&&parts[j].every((x,i)=>masks[i]===x)){code|=1<<j;break}
 }
 }
 const sizes=ls.map(x=>x.toString(2).replace(/0/g,"").length);
 const key=sizes.join("")+":"+code;
 if(!P.has(key))P.set(key,{sizes,p:code});
}
function enumC(i,r){if(i===15){counts[15]=r;profile();return}for(let n=0;n<=r;n++){counts[i]=n;enumC(i+1,r-n)}}
enumC(0,7);
const groups=new Map();
for(const t of P.values()){
 const key=t.sizes.join("");if(!groups.has(key))groups.set(key,[]);
 groups.get(key).push(t);
}
const edges=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)edges.push([i,j]);
let all=[];
for(let gm=0;gm<64;gm++){
 const d=[0,0,0,0],em=edges.filter((_,j)=>gm>>j&1);for(const [i,j] of em){d[i]++;d[j]++}
 const valid=parts.reduce((m,g,j)=>m|((em.every(([a,b])=>g.every(z=>!(z>>a&1)||!(z>>b&1)))?1:0)<<j),0);
 let cnt=0;const types=new Set();
 for(const aa of P.values()){
  if((aa.p&(1<<14))||!(aa.p&valid))continue;
  for(const gg of groups.values()){
   if(!gg[0].sizes.every((z,i)=>z+aa.sizes[i]>=6+d[i]))continue;
   for(const bb of gg){
    if(!(bb.p&valid)||(aa.p&bb.p&valid))continue;
    cnt++;types.add(aa.sizes.join("")+"/"+bb.sizes.join("")+" "+(aa.p&valid)+"/"+(bb.p&valid));
   }
  }
 }
 if(cnt)all.push({gm,cnt,types:[...types].sort()});
}
console.log(JSON.stringify({canonical,nonempty,profiles:P.size,parts,all}));
