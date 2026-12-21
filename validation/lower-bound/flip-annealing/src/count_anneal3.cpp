// count_anneal: anneal over biplanar graphs U = T0 u T1 (two labelled triangulations, edge flips)
// to minimise the exact number P_k(U) of partitions of V into at most k independent sets
// (= number of k-colourings up to renaming colours). P_k = 0 <=> chi(U) > k.
//
// usage: count_anneal3 n k seconds seed Thi Tlo perRunSeconds outprefix J [stopAt] [W]
//   J extra edges outside the two triangulations (J=1 searches for milestone M1); W caps the clique number (omit for none).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <chrono>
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
int main(int argc,char**argv){
  if(argc<10){ fprintf(stderr,"usage: n k secs seed Thi Tlo per pre J [stop]\n"); return 1; }
  int n=atoi(argv[1]),k=atoi(argv[2]); double secs=atof(argv[3]); u64 seed=strtoull(argv[4],0,10); double Thi=atof(argv[5]),Tlo=atof(argv[6]),per=atof(argv[7]); string pre=argv[8]; int J=atoi(argv[9]); u64 stopAt=argc>10?strtoull(argv[10],0,10):0; int W=argc>11?atoi(argv[11]):99;
  Rng r(seed); static Tri T[2]; static int8_t cnt[MAXN][MAXN]; u64 adj[MAXN]; Counter C; int xa[8],xb[8];
  auto t0=chrono::steady_clock::now(); auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
  u64 best=~0ULL; int runs=0; long long evals=0; vector<u64> bests; const u64 cap=3000000;
  auto inc=[&](int a,int b){ if(cnt[a][b]==0){ adj[a]|=1ULL<<b; adj[b]|=1ULL<<a; } cnt[a][b]++; cnt[b][a]=cnt[a][b]; };
  auto dec=[&](int a,int b){ cnt[a][b]--; cnt[b][a]=cnt[a][b]; if(cnt[a][b]==0){ adj[a]&=~(1ULL<<b); adj[b]&=~(1ULL<<a); } };
  while(el()<secs){ runs++;
    for(int l=0;l<2;l++){ T[l].build(n,r); for(int i=0;i<30*n;i++){ int e=r.below(T[l].m); int a=T[l].eu[e],b=T[l].ev[e],c=T[l].apex[a][b],d=T[l].apex[b][a]; if(c==d||T[l].has(c,d)) continue; T[l].flip(e,a,b,c,d);} }
    memset(cnt,0,sizeof cnt); for(int i=0;i<n;i++) adj[i]=0; for(int l=0;l<2;l++) for(int e=0;e<T[l].m;e++) inc(T[l].eu[e],T[l].ev[e]);
    for(int j=0;j<J;j++){ do{ xa[j]=r.below(n); xb[j]=r.below(n);}while(xa[j]==xb[j]); inc(xa[j],xb[j]); }
    u64 cur=C.count(n,k,adj,cap); u64 rb=cur; double rs=el(); double Tc=Thi; long long it=0;
    auto cliqueBad=[&](int c,int d)->bool{ return W<99 && hasClique(adj,adj[c]&adj[d],W-1); };
    auto accept=[&](bool removes)->bool{ evals++; double lim=(double)(cur+1)*exp(-Tc*log(r.unit()+1e-300))-1; u64 L=lim>cap?cap:(u64)lim; if(!removes) L=max(L,cur); u64 nw=C.count(n,k,adj,L); if(nw>L && cur<cap) return false; cur=nw; return true; };
    while(true){ if((it&63)==0){ double x=(el()-rs)/per; if(x>=1||el()>secs) break; Tc=Thi*pow(Tlo/Thi,x); } it++;
      u32 mv=r.below(100);
      if(J && mv<6){ int j=r.below(J); int a=xa[j],b=xb[j],c,d; if(r.below(2)){ c=a; d=r.below(n); } else { c=r.below(n); d=r.below(n);} if(c==d||(c==a&&d==b)) continue; dec(a,b); inc(c,d); if(!cliqueBad(c,d)&&accept(true)){ xa[j]=c; xb[j]=d; } else { dec(c,d); inc(a,b); continue; } }
      else if(mv<16){ // relocate a degree-3 vertex of one layer
        int l=r.below(2); Tri&t=T[l]; int v=r.below(n); int nb[4],q=0; for(int x=0;x<n&&q<4;x++) if(t.apex[v][x]>=0) nb[q++]=x; if(q!=3) continue; int a=nb[0],b=t.apex[v][a],c=nb[0]^nb[1]^nb[2]^a^b; // faces v->a->b
        if(b!=nb[1]&&b!=nb[2]) continue; int e=r.below(t.m); int p=t.eu[e],w=t.ev[e]; if(r.below(2)) swap(p,w); if(p==v||w==v) continue; int z=t.apex[p][w]; if(z==v) continue; 
        // orientation: triangle v->a->b on left means a->b has left apex v
        dec(v,a);dec(v,b);dec(v,c); inc(v,p);inc(v,w);inc(v,z);
        if(!cliqueBad(v,p)&&!cliqueBad(v,w)&&!cliqueBad(v,z)&&accept(true)){ // apply: remove v, face a,b,c
          for(int x:{a,b,c}){ t.apex[v][x]=t.apex[x][v]=-1; } 
          if(t.apex[a][b]==v){ t.addtri(a,b,c);} else { t.addtri(b,a,c);} 
          // recompute target apex (face may have changed only if it was around v; excluded)
          t.addtri(p,w,v); t.addtri(w,z,v); t.addtri(z,p,v); t.edges(); }
        else { dec(v,p);dec(v,w);dec(v,z); inc(v,a);inc(v,b);inc(v,c); continue; } }
      else if(mv<19){ // swap two labels in one layer
        int l=r.below(2); Tri&t=T[l]; int u=r.below(n),v=r.below(n); if(u==v) continue; static Tri S; S=t; auto P=[&](int x){return x==u?v:(x==v?u:x);};
        for(int e=0;e<t.m;e++) if(t.eu[e]==u||t.eu[e]==v||t.ev[e]==u||t.ev[e]==v) dec(t.eu[e],t.ev[e]);
        for(int e=0;e<t.m;e++) if(t.eu[e]==u||t.eu[e]==v||t.ev[e]==u||t.ev[e]==v) inc(P(t.eu[e]),P(t.ev[e]));
        bool bad=false; if(W<99) for(int e=0;e<t.m&&!bad;e++) if(t.eu[e]==u||t.eu[e]==v||t.ev[e]==u||t.ev[e]==v) bad=cliqueBad(P(t.eu[e]),P(t.ev[e])); if(!bad&&accept(true)){ Tri&s=S; t.clear(n); for(int a=0;a<n;a++) for(int b=0;b<n;b++) if(s.apex[a][b]>=0) t.apex[P(a)][P(b)]=P(s.apex[a][b]); t.edges(); }
        else { for(int e=0;e<t.m;e++) if(t.eu[e]==u||t.eu[e]==v||t.ev[e]==u||t.ev[e]==v) dec(P(t.eu[e]),P(t.ev[e])); for(int e=0;e<t.m;e++) if(t.eu[e]==u||t.eu[e]==v||t.ev[e]==u||t.ev[e]==v) inc(t.eu[e],t.ev[e]); continue; } }
      else { int l=r.next()>>63; Tri&t=T[l]; int e=r.below(t.m); int a=t.eu[e],b=t.ev[e],c=t.apex[a][b],d=t.apex[b][a]; if(t.has(c,d)) continue;
        bool rem=cnt[a][b]==1, add=cnt[c][d]==0; dec(a,b); inc(c,d); if((rem||add) && ((add&&cliqueBad(c,d)) || !accept(rem))){ dec(c,d); inc(a,b); continue; } t.flip(e,a,b,c,d); }
      if(cur<rb){ rb=cur; if(cur<best){ best=cur; string fn=pre+".txt"; FILE*g=fopen(fn.c_str(),"w"); int m=0; for(int i=0;i<n;i++) m+=__builtin_popcountll(adj[i]); fprintf(g,"%d %d %llu\n",n,m/2,(unsigned long long)best); for(int L=0;L<2;L++) for(int q=0;q<T[L].m;q++) fprintf(g,"%d %d %d\n",L,T[L].eu[q],T[L].ev[q]); for(int j=0;j<J;j++) fprintf(g,"2 %d %d\n",xa[j],xb[j]); fclose(g); if(best<=stopAt) goto done; } }
    }
    bests.push_back(rb);
  }
done:
  sort(bests.begin(),bests.end());
  printf("{\"n\":%d,\"k\":%d,\"J\":%d,\"best\":%llu,\"runs\":%d,\"evals\":%lld,\"run_bests\":[",n,k,J,(unsigned long long)best,runs,evals); for(size_t i=0;i<bests.size()&&i<12;i++) printf("%s%llu",i?",":"",(unsigned long long)bests[i]); printf("]}\n");
}
