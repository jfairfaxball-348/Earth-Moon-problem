/* Exact attachment-profile certificate for ALL_WHEEL_CONTACT_FOREST.md.
 * Run: node check_wheel_contact_coefficients.js
 * No dependencies, no symmetry pruning, no floating-point approximation.
 * Every number is an exactly represented integer. The complete product
 * is expanded before filtering homogeneous targets by exponent caps.
 */
function verifyWheelCoefficients() {
  // For n=4..11, expand C=P*(sum X_i)*(sum r_i X_i).
  // Store each coefficient as a vector of coefficients of r_i.
  // Base five is injective since no exponent exceeds four.
  // All integers are exact in JS Number: keys <5^11 and coefficients
  // are bounded by 2^11*11^2 before multiplying by r_i<=2.
  function gcd(a,b) {
    a=Math.abs(a); b=Math.abs(b);
    while(b) { const t=a%b; a=b; b=t; }
    return a;
  }
  function powerOfTwo(g) { return g>0 && (g&(g-1))===0; }
  function require(ok,msg) { if(!ok) throw Error(msg); }
  const results=[];
  for(let n=4;n<=11;n++) {
    const p=Array.from({length:n},(_,i)=>5**i);
    const ones=p.reduce((a,b)=>a+b,0);
    const digit=(key,i)=>Math.floor(key/p[i])%5;
    const add=(M,key,c)=>M.set(key,(M.get(key)||0)+c);
    let P=new Map([[0,1]]);
    for(let i=0;i<n;i++) {
      const Q=new Map();
      for(const [key,c] of P) {
        add(Q,key+p[i],c); add(Q,key+p[(i+1)%n],-c);
      }
      P=Q;
    }
    const B=new Map();
    for(const [key,c] of P) if(c) for(const x of p) add(B,key+x,c);
    const M=new Map();
    for(const [key,c] of B) if(c) for(let i=0;i<n;i++) {
      if(digit(key,i)>=3) continue;
      const k=key+p[i];
      if(!M.has(k)) M.set(k,Array(n).fill(0));
      M.get(k)[i]+=c;
    }
    const targets=[];
    for(const [key,v] of M) {
      const req=p.map((_,i)=>Math.max(0,digit(key,i)-1));
      if(req.every(x=>x<=2) && v.some(x=>x!==0)) targets.push([req,v]);
    }
    // Independent structural sanity check: these are homogeneous
    // degree n+2 targets, with all exponents in 0..3.
    for(const [key,v] of M) if(v.some(x=>x!==0)) {
      require(p.reduce((s,_,i)=>s+digit(key,i),0)===n+2,"degree");
    }
    const dot=(v,r)=>v.reduce((s,c,i)=>s+c*r[i],0);
    let total=0,fallback=0,exceptional=0;
    const hist={};
    for(let code=0;code<3**n;code++) {
      let q=code;const r=[];
      for(let i=0;i<n;i++) {r.push(q%3);q=Math.floor(q/3);}
      const t=r.reduce((a,b)=>a+b,0);
      if(t<3) continue;
      total++;
      let g=0;
      // First test admissible all-ones-plus-two-extra targets.
      // If this is not enough, scan the COMPLETE homogeneous table.
      for(let x=0;x<n && !powerOfTwo(g);x++) if(r[x]) {
        for(let y=x;y<n && !powerOfTwo(g);y++) if(r[y] && (x!==y||r[x]>=2)) {
          const v=M.get(ones+p[x]+p[y]);
          if(v) g=gcd(g,dot(v,r));
        }
      }
      if(!powerOfTwo(g)) {
        fallback++;
        for(const [req,v] of targets) {
          if(req.some((a,i)=>a>r[i])) continue;
          g=gcd(g,dot(v,r));
          if(powerOfTwo(g)) break;
        }
      }
      // No target was discarded for any reason except exceeding
      // the maximum possible exponent 3, or having zero vector.
      // A positive power-of-two gcd certifies all odd characteristics.
      // The only other allowed result certifies characteristic zero
      // and is used exclusively at t=3 (small-contact stability).
      if(!powerOfTwo(g)) {
        require(n%2===0 && t===3 && g===3,
          "uncovered profile: "+JSON.stringify({n,r,t,g}));
        exceptional++;
      }
      hist[g]=(hist[g]||0)+1;
    }
    require(total===3**n-1-2*n-n*(n-1)/2,"coverage count");
    results.push({n,total,targets:targets.length,fallback,exceptional,hist});
  }
  return results;
}

console.log(JSON.stringify(verifyWheelCoefficients(), null, 2));
