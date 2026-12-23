// frac_anneal: count_anneal3 with a hard fractional constraint, for the hard control.
// Anneal over biplanar graphs U = T0 u T1 (two labelled triangulations; edge flips, degree-3
// relocations, label swaps) to minimise the number P_k(U) of partitions of V into at most k
// independent sets, keeping chi_f(U) <= F at every accepted step. chi_f is the value of the LP
// max sum w_v subject to w(I) <= 1 for every maximal independent set I, solved in floating point
// by a small simplex (Bland's rule); the final graph is rechecked exactly in Python.
// P_k = 0 then means chi(U) > k while chi_f(U) <= F: for k = F = 8 that is the hard control.
// A union of two triangulations can be fractionally heavier than the graph inside it that forces
// the colours, so a further move masks or unmasks a layer edge: U is the union minus the masked
// edges, and the output lists only the unmasked edges of each layer.
//
// usage: frac_anneal n k F seconds seed Thi Tlo perRunSeconds outprefix [W] [maskPercent] [cap] [apices] [mode] [runs]
//   W caps the clique number (99 for none); maskPercent is the share of mask moves (default 0);
//   counts above cap (default 3000000) are treated as equal.
//   apices=2 keeps vertices n-1 and n-2 adjacent to every other vertex of U: each run starts with
//   vertex n-1 joined to all others in layer 0 and n-2 in layer 1, and a move that breaks this is
//   rejected. Then U = K2 v R, and T_k(U) is the number of partitions of R into k-2 independent sets.
//   mode measures success rates (default 0: stop at the first zero, clock time). In modes 1 and 2 a
//   restart ends at its first zero, the zero is saved to outprefix-<restart>.txt and the search goes on
//   to the next restart, up to runs restarts in all; time is processor time. Mode 1 runs the chi_f test
//   at every move that adds an edge, as mode 0 does. Mode 2 runs it only when the new count is 0. For
//   F = k both make the same decisions: a graph with a k-colouring has chi_f <= k. F >= 99 skips the test.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <chrono>
#include <ctime>
#include <algorithm>
#include <string>
using namespace std;
typedef uint64_t u64; typedef uint32_t u32;
struct Rng { u64 s; Rng(u64 x):s(x*0x9E3779B97F4A7C15ULL^0xD1B54A32D192ED03ULL){ if(!s) s=1; for(int i=0;i<8;i++) next(); }
  inline u64 next(){ s^=s<<13; s^=s>>7; s^=s<<17; return s; }
  inline u32 below(u32 n){ return (u32)(((next()>>32)*(u64)n)>>32); }
  inline double unit(){ return (next()>>11)*(1.0/9007199254740992.0);} };
static const int MAXN=64;
struct Tri { int n; int8_t apex[MAXN][MAXN]; int eu[3*MAXN], ev[3*MAXN], m;
  void clear(int n_){ n=n_; memset(apex,-1,sizeof apex); m=0; }
  void addtri(int a,int b,int c){ apex[a][b]=c; apex[b][c]=a; apex[c][a]=b; }
  void build(int n_, Rng&r){ clear(n_); vector<int> p(n); for(int i=0;i<n;i++) p[i]=i; for(int i=n-1;i>0;i--) swap(p[i],p[r.below(i+1)]);
    int N=p[0],S=p[1],k=n-2; for(int i=0;i<k;i++){ int a=p[2+i], b=p[2+(i+1)%k]; addtri(N,a,b); addtri(S,b,a);} edges(); }
  void edges(){ m=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(apex[i][j]>=0){ eu[m]=i; ev[m]=j; m++; } }
  inline bool has(int a,int b) const { return apex[a][b]>=0; }
  inline void flip(int e,int a,int b,int c,int d){ apex[a][b]=apex[b][a]=-1; apex[a][d]=c; apex[d][c]=a; apex[c][a]=d; apex[b][c]=d; apex[c][d]=b; apex[d][b]=c; eu[e]=c; ev[e]=d; } };

