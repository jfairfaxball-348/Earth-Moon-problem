// Random search for a biplanar graph that needs more than k colours and has all its vertices of large degree among 0..w-1.
// It is the search behind the remark on random searches in section 4 of FOUR_HIGH_VERTICES.md.  Finding nothing proves nothing.
//
//   g++ -O3 -march=native -std=c++17 -o search_large search_large.cpp
//   ./search_large n k w D seconds seed Thigh Tlow secondsPerRun lambda outfile
//   ./search_large 18 8 2 9 150 1 0.6 0.08 25 0.7 found.txt               one of the runs of 24 December 2026
//   ADJ=1 ./search_large 15 8 2 9 150 1 0.6 0.08 25 0.7 found.txt         a control: it finds K2 v C5[3,2,3,3,2] or a like graph
//
// Vertices 0..w-1 are pairwise nonadjacent (with ADJ=1 they may be adjacent) and may have any degree.  The others should have
// degree at most D.  The graph is the union of two triangulations with some edges masked.  Moves: flip an edge, move a vertex of
// degree 3, exchange two vertices, mask or unmask an edge.  The energy is log(1 + number of partitions into at most k
// independent sets) + lambda * (total excess of the degrees over D).  A graph with energy 0 is written to outfile as
// "n edges | layer 1 | layer 2".  Colourings and splits in outfile should be checked by another program.
//
// Adapted from validation/lower-bound/flip-annealing/src/pa2.cpp.  The counting of partitions is taken over unchanged.
#include <utility>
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
static int cnt[MAXN][MAXN]; static bool mask_[MAXN][MAXN]; static int W,D; static double lam; static bool ADJ=getenv("ADJ")!=0;
static inline bool eff(int a,int b){ return cnt[a][b]>0&&!mask_[a][b]&&!(a<W&&b<W&&!ADJ); }
static int pen(){ int s=0; for(int v=W;v<n;v++){ int d=__builtin_popcountll(adj[v]); if(d>D) s+=d-D; } return s; }
int main(int argc,char**argv){ n=atoi(argv[1]); k=atoi(argv[2]); W=atoi(argv[3]); D=atoi(argv[4]); double secs=atof(argv[5]); u64 seed=strtoull(argv[6],0,10); double Thi=atof(argv[7]),Tlo=atof(argv[8]),per=atof(argv[9]); lam=atof(argv[10]); string out=argv[11];
  ALL=(1ULL<<n)-1; Rng r(seed); static Tri T[2]; auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  static u8 keep[CAP]; vector<pair<int,int>> A,R,TA,TR; double Tc=Thi; double bestE=1e9; int found=0,runs=0; ll evals=0; vector<pair<int,int>> bests;
  auto set=[&](int a,int b,bool on){ if(on){ adj[a]|=1ULL<<b; adj[b]|=1ULL<<a; } else { adj[a]&=~(1ULL<<b); adj[b]&=~(1ULL<<a);} };
  // A: pairs whose count goes up, R: down, M: toggled masks
  auto tryMove=[&](vector<pair<int,int>>&A,vector<pair<int,int>>&R,int ma,int mb)->bool{ evals++; vector<pair<int,int>> all; TA.clear(); TR.clear();
    for(auto e:A) all.push_back(minmax(e.first,e.second)); for(auto e:R) all.push_back(minmax(e.first,e.second)); if(ma>=0) all.push_back(minmax(ma,mb)); sort(all.begin(),all.end()); all.erase(unique(all.begin(),all.end()),all.end());
    vector<char> was; for(auto&e:all) was.push_back(eff(e.first,e.second)); int p0=pen();
    for(auto&e:A){ cnt[e.first][e.second]++; cnt[e.second][e.first]++; } for(auto&e:R){ cnt[e.first][e.second]--; cnt[e.second][e.first]--; } if(ma>=0){ mask_[ma][mb]^=1; mask_[mb][ma]=mask_[ma][mb]; }
    for(size_t i=0;i<all.size();i++){ bool now=eff(all[i].first,all[i].second); if(now&&!was[i]) TA.push_back(all[i]); if(!now&&was[i]) TR.push_back(all[i]); }
    for(auto&e:TA) set(e.first,e.second,true); for(auto&e:TR) set(e.first,e.second,false); int p1=pen();
    double lim=(double)(np+1)*exp(-lam*(p1-p0)-Tc*log(r.unit()+1e-300))-1; bool ok=lim>=0; int kept=np;
    if(ok&&!TA.empty()){ memset(keep,1,np); for(auto&e:TA){ const u8*x=col[e.first],*y=col[e.second]; for(int p=0;p<np;p++) keep[p]&=(x[p]!=y[p]); } int kk=0; for(int p=0;p<np;p++) kk+=keep[p]; kept=kk; }
    if(kept>lim) ok=false;
    if(ok&&!TR.empty()){ double rm=lim-kept; room=rm>CAP-kept-1?CAP-kept-1:(ll)rm; cntr=0; nn=0;
      // partitions that put the ends of a removed edge together; later removed edges still count as edges, to avoid double counting
      for(auto&e:TR) set(e.first,e.second,true); for(size_t i=0;i<TR.size()&&ok;i++){ set(TR[i].first,TR[i].second,false); ok=pairgo(TR[i].first,TR[i].second,false); }
      if(ok&&cntr){ for(auto&e:TR) set(e.first,e.second,true); for(auto&e:TR){ set(e.first,e.second,false); pairgo(e.first,e.second,true); } } for(auto&e:TR) set(e.first,e.second,false); }
    else nn=0;
    if(!ok){ for(auto&e:TA) set(e.first,e.second,false); for(auto&e:TR) set(e.first,e.second,true); for(auto&e:A){ cnt[e.first][e.second]--; cnt[e.second][e.first]--; } for(auto&e:R){ cnt[e.first][e.second]++; cnt[e.second][e.first]++; } if(ma>=0){ mask_[ma][mb]^=1; mask_[mb][ma]=mask_[ma][mb]; } nn=0; return false; }
    if(kept<np){ static int idx[CAP]; int q=0; for(int p=0;p<np;p++){ idx[q]=p; q+=keep[p]; } for(int v=0;v<n;v++){ u8*c=col[v]; for(int i=0;i<q;i++) c[i]=c[idx[i]]; } np=q; }
    if(nn){ for(int v=0;v<n;v++) memcpy(col[v]+np,ncol[v],nn); np+=nn; nn=0; } return true; };
  while(el()<secs){ runs++; for(int l=0;l<2;l++){ T[l].build(n,r); for(int i=0;i<30*n;i++){ int e=r.below(T[l].m); int a=T[l].eu[e],b=T[l].ev[e],c=T[l].apex[a][b],d=T[l].apex[b][a]; if(c==d||T[l].has(c,d)) continue; T[l].flip(e,a,b,c,d);} }
    memset(cnt,0,sizeof cnt); memset(mask_,0,sizeof mask_); memset(adj,0,sizeof adj); for(int l=0;l<2;l++) for(int e=0;e<T[l].m;e++){ cnt[T[l].eu[e]][T[l].ev[e]]++; cnt[T[l].ev[e]][T[l].eu[e]]++; }
    for(int a=0;a<n;a++) for(int b=a+1;b<n;b++) if(eff(a,b)) set(a,b,true);
    room=CAP-1; cntr=0; if(!reccount(ALL,0,0,0,0,0)) continue; nn=0; recstore(ALL,0,0,0,0,0); np=nn; for(int v=0;v<n;v++) memcpy(col[v],ncol[v],np); nn=0;
    double rs=el(); ll it=0; double runbest=1e9; pair<int,int> rb{0,0};
    while(true){ if((it++&63)==0){ double x=(el()-rs)/per; if(x>=1||el()>secs) break; Tc=Thi*pow(Tlo/Thi,x); }
      u32 mv=r.below(100); A.clear(); R.clear();
      if(mv<25){ int a,b; if(r.below(2)){ int l=r.below(2),e=r.below(T[l].m); a=T[l].eu[e]; b=T[l].ev[e]; } else { a=r.below(n); b=r.below(n); } if(a==b||(a<W&&b<W)) continue; if(!tryMove(A,R,a,b)) continue; }
      else if(mv<32){ int l=r.below(2); Tri&t=T[l]; int v=r.below(n); int nb[4],q=0; for(int x=0;x<n&&q<4;x++) if(t.apex[v][x]>=0) nb[q++]=x; if(q!=3) continue; int a=nb[0],b=t.apex[v][a],c=nb[0]^nb[1]^nb[2]^a^b;
        int e=r.below(t.m); int p=t.eu[e],w=t.ev[e]; if(r.below(2)) swap(p,w); if(p==v||w==v) continue; int z=t.apex[p][w]; if(z==v) continue;
        for(int x:{p,w,z}) if(x!=a&&x!=b&&x!=c) A.push_back({v,x}); for(int x:{a,b,c}) if(x!=p&&x!=w&&x!=z) R.push_back({v,x}); if(A.empty()) continue;
        if(!tryMove(A,R,-1,-1)) continue; for(int x:{a,b,c}) t.apex[v][x]=t.apex[x][v]=-1; if(t.apex[a][b]==v) t.addtri(a,b,c); else t.addtri(b,a,c); t.addtri(p,w,v); t.addtri(w,z,v); t.addtri(z,p,v); t.edges(); }
      else if(mv<36){ int l=r.below(2); Tri&t=T[l]; int u=r.below(n),v=r.below(n); if(u==v) continue; auto P=[&](int x){return x==u?v:(x==v?u:x);};
        for(int x=0;x<n;x++){ if(x==u||x==v) continue; bool hu=t.apex[u][x]>=0,hv=t.apex[v][x]>=0; if(hu&&!hv){ A.push_back({v,x}); R.push_back({u,x}); } else if(hv&&!hu){ A.push_back({u,x}); R.push_back({v,x}); } }
        if(A.empty()) continue; if(!tryMove(A,R,-1,-1)) continue; static Tri S; S=t; t.clear(n); for(int a=0;a<n;a++) for(int b=0;b<n;b++) if(S.apex[a][b]>=0) t.apex[P(a)][P(b)]=P(S.apex[a][b]); t.edges(); }
      else { int l=r.below(2); Tri&t=T[l]; int e=r.below(t.m); int a=t.eu[e],b=t.ev[e],c=t.apex[a][b],d=t.apex[b][a]; if(c==d||t.has(c,d)) continue; A.push_back({c,d}); R.push_back({a,b}); if(!tryMove(A,R,-1,-1)) continue; t.flip(e,a,b,c,d); }
      int p=pen(); double E=log(np+1.0)+lam*p; if(E<runbest){ runbest=E; rb={np,p}; }
      if(np==0&&p==0){ found++; FILE*g=fopen(out.c_str(),"a"); int m=0; for(int i=0;i<n;i++) m+=__builtin_popcountll(adj[i]); fprintf(g,"%d %d",n,m/2); for(int l=0;l<2;l++){ fprintf(g," |"); for(int a=0;a<n;a++) for(int b=a+1;b<n;b++) if(T[l].has(a,b)&&eff(a,b)&&(l==0||!T[0].has(a,b))) fprintf(g," %d-%d",a,b); } fprintf(g,"\n"); fclose(g); printf("FOUND n %d w %d edges %d after %.0f s\n",n,W,m/2,el()); fflush(stdout); break; } }
    bests.push_back(rb); if(found>=3) break; }
  nn=0; recstore(ALL,0,0,0,0,0); if(nn!=np) printf("MISMATCH %d %d\n",np,nn);
  sort(bests.begin(),bests.end(),[&](pair<int,int>a,pair<int,int>b){return log(a.first+1.0)+lam*a.second<log(b.first+1.0)+lam*b.second;}); printf("n %d w %d D %d found %d runs %d kevals %lld best (colourings,penalty):",n,W,D,found,runs,evals/1000); for(size_t i=0;i<bests.size()&&i<8;i++) printf(" (%d,%d)",bests[i].first,bests[i].second); printf("\n"); }
