// pa2: optimised part_anneal. Minimises T_k(U) = number of partitions of V into <=k independent sets of a biplanar graph
// U = T0 u T1 (+J extra edges). Keeps the explicit partition list; removals are scored count-only and re-enumerated on acceptance.
// usage: pa2 n k secs seed Thi Tlo perRun outprefix J stop W [startfile]      env: SW = swap percentage, VERB
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <chrono>
#include <algorithm>
#include <string>
using namespace std; typedef uint64_t u64; typedef uint32_t u32; typedef uint8_t u8; typedef long long ll;
struct Rng { u64 s; Rng(u64 x):s(x*0x9E3779B97F4A7C15ULL^0xD1B54A32D192ED03ULL){ if(!s) s=1; for(int i=0;i<8;i++) next(); }
  inline u64 next(){ s^=s<<13; s^=s>>7; s^=s<<17; return s; } inline u32 below(u32 n){ return (u32)(((next()>>32)*(u64)n)>>32); } inline double unit(){ return (next()>>11)*(1.0/9007199254740992.0);} };
static const int MAXN=40; static const int CAP=600000;
struct Tri { int n; int8_t apex[MAXN][MAXN]; int eu[3*MAXN], ev[3*MAXN], m;
  void clear(int n_){ n=n_; memset(apex,-1,sizeof apex); m=0; }
  void addtri(int a,int b,int c){ apex[a][b]=c; apex[b][c]=a; apex[c][a]=b; }
  void build(int n_, Rng&r){ clear(n_); vector<int> p(n); for(int i=0;i<n;i++) p[i]=i; for(int i=n-1;i>0;i--) swap(p[i],p[r.below(i+1)]);
    int N=p[0],S=p[1],k=n-2; for(int i=0;i<k;i++){ int a=p[2+i], b=p[2+(i+1)%k]; addtri(N,a,b); addtri(S,b,a);} edges(); }
  void edges(){ m=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(apex[i][j]>=0){ eu[m]=i; ev[m]=j; m++; } }
  inline bool has(int a,int b) const { return apex[a][b]>=0; }
  inline void flip(int e,int a,int b,int c,int d){ apex[a][b]=apex[b][a]=-1; apex[a][d]=c; apex[d][c]=a; apex[c][a]=d; apex[b][c]=d; apex[c][d]=b; apex[d][b]=c; eu[e]=c; ev[e]=d; } };
static int n,k; static u64 adj[MAXN]; static u64 ALL;
static u8 col[MAXN][CAP]; static int np=0; static u8 ncol[MAXN][CAP]; static int nn=0;
static u64 cls[16]; static u8 cur[MAXN]; static ll room, cntr;
// c0..c3: bit-sliced number of OPEN classes available for each vertex of unc
static bool reccount(u64 unc,int open,u64 c0,u64 c1,u64 c2,u64 c3){
  if(!unc){ return ++cntr<=room; }
  u64 any=c0|c1|c2|c3; u64 zero=unc&~any; bool nw=open<k;
  if(!nw&&zero) return true;
  if(!(unc&(unc-1))){ int v=__builtin_ctzll(unc); int c=(int)((c0>>v&1)|((c1>>v&1)<<1)|((c2>>v&1)<<2)|((c3>>v&1)<<3))+(nw?1:0); cntr+=c; return cntr<=room; }
  if(zero){ int v=__builtin_ctzll(zero); if(zero&(zero-1)){ int bd=-1; u64 q=zero; while(q){ int x=__builtin_ctzll(q); q&=q-1; int d=__builtin_popcountll(adj[x]&unc); if(d>bd){bd=d;v=x;} } }
    u64 r=unc&~(1ULL<<v), x=r&~adj[v]; u64 s=cls[open]; cls[open]=adj[v]; u64 a0=c0&r,a1=c1&r,a2=c2&r,a3=c3&r,t=a0&x; a0^=x; u64 t2=a1&t; a1^=t; t=a2&t2; a2^=t2; a3^=t; bool ok=reccount(r,open+1,a0,a1,a2,a3); cls[open]=s; return ok; }
  u64 pick=c0&~(c1|c2|c3); if(!pick){ pick=~c0&c1&~(c2|c3); if(!pick){ pick=c0&c1&~(c2|c3); if(!pick){ pick=~c0&~c1&c2&~c3; if(!pick) pick=unc; } } }
  int v=__builtin_ctzll(pick); if(pick&(pick-1)){ int bd=-1; u64 q=pick; while(q){ int x=__builtin_ctzll(q); q&=q-1; int d=__builtin_popcountll(adj[x]&unc); if(d>bd){bd=d;v=x;} } }
  u64 r=unc&~(1ULL<<v); u64 a0=c0&r,a1=c1&r,a2=c2&r,a3=c3&r;
  for(int j=0;j<open;j++) if(!(cls[j]>>v&1)){ u64 s=cls[j]; u64 x=r&adj[v]&~s; cls[j]=s|adj[v]; u64 b0=a0^x,t=~a0&x,b1=a1^t,t2=~a1&t,b2=a2^t2,t3=~a2&t2,b3=a3^t3; bool ok=reccount(r,open,b0,b1,b2,b3); cls[j]=s; if(!ok) return false; }
  if(nw){ u64 s=cls[open]; cls[open]=adj[v]; u64 x=r&~adj[v]; u64 b0=a0^x,t=a0&x,b1=a1^t,t2=a1&t,b2=a2^t2,t3=a2&t2,b3=a3^t3; bool ok=reccount(r,open+1,b0,b1,b2,b3); cls[open]=s; if(!ok) return false; }
  return true; }