struct Counter { int n,k; const u64*adj; u64 limit; u64 cnt; u64 nodes; u64 cls[64];
  // returns false if limit exceeded
  bool rec(u64 unc,int open){
    nodes++;
    if(!unc){ cnt++; return cnt<=limit; }
    // bit-sliced number of available open classes per uncoloured vertex
    u64 c0=0,c1=0,c2=0,c3=0; for(int j=0;j<open;j++){ u64 x=~cls[j]&unc; u64 t=c0&x; c0^=x; u64 t2=c1&t; c1^=t; u64 t3=c2&t2; c2^=t2; c3|=t3; }
    u64 zero=unc&~(c0|c1|c2|c3);
    if(open==k){ if(zero) return true; }
    u64 pick; int v;
    if(zero){ // needs a new class (open<k here)
      v=__builtin_ctzll(zero); u64 save=cls[open]; cls[open]=adj[v]; bool ok=rec(unc&~(1ULL<<v),open+1); cls[open]=save; return ok; }
    u64 one=unc&c0&~(c1|c2|c3);
    if(one) pick=one; else { u64 two=unc&~c0&c1&~(c2|c3); if(two) pick=two; else { u64 three=unc&c0&c1&~(c2|c3); if(three) pick=three; else { u64 four=unc&~c0&~c1&c2&~c3; pick=four?four:unc; } } }
    // choose highest degree within uncoloured among a few
    v=__builtin_ctzll(pick); if(pick&(pick-1)){ int bd=-1; u64 q=pick; while(q){ int x=__builtin_ctzll(q); q&=q-1; int d=__builtin_popcountll(adj[x]&unc); if(d>bd){ bd=d; v=x; } } }
    u64 rest=unc&~(1ULL<<v);
    for(int j=0;j<open;j++) if(!(cls[j]>>v&1)){ u64 s=cls[j]; cls[j]=s|adj[v]; bool ok=rec(rest,open); cls[j]=s; if(!ok) return false; }
    if(open<k){ u64 s=cls[open]; cls[open]=adj[v]; bool ok=rec(rest,open+1); cls[open]=s; if(!ok) return false; }
    return true; }
  u64 count(int n_,int k_,const u64*a,u64 lim){ n=n_;k=k_;adj=a;limit=lim;cnt=0;nodes=0;
    // greedy clique start
    u64 all=(n==64)?~0ULL:((1ULL<<n)-1); int bs=0; u64 bc=0;
    for(int s=0;s<n;s++){ u64 cand=adj[s],c=1ULL<<s; int sz=1; while(cand){ int bv=-1,bd=-1; u64 q=cand; while(q){ int x=__builtin_ctzll(q); q&=q-1; int d=__builtin_popcountll(adj[x]&cand); if(d>bd){bd=d;bv=x;} } c|=1ULL<<bv; sz++; cand&=adj[bv]; } if(sz>bs){bs=sz;bc=c;} }
    if(bs>k) return 0; int o=0; u64 q=bc; while(q){ int x=__builtin_ctzll(q); q&=q-1; cls[o++]=adj[x]; }
    rec(all&~bc,o); return cnt; } };


static bool hasClique(const u64*adj,u64 cand,int need){ if(need<=0) return true; if(__builtin_popcountll(cand)<need) return false; if(need==1) return true; while(__builtin_popcountll(cand)>=need){ int v=__builtin_ctzll(cand); cand&=cand-1; if(hasClique(adj,cand&adj[v],need-1)) return true; } return false; }

