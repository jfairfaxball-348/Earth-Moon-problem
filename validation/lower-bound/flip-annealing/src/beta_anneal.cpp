// beta_anneal: how close is a fixed graph G to being biplanar?
//
// State: two labelled simple triangulations T0,T1 of the sphere on n vertices.
// Move:  flip one edge of one triangulation (O(1)).
// Energy: number of edges of G in neither triangulation (>= beta(G)).
// Energy 0 is an explicit split of G into two planar graphs.
//
// usage: beta_anneal graph.txt seconds seed Thi Tlo perRunSeconds [layout_out] [stop_at]
//   restarts every perRunSeconds; temperature falls geometrically from Thi to Tlo in each run.
//   Settings used in this folder: Thi 0.8, Tlo 0.12, perRunSeconds 1.5-6. Output: one JSON line on stdout.
//   layout_out: first line 'n uncovered', then 'layer u v' for the edges of both triangulations.
// graph.txt: first line n m, then m lines u v.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <chrono>
#include <algorithm>
using namespace std;

struct Rng { uint64_t s; Rng(uint64_t x):s(x*0x9E3779B97F4A7C15ULL^0xD1B54A32D192ED03ULL){ if(!s) s=1; for(int i=0;i<8;i++) next(); }
  inline uint64_t next(){ s^=s<<13; s^=s>>7; s^=s<<17; return s; }
  inline uint32_t below(uint32_t n){ return (uint32_t)(((next()>>32)*(uint64_t)n)>>32); }
  inline double unit(){ return (next()>>11)*(1.0/9007199254740992.0);} };

static const int MAXN=128;
struct Tri { // simple triangulation
  int n; int16_t apex[MAXN][MAXN]; // apex[a][b]=c : triangle a->b->c on the left ; -1 none
  int eu[3*MAXN], ev[3*MAXN], m;
  void clear(int n_){ n=n_; for(int i=0;i<n;i++) for(int j=0;j<n;j++) apex[i][j]=-1; m=0; }
  void addtri(int a,int b,int c){ apex[a][b]=c; apex[b][c]=a; apex[c][a]=b; }
  void build(int n_, Rng&r){ // double wheel on a random permutation, then random flips by caller
    clear(n_); vector<int> p(n); for(int i=0;i<n;i++) p[i]=i; for(int i=n-1;i>0;i--) swap(p[i],p[r.below(i+1)]);
    int N=p[0],S=p[1],k=n-2; for(int i=0;i<k;i++){ int a=p[2+i], b=p[2+(i+1)%k]; addtri(N,a,b); addtri(S,b,a);}
    rebuild_edges(); }
  void rebuild_edges(){ m=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(apex[i][j]>=0){ eu[m]=i; ev[m]=j; m++; } }
  inline bool has(int a,int b) const { return apex[a][b]>=0; }
  inline void flip(int e,int a,int b,int c,int d){ // a->b left apex c, b->a left apex d
    apex[a][b]=apex[b][a]=-1;
    apex[a][d]=c; apex[d][c]=a; apex[c][a]=d;
    apex[b][c]=d; apex[c][d]=b; apex[d][b]=c;
    eu[e]=c; ev[e]=d; }
};

int main(int argc,char**argv){
  if(argc<4){ fprintf(stderr,"usage\n"); return 1; }
  FILE*f=fopen(argv[1],"r"); int n,mg; if(!f||fscanf(f,"%d %d",&n,&mg)!=2) return 1;
  static uint8_t G[MAXN][MAXN]; memset(G,0,sizeof G);
  for(int i=0;i<mg;i++){ int u,v; if(fscanf(f,"%d %d",&u,&v)!=2) return 1; G[u][v]=G[v][u]=1; } fclose(f);
  double secs=atof(argv[2]); uint64_t seed=strtoull(argv[3],0,10);
  double Thi=argc>4?atof(argv[4]):1.0, Tlo=argc>5?atof(argv[5]):0.12; double perRun=argc>6?atof(argv[6]):3.0; const char*out=argc>7?argv[7]:0;
  int target = argc>8?atoi(argv[8]):0;
  Rng r(seed); static Tri T[2]; static uint8_t cnt[MAXN][MAXN];
  auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  int best=1<<30; long long steps=0; int runs=0; vector<int> hist(200,0);
  while(el()<secs){
    runs++; for(int l=0;l<2;l++){ T[l].build(n,r); for(int i=0;i<50*n;i++){ int e=r.below(T[l].m); int a=T[l].eu[e],b=T[l].ev[e],c=T[l].apex[a][b],d=T[l].apex[b][a]; if(c==d||T[l].has(c,d)) continue; T[l].flip(e,a,b,c,d);} }
    memset(cnt,0,sizeof cnt); for(int l=0;l<2;l++) for(int e=0;e<T[l].m;e++){ int a=T[l].eu[e],b=T[l].ev[e]; cnt[a][b]++; cnt[b][a]++; }
    int E=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(G[i][j]&&!cnt[i][j]) E++;
    int runbest=E; double rs=el(); double Tcur=Thi; uint64_t thr[8]; auto setT=[&](double t){ Tcur=t; for(int k=0;k<8;k++) thr[k]=(uint64_t)(exp(-k/t)*18446744073709549568.0); }; setT(Thi);
    long long it=0;
    while(true){
      if((it&0xFFFF)==0){ double x=(el()-rs)/perRun; if(x>=1) break; setT(Thi*pow(Tlo/Thi,x)); if(el()>secs) break; }
      it++;
      uint64_t rnd=r.next(); int l=rnd&1; Tri&t=T[l]; int e=(uint32_t)(((rnd>>32)*(uint64_t)t.m)>>32);
      int a=t.eu[e],b=t.ev[e]; int c=t.apex[a][b],d=t.apex[b][a]; if(t.has(c,d)) continue;
      int dE=(G[a][b]&&cnt[a][b]==1) - (G[c][d]&&cnt[c][d]==0);
      if(dE>0 && r.next()>thr[dE]) continue;
      t.flip(e,a,b,c,d); cnt[a][b]--; cnt[b][a]--; cnt[c][d]++; cnt[d][c]++; E+=dE;
      if(E<runbest){ runbest=E; if(E<best){ best=E; if(out){ FILE*g=fopen(out,"w"); fprintf(g,"%d %d\n",n,best); for(int L=0;L<2;L++){ for(int q=0;q<T[L].m;q++) fprintf(g,"%d %d %d\n",L,T[L].eu[q],T[L].ev[q]); } fclose(g);}
            if(best<=target) goto done; } }
    }
    steps+=it; if(runbest<200) hist[runbest]++;
  }
done:
  printf("{\"n\":%d,\"m\":%d,\"slack\":%d,\"best_uncovered\":%d,\"runs\":%d,\"Msteps\":%.1f,\"hist\":{",n,mg,6*n-12-mg,best,runs,steps/1e6);
  bool first=true; for(int i=0;i<200;i++) if(hist[i]){ printf("%s\"%d\":%d",first?"":",",i,hist[i]); first=false; } printf("}}\n");
}