static bool recstore(u64 unc,int open,u64 c0,u64 c1,u64 c2,u64 c3){
  if(!unc){ if(nn>=CAP) return false; for(int v=0;v<n;v++) ncol[v][nn]=cur[v]; nn++; return true; }
  u64 any=c0|c1|c2|c3; u64 zero=unc&~any; bool nw=open<k; if(!nw&&zero) return true;
  if(zero){ int v=__builtin_ctzll(zero); if(zero&(zero-1)){ int bd=-1; u64 q=zero; while(q){ int x=__builtin_ctzll(q); q&=q-1; int d=__builtin_popcountll(adj[x]&unc); if(d>bd){bd=d;v=x;} } }
    u64 r=unc&~(1ULL<<v), x=r&~adj[v]; u64 s=cls[open]; cls[open]=adj[v]; cur[v]=open; u64 a0=c0&r,a1=c1&r,a2=c2&r,a3=c3&r,t=a0&x; a0^=x; u64 t2=a1&t; a1^=t; t=a2&t2; a2^=t2; a3^=t; bool ok=recstore(r,open+1,a0,a1,a2,a3); cls[open]=s; return ok; }
  u64 pick=c0&~(c1|c2|c3); if(!pick){ pick=~c0&c1&~(c2|c3); if(!pick){ pick=c0&c1&~(c2|c3); if(!pick){ pick=~c0&~c1&c2&~c3; if(!pick) pick=unc; } } }
  int v=__builtin_ctzll(pick); if(pick&(pick-1)){ int bd=-1; u64 q=pick; while(q){ int x=__builtin_ctzll(q); q&=q-1; int d=__builtin_popcountll(adj[x]&unc); if(d>bd){bd=d;v=x;} } }
  u64 r=unc&~(1ULL<<v); u64 a0=c0&r,a1=c1&r,a2=c2&r,a3=c3&r;
  for(int j=0;j<open;j++) if(!(cls[j]>>v&1)){ u64 s=cls[j]; u64 x=r&adj[v]&~s; cls[j]=s|adj[v]; cur[v]=j; u64 b0=a0^x,t=~a0&x,b1=a1^t,t2=~a1&t,b2=a2^t2,t3=~a2&t2,b3=a3^t3; bool ok=recstore(r,open,b0,b1,b2,b3); cls[j]=s; if(!ok) return false; }
  if(nw){ u64 s=cls[open]; cls[open]=adj[v]; cur[v]=open; u64 x=r&~adj[v]; u64 b0=a0^x,t=a0&x,b1=a1^t,t2=a1&t,b2=a2^t2,t3=a2&t2,b3=a3^t3; bool ok=recstore(r,open+1,b0,b1,b2,b3); cls[open]=s; if(!ok) return false; }
  return true; }