// ---- fractional chromatic number test: is chi_f(U) <= F? ----
struct Frac { int n; vector<u64> sets; vector<double> T; long long calls=0, overflow=0;
  void bk(const u64*nadj,u64 R,u64 P,u64 X,size_t cap){
    if(!P&&!X){ sets.push_back(R); return; } if(sets.size()>cap) return;
    u64 PX=P|X; int bu=__builtin_ctzll(PX), bc=-1; for(u64 q=PX;q;q&=q-1){ int u=__builtin_ctzll(q); int c=__builtin_popcountll(P&nadj[u]); if(c>bc){bc=c;bu=u;} }
    for(u64 q=P&~nadj[bu];q;q&=q-1){ int v=__builtin_ctzll(q); u64 b=1ULL<<v; bk(nadj,R|b,P&nadj[v],X&nadj[v],cap); P&=~b; X|=b; } }
  // returns true if the fractional clique number (= chi_f) is at most F
  bool ok(int n_,const u64*adj,double F){ calls++; n=n_; u64 all=(n==64)?~0ULL:((1ULL<<n)-1); u64 nadj[MAXN];
    for(int v=0;v<n;v++) nadj[v]=all&~adj[v]&~(1ULL<<v);
    sets.clear(); const size_t cap=200000; bk(nadj,0,all,0,cap); if(sets.size()>cap){ overflow++; return false; }
    int m=sets.size(), W=n+1; T.assign((size_t)(m+1)*W,0.0);
    for(int i=0;i<m;i++){ for(int j=0;j<n;j++) if(sets[i]>>j&1) T[(size_t)i*W+j]=1.0; T[(size_t)i*W+n]=1.0; }
    for(int j=0;j<n;j++) T[(size_t)m*W+j]=-1.0;
    vector<int> rowL(m), colL(n); for(int i=0;i<m;i++) rowL[i]=n+i; for(int j=0;j<n;j++) colL[j]=j;
    const double eps=1e-9;
    for(int iter=0;iter<100000;iter++){
      if(T[(size_t)m*W+n]>F+1e-7) return false;
      int s=-1; for(int j=0;j<n;j++) if(T[(size_t)m*W+j]<-eps && (s<0||colL[j]<colL[s])) s=j;
      if(s<0) return T[(size_t)m*W+n]<=F+1e-7;
      int r=-1; double br=0; for(int i=0;i<m;i++){ double a=T[(size_t)i*W+s]; if(a>eps){ double q=T[(size_t)i*W+n]/a; if(r<0||q<br-1e-12||(q<br+1e-12&&rowL[i]<rowL[r])){ r=i; br=q; } } }
      if(r<0) return false; // unbounded: cannot happen, every vertex lies in a maximal independent set
      double p=T[(size_t)r*W+s]; double*R=&T[(size_t)r*W];
      for(int i=0;i<=m;i++){ if(i==r) continue; double*Ri=&T[(size_t)i*W]; double f=Ri[s]; if(f==0) continue; f/=p; for(int j=0;j<=n;j++) if(j!=s) Ri[j]-=f*R[j]; Ri[s]=-f; }
      for(int j=0;j<=n;j++) if(j!=s) R[j]/=p; R[s]=1.0/p; swap(rowL[r],colL[s]); }
    return false; } };