static inline bool pairgo(int a,int b,bool store){ u64 f=adj[a]|adj[b]; cls[0]=f; u64 unc=ALL&~(1ULL<<a)&~(1ULL<<b); cur[a]=cur[b]=0; u64 c0=unc&~f; return store?recstore(unc,1,c0,0,0,0):reccount(unc,1,c0,0,0,0); }
static bool hasClique(u64 cand,int need){ if(need<=0) return true; if(__builtin_popcountll(cand)<need) return false; if(need==1) return true; while(__builtin_popcountll(cand)>=need){ int v=__builtin_ctzll(cand); cand&=cand-1; if(hasClique(cand&adj[v],need-1)) return true; } return false; }
int main(int argc,char**argv){ if(argc<10){ fprintf(stderr,"usage: n k secs seed Thi Tlo per pre J [stop W start]\n"); return 1; }
  n=atoi(argv[1]); k=atoi(argv[2]); double secs=atof(argv[3]); u64 seed=strtoull(argv[4],0,10); double Thi=atof(argv[5]),Tlo=atof(argv[6]),per=atof(argv[7]); string pre=argv[8]; int J=atoi(argv[9]); int stopAt=argc>10?atoi(argv[10]):0; int W=argc>11?atoi(argv[11]):99; const char*start=argc>12?argv[12]:0;
  u32 SW=getenv("SW")?atoi(getenv("SW")):4; bool verb=getenv("VERB")!=0; ALL=(1ULL<<n)-1; Rng r(seed); static Tri T[2]; static int8_t cnt[MAXN][MAXN]; int xa[8],xb[8];
  auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  int best=1<<30; int runs=0; ll evals=0,accs=0; vector<int> bests; static u8 keep[CAP]; static vector<pair<int,int>> A,R,realA,realR; double Tc=Thi;
  auto tryMove=[&]()->bool{ evals++; realA.clear(); realR.clear();
    for(auto&e:A){ int a=e.first,b=e.second; if(cnt[a][b]++==0){ adj[a]|=1ULL<<b; adj[b]|=1ULL<<a; realA.push_back(e);} cnt[b][a]=cnt[a][b]; }
    for(auto&e:R){ int a=e.first,b=e.second; if(--cnt[a][b]==0) realR.push_back(e); cnt[b][a]=cnt[a][b]; }
    bool ok=true; if(W<99){ // clique test on the graph after removals
      for(auto&e:realR){ adj[e.first]&=~(1ULL<<e.second); adj[e.second]&=~(1ULL<<e.first); } for(auto&e:realA) if(ok&&cnt[e.first][e.second]>0&&hasClique(adj[e.first]&adj[e.second],W-1)) ok=false; for(auto&e:realR){ adj[e.first]|=(1ULL<<e.second); adj[e.second]|=(1ULL<<e.first); } }
    int kept=np; if(ok){ double lim=(double)(np+1)*exp(-Tc*log(r.unit()+1e-300))-1;
      if(realA.size()==1){ const u8*x=col[realA[0].first],*y=col[realA[0].second]; int kk=0; for(int p=0;p<np;p++) kk+=x[p]!=y[p]; kept=kk; }
      else if(!realA.empty()){ memset(keep,1,np); for(auto&e:realA){ const u8*x=col[e.first],*y=col[e.second]; for(int p=0;p<np;p++) keep[p]&=(x[p]!=y[p]); } int kk=0; for(int p=0;p<np;p++) kk+=keep[p]; kept=kk; }
      if(kept>lim) ok=false; else { double rm=lim-kept; room=rm>CAP-kept-1?CAP-kept-1:(ll)rm; cntr=0; for(auto&e:realR){ int a=e.first,b=e.second; adj[a]&=~(1ULL<<b); adj[b]&=~(1ULL<<a); if(ok) ok=pairgo(a,b,false); }
        if(ok&&!realR.empty()&&cntr){ for(auto&e:realR){ adj[e.first]|=(1ULL<<e.second); adj[e.second]|=(1ULL<<e.first); } nn=0; for(auto&e:realR){ int a=e.first,b=e.second; adj[a]&=~(1ULL<<b); adj[b]&=~(1ULL<<a); pairgo(a,b,true); } if(nn!=cntr){ printf("COUNT BUG %d %lld\n",nn,cntr); exit(3);} } else nn=0; } }
    if(!ok){ for(auto&e:R){ int a=e.first,b=e.second; if(cnt[a][b]++==0){ adj[a]|=1ULL<<b; adj[b]|=1ULL<<a; } cnt[b][a]=cnt[a][b]; }
      for(auto&e:A){ int a=e.first,b=e.second; if(--cnt[a][b]==0){ adj[a]&=~(1ULL<<b); adj[b]&=~(1ULL<<a);} cnt[b][a]=cnt[a][b]; } return false; }
    if(kept<np){ if(realA.size()==1){ const u8*x=col[realA[0].first],*y=col[realA[0].second]; for(int p=0;p<np;p++) keep[p]=x[p]!=y[p]; }
      static int idx[CAP]; int q=0; for(int p=0;p<np;p++){ idx[q]=p; q+=keep[p]; } for(int v=0;v<n;v++){ u8*c=col[v]; for(int i=0;i<q;i++) c[i]=c[idx[i]]; } np=q; }
    if(nn){ for(int v=0;v<n;v++) memcpy(col[v]+np,ncol[v],nn); np+=nn; } accs++; return true; };
  while(el()<secs){ runs++; bool fromfile=false; vector<pair<int,int>> xs;
    if(start){ FILE*f=fopen(start,"r"); int nn0,mm,tt; if(f&&fscanf(f,"%d %d %d",&nn0,&mm,&tt)==3){ int L,a,b,c; char tag; T[0].clear(n); T[1].clear(n); int cntf=0; while(fscanf(f," %c %d %d %d %d",&tag,&L,&a,&b,&c)==5){ if(tag=='F'){ T[L].addtri(a,b,c); cntf++; } else if(tag=='X') xs.push_back({a,b}); }
        for(int v=nn0;v<n;v++) for(int l=0;l<2;l++){ T[l].edges(); int e=r.below(T[l].m); int p=T[l].eu[e],w=T[l].ev[e]; if(r.below(2)) swap(p,w); int z=T[l].apex[p][w]; T[l].addtri(p,w,v); T[l].addtri(w,z,v); T[l].addtri(z,p,v); } T[0].edges(); T[1].edges(); fromfile=cntf>0; } if(f) fclose(f); }
    if(!fromfile) for(int l=0;l<2;l++){ T[l].build(n,r); for(int i=0;i<30*n;i++){ int e=r.below(T[l].m); int a=T[l].eu[e],b=T[l].ev[e],c=T[l].apex[a][b],d=T[l].apex[b][a]; if(c==d||T[l].has(c,d)) continue; T[l].flip(e,a,b,c,d);} }
    memset(cnt,0,sizeof cnt); memset(adj,0,sizeof adj); auto inc=[&](int a,int b){ cnt[a][b]++; cnt[b][a]=cnt[a][b]; adj[a]|=1ULL<<b; adj[b]|=1ULL<<a; };
    for(int l=0;l<2;l++) for(int e=0;e<T[l].m;e++) inc(T[l].eu[e],T[l].ev[e]);
    for(int i=(int)xs.size()-1;i>0;i--) swap(xs[i],xs[r.below(i+1)]); for(int j=0;j<J;j++){ if(j<(int)xs.size()){ xa[j]=xs[j].first; xb[j]=xs[j].second; } else do{ xa[j]=r.below(n); xb[j]=r.below(n);}while(xa[j]==xb[j]); inc(xa[j],xb[j]); }
    // cheap pre-descent on duplicate edges until the list fits
    int tries=0; while(true){ room=CAP/2; cntr=0; if(reccount(ALL,0,0,0,0,0)) break; if(++tries>3000) break; for(int q=0;q<20;q++){ int l=r.below(2); int e=r.below(T[l].m); int a=T[l].eu[e],b=T[l].ev[e],c=T[l].apex[a][b],d=T[l].apex[b][a]; if(T[l].has(c,d)) continue; if(!((cnt[c][d]==0)||(cnt[a][b]>1))) continue; T[l].flip(e,a,b,c,d); if(--cnt[a][b]==0){ adj[a]&=~(1ULL<<b); adj[b]&=~(1ULL<<a);} cnt[b][a]=cnt[a][b]; inc(c,d);} }
    nn=0; recstore(ALL,0,0,0,0,0); np=nn; for(int v=0;v<n;v++) memcpy(col[v],ncol[v],np);
    int rb=np; double rs=el(); ll it=0; Tc=Thi; if(verb) fprintf(stderr,"start np=%d tries=%d\n",np,tries);
    auto save=[&](){ string fn=pre+".txt"; FILE*g=fopen(fn.c_str(),"w"); int m=0; for(int i=0;i<n;i++) m+=__builtin_popcountll(adj[i]); fprintf(g,"%d %d %d\n",n,m/2,np); for(int L=0;L<2;L++) for(int a=0;a<n;a++) for(int b=a+1;b<n;b++){ int c=T[L].apex[a][b]; if(c>b) fprintf(g,"F %d %d %d %d\n",L,a,b,c); c=T[L].apex[b][a]; if(c>b) fprintf(g,"F %d %d %d %d\n",L,b,a,c); } for(int j=0;j<J;j++) fprintf(g,"X 2 %d %d 0\n",xa[j],xb[j]); fclose(g); };
    double nextv=0; if(start&&np<best){ best=np; save(); }
    while(true){ if((it&63)==0){ double x=(el()-rs)/per; if(x>=1||el()>secs) break; Tc=Thi*pow(Tlo/Thi,x); if(verb&&x>=nextv){ fprintf(stderr,"x=%.2f T=%.3f np=%d best=%d ev=%lld acc=%lld\n",x,Tc,np,rb,evals,accs); nextv+=0.1; } } it++;
      u32 mv=r.below(100); A.clear(); R.clear();
      if(J&&mv<6){ int j=r.below(J); int a=xa[j],b=xb[j],c,d; if(r.below(2)){ c=r.below(2)?a:b; d=r.below(n); } else { c=r.below(n); d=r.below(n);} if(c==d||(c==a&&d==b)||(c==b&&d==a)) continue; A.push_back({c,d}); R.push_back({a,b}); if(tryMove()){ xa[j]=c; xb[j]=d; } else continue; }
      else if(mv<12){ int l=r.below(2); Tri&t=T[l]; int v=r.below(n); int nb[4],q=0; for(int x=0;x<n&&q<4;x++) if(t.apex[v][x]>=0) nb[q++]=x; if(q!=3) continue; int a=nb[0],b=t.apex[v][a],c=nb[0]^nb[1]^nb[2]^a^b; if(b!=nb[1]&&b!=nb[2]) continue;
        int e=r.below(t.m); int p=t.eu[e],w=t.ev[e]; if(r.below(2)) swap(p,w); if(p==v||w==v) continue; int z=t.apex[p][w]; if(z==v) continue; 
        for(int x:{p,w,z}) if(x!=a&&x!=b&&x!=c) A.push_back({v,x}); for(int x:{a,b,c}) if(x!=p&&x!=w&&x!=z) R.push_back({v,x}); if(A.empty()) continue;
        if(!tryMove()) continue; for(int x:{a,b,c}) t.apex[v][x]=t.apex[x][v]=-1; if(t.apex[a][b]==v) t.addtri(a,b,c); else t.addtri(b,a,c); t.addtri(p,w,v); t.addtri(w,z,v); t.addtri(z,p,v); t.edges(); }
      else if(mv<12+SW){ int l=r.next()>>63; Tri&t=T[l]; int u=r.below(n),v=r.below(n); if(u==v) continue; auto P=[&](int x){return x==u?v:(x==v?u:x);};
        for(int x=0;x<n;x++){ if(x==u||x==v) continue; bool hu=t.apex[u][x]>=0,hv=t.apex[v][x]>=0; if(hu&&!hv){ A.push_back({v,x}); R.push_back({u,x}); } else if(hv&&!hu){ A.push_back({u,x}); R.push_back({v,x}); } }
        if(A.empty()) continue; if(!tryMove()) continue; static Tri S; S=t; t.clear(n); for(int a=0;a<n;a++) for(int b=0;b<n;b++) if(S.apex[a][b]>=0) t.apex[P(a)][P(b)]=P(S.apex[a][b]); t.edges(); }
      else { int l=r.next()>>63; Tri&t=T[l]; int e=r.below(t.m); int a=t.eu[e],b=t.ev[e],c=t.apex[a][b],d=t.apex[b][a]; if(t.has(c,d)) continue; A.push_back({c,d}); R.push_back({a,b}); if(!tryMove()) continue; t.flip(e,a,b,c,d); }
      if(np<rb){ rb=np; if(np<best){ best=np; save(); if(best<=stopAt){ bests.push_back(rb); goto done; } } } }
    bests.push_back(rb); }
done: sort(bests.begin(),bests.end()); printf("{\"n\":%d,\"k\":%d,\"J\":%d,\"W\":%d,\"best\":%d,\"runs\":%d,\"kev\":%lld,\"kacc\":%lld,\"t\":%.0f,\"rb\":[",n,k,J,W,best,runs,evals/1000,accs/1000,el()); for(size_t i=0;i<bests.size()&&i<12;i++) printf("%s%d",i?",":"",bests[i]); printf("]}\n");
  nn=0; recstore(ALL,0,0,0,0,0); if(nn!=np) printf("MISMATCH list %d recount %d\n",np,nn); }