int main(int argc,char**argv){
  if(argc<10){ fprintf(stderr,"usage: n k F seconds seed Thi Tlo per prefix [W]\n"); return 1; }
  int n=atoi(argv[1]),k=atoi(argv[2]); double F=atof(argv[3]),secs=atof(argv[4]); u64 seed=strtoull(argv[5],0,10); double Thi=atof(argv[6]),Tlo=atof(argv[7]),per=atof(argv[8]); string pre=argv[9]; int W=argc>10?atoi(argv[10]):99;
  int MP=argc>11?atoi(argv[11]):0; const u64 cap=argc>12?strtoull(argv[12],0,10):3000000ULL; int AP=argc>13?atoi(argv[13]):0;
  const int mode=argc>14?atoi(argv[14]):0, maxRuns=argc>15?atoi(argv[15]):1<<30; const bool noTest=mode&&F>=99; string outcomes;
  const u64 ALL=n==64?~0ULL:(1ULL<<n)-1; long long apexRejects=0;
  Rng r(seed); static Tri T[2]; static int8_t cnt[MAXN][MAXN]; static bool mk[MAXN][MAXN]; u64 adj[MAXN]; Counter C; Frac FR;
  auto t0=chrono::steady_clock::now(); auto el=[&]{ if(mode){ timespec t; clock_gettime(CLOCK_PROCESS_CPUTIME_ID,&t); return t.tv_sec+1e-9*t.tv_nsec; } return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  u64 best=~0ULL; int runs=0; long long evals=0, fracRejects=0; vector<u64> bests;
  auto inc=[&](int a,int b){ if(cnt[a][b]==0&&!mk[a][b]){ adj[a]|=1ULL<<b; adj[b]|=1ULL<<a; } cnt[a][b]++; cnt[b][a]=cnt[a][b]; };
  auto dec=[&](int a,int b){ cnt[a][b]--; cnt[b][a]=cnt[a][b]; if(cnt[a][b]==0){ adj[a]&=~(1ULL<<b); adj[b]&=~(1ULL<<a); } };
  auto setmask=[&](int a,int b,bool on){ mk[a][b]=mk[b][a]=on; if(cnt[a][b]>0){ if(on){ adj[a]&=~(1ULL<<b); adj[b]&=~(1ULL<<a); } else { adj[a]|=1ULL<<b; adj[b]|=1ULL<<a; } } };
  auto save=[&](const string&fn){ FILE*g=fopen(fn.c_str(),"w"); int m=0; for(int i=0;i<n;i++) m+=__builtin_popcountll(adj[i]); fprintf(g,"%d %d %llu\n",n,m/2,(unsigned long long)best); for(int L=0;L<2;L++) for(int q=0;q<T[L].m;q++) if(!mk[T[L].eu[q]][T[L].ev[q]]) fprintf(g,"%d %d %d\n",L,T[L].eu[q],T[L].ev[q]); fclose(g); };
  while(el()<secs&&runs<maxRuns){ runs++;
    for(int l=0;l<2;l++){ int x=AP?n-1-l:-1;
      if(AP){ vector<int> p; for(int v=0;v<n;v++) if(v!=x) p.push_back(v); for(int i=(int)p.size()-1;i>0;i--) swap(p[i],p[r.below(i+1)]); int m=p.size(); T[l].clear(n);
        for(int i=0;i<m;i++) T[l].addtri(x,p[i],p[(i+1)%m]); for(int i=1;i<=m-2;i++) T[l].addtri(p[0],p[i+1],p[i]); T[l].edges(); }
      else T[l].build(n,r);
      for(int i=0;i<30*n;i++){ int e=r.below(T[l].m); int a=T[l].eu[e],b=T[l].ev[e],c=T[l].apex[a][b],d=T[l].apex[b][a]; if(a==x||b==x||c==d||T[l].has(c,d)) continue; T[l].flip(e,a,b,c,d);} }
    memset(cnt,0,sizeof cnt); memset(mk,0,sizeof mk); for(int i=0;i<n;i++) adj[i]=0; for(int l=0;l<2;l++) for(int e=0;e<T[l].m;e++) inc(T[l].eu[e],T[l].ev[e]);
    if(!noTest&&!FR.ok(n,adj,F)) { runs--; continue; }
    if(W<99){ bool big=false; for(int v=0;v<n&&!big;v++) big=hasClique(adj,adj[v],W); if(big){ runs--; continue; } }
    u64 cur=C.count(n,k,adj,cap); u64 rb=cur; double rs=el(); double Tc=Thi; long long it=0;
    auto cliqueBad=[&](int c,int d)->bool{ return W<99 && hasClique(adj,adj[c]&adj[d],W-1); };
    // adds: the move adds an edge to U, so chi_f may rise and must be rechecked
    auto accept=[&](bool removes,bool adds)->bool{ evals++; if(AP&&removes&&(((adj[n-1]|1ULL<<(n-1))!=ALL)||((adj[n-2]|1ULL<<(n-2))!=ALL))){ apexRejects++; return false; } double lim=(double)(cur+1)*exp(-Tc*log(r.unit()+1e-300))-1; u64 L=lim>cap?cap:(u64)lim; if(!removes) L=max(L,cur); u64 nw=C.count(n,k,adj,L); if(nw>L && cur<cap) return false; if(adds && !noTest && (mode!=2||nw==0) && !FR.ok(n,adj,F)){ fracRejects++; return false; } cur=nw; return true; };
    while(true){ if((it&63)==0){ double x=(el()-rs)/per; if(x>=1||el()>secs) break; Tc=Thi*pow(Tlo/Thi,x); } it++;
      u32 mv=r.below(100);
      if((int)mv>=100-MP){ // mask or unmask an edge of one layer
        int l=r.below(2); Tri&t=T[l]; int e=r.below(t.m); int a=t.eu[e],b=t.ev[e];
        if(mk[a][b]){ setmask(a,b,false); if(cliqueBad(a,b)||!accept(false,true)){ setmask(a,b,true); continue; } }
        else { setmask(a,b,true); if(!accept(true,false)){ setmask(a,b,false); continue; } } }
      else if(mv<10){ // relocate a degree-3 vertex of one layer
        int l=r.below(2); Tri&t=T[l]; int v=r.below(n); int nb[4],q=0; for(int x=0;x<n&&q<4;x++) if(t.apex[v][x]>=0) nb[q++]=x; if(q!=3) continue; int a=nb[0],b=t.apex[v][a],c=nb[0]^nb[1]^nb[2]^a^b;
        if(b!=nb[1]&&b!=nb[2]) continue; int e=r.below(t.m); int p=t.eu[e],w=t.ev[e]; if(r.below(2)) swap(p,w); if(p==v||w==v) continue; int z=t.apex[p][w]; if(z==v) continue;
        dec(v,a);dec(v,b);dec(v,c); inc(v,p);inc(v,w);inc(v,z);
        if(!cliqueBad(v,p)&&!cliqueBad(v,w)&&!cliqueBad(v,z)&&accept(true,true)){
          for(int x:{a,b,c}){ t.apex[v][x]=t.apex[x][v]=-1; }
          if(t.apex[a][b]==v){ t.addtri(a,b,c);} else { t.addtri(b,a,c);}
          t.addtri(p,w,v); t.addtri(w,z,v); t.addtri(z,p,v); t.edges(); }
        else { dec(v,p);dec(v,w);dec(v,z); inc(v,a);inc(v,b);inc(v,c); continue; } }
      else if(mv<13){ // swap two labels in one layer
        int l=r.below(2); Tri&t=T[l]; int u=r.below(n),v=r.below(n); if(u==v) continue; static Tri S; S=t; auto P=[&](int x){return x==u?v:(x==v?u:x);};
        for(int e=0;e<t.m;e++) if(t.eu[e]==u||t.eu[e]==v||t.ev[e]==u||t.ev[e]==v) dec(t.eu[e],t.ev[e]);
        for(int e=0;e<t.m;e++) if(t.eu[e]==u||t.eu[e]==v||t.ev[e]==u||t.ev[e]==v) inc(P(t.eu[e]),P(t.ev[e]));
        bool bad=false; if(W<99) for(int e=0;e<t.m&&!bad;e++) if(t.eu[e]==u||t.eu[e]==v||t.ev[e]==u||t.ev[e]==v) bad=cliqueBad(P(t.eu[e]),P(t.ev[e])); if(!bad&&accept(true,true)){ Tri&s=S; t.clear(n); for(int a=0;a<n;a++) for(int b=0;b<n;b++) if(s.apex[a][b]>=0) t.apex[P(a)][P(b)]=P(s.apex[a][b]); t.edges(); }
        else { for(int e=0;e<t.m;e++) if(t.eu[e]==u||t.eu[e]==v||t.ev[e]==u||t.ev[e]==v) dec(P(t.eu[e]),P(t.ev[e])); for(int e=0;e<t.m;e++) if(t.eu[e]==u||t.eu[e]==v||t.ev[e]==u||t.ev[e]==v) inc(t.eu[e],t.ev[e]); continue; } }
      else { int l=r.next()>>63; Tri&t=T[l]; int e=r.below(t.m); int a=t.eu[e],b=t.ev[e],c=t.apex[a][b],d=t.apex[b][a]; if(t.has(c,d)) continue;
        bool rem=cnt[a][b]==1&&!mk[a][b], add=cnt[c][d]==0&&!mk[c][d]; dec(a,b); inc(c,d); if((rem||add) && ((add&&cliqueBad(c,d)) || !accept(rem,add))){ dec(c,d); inc(a,b); continue; } t.flip(e,a,b,c,d); }
      if(cur<rb){ rb=cur; if(cur<best){ best=cur; save(pre+".txt"); if(best==0&&!mode) goto done; } if(cur==0&&mode){ save(pre+"-"+to_string(runs)+".txt"); break; } }
    }
    bests.push_back(rb); if(mode){ char b[64]; snprintf(b,sizeof b,"%s[%llu,%.1f]",outcomes.empty()?"":",",(unsigned long long)rb,el()-rs); outcomes+=b; }
  }
done:
  sort(bests.begin(),bests.end());
  printf("{\"n\":%d,\"k\":%d,\"F\":%g,\"W\":%d,\"mask_percent\":%d,\"apices\":%d,\"apex_rejects\":%lld,\"best\":%llu,\"runs\":%d,\"evals\":%lld,\"frac_calls\":%lld,\"frac_rejects\":%lld,\"set_overflows\":%lld,\"run_bests\":[",n,k,F,W,MP,AP,apexRejects,(unsigned long long)best,runs,evals,FR.calls,fracRejects,FR.overflow); for(size_t i=0;i<bests.size()&&i<12;i++) printf("%s%llu",i?",":"",(unsigned long long)bests[i]);
  if(mode) printf("],\"mode\":%d,\"seed\":%s,\"seconds\":%.0f,\"best_and_seconds_by_restart\":[%s",mode,argv[5],el(),outcomes.c_str());
  printf("]}\n");
}
