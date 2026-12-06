// Exhaustive fifth-transfer screen with bounded completion of literal cuts.
#include <array>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;
using Mask=array<U,4>;
constexpr int N=193;
static void setb(Mask& a,int i){a[i>>6]|=U(1)<<(i&63);}
static bool hasa(const Mask&a,int i){return a[i>>6]>>(i&63)&1;}
static bool empty(const Mask&a){return !(a[0]|a[1]|a[2]|a[3]);}
static bool disjoint(const Mask&a,const Mask&b){return !((a[0]&b[0])|(a[1]&b[1])|(a[2]&b[2])|(a[3]&b[3]));}
static U key(const int*l,int k){U x=0;for(int j=0;j<k;++j)x=(x<<8)|U(l[j]+1);return x;}
static Mask both(const Mask&a,const Mask&b){return {a[0]&b[0],a[1]&b[1],a[2]&b[2],a[3]&b[3]};}
struct Index {
 vector<Mask> single[N];
 vector<Mask> pairs[N][N];
 unordered_map<U,vector<Mask>> more;
 // Visit each active literal obstruction whose incoming part is contained
 // in I and whose retained edges have not yet been transferred out.
 template<class F> bool visit(const Mask&T,const int*I,int n,F f) const {
  for(int a=0;a<n;++a)for(const Mask&x:single[I[a]])if(disjoint(T,x)&&f(x))return true;
  for(int a=0;a<n;++a)for(int b=a+1;b<n;++b)for(const Mask&x:pairs[I[a]][I[b]])if(disjoint(T,x)&&f(x))return true;
  if(n<3||more.empty())return false;
  for(int mask=0;mask<(1<<n);++mask){
    if(__builtin_popcount(unsigned(mask))<3)continue;
    int A[7],s=0;
    for(int i=0;i<n;++i)if(mask>>i&1)A[s++]=I[i];
    auto hit=more.find(key(A,s));
    if(hit!=more.end())for(const Mask&x:hit->second)if(disjoint(T,x)&&f(x))return true;
  }
  return false;
 }
};

static int card(const Mask& k){return __builtin_popcountll(k[0])+__builtin_popcountll(k[1])+__builtin_popcountll(k[2])+__builtin_popcountll(k[3]);}
static int first(const Mask& a){
 for(int j=0;j<4;++j)if(a[j])return j*64+__builtin_ctzll(a[j]);
 return -1;
}
static void unset(Mask&a,int u){a[u>>6]&=~(U(1)<<(u&63));}
static Index D[2];
static int own[N];
static U leaves=0,nodes=0,out=0;
static void complete(Mask T, Mask available,int left){
 ++nodes;
 if(left<0||card(available)<left)return;
 int I[2][7],n[2]={0,0};
 Mask a=T;
 for(int e=first(a);e>=0;e=first(a)){unset(a,e);int j=1-own[e];I[j][n[j]++]=e;}
 Mask best{};int size=N+1;
 auto required=[&](const Mask&W){
  Mask Z=both(W,available);int s=card(Z);
  if(s<size){best=Z;size=s;}
  return s==0||(!left)||s==1;
 };
 D[0].visit(T,I[0],n[0],required);
 if(size>1)D[1].visit(T,I[1],n[1],required);
 if(!left){
  ++leaves;if(size!=N+1)return;
  ++out;
  for(int e=first(T);e>=0;e=first(T)){cout<<e;unset(T,e);cout<<(empty(T)?'\n':' ');}
  return;
 }
 if(size==0)return;
 // An obstruction persists unless we pick at least one of its retained
 // edges. Branch by the least chosen such edge; retain other slots.
 Mask choose=(size==N+1)?available:best;
 for(int e=first(choose);e>=0;e=first(choose)){
  unset(choose,e);unset(available,e);Mask S=T;setb(S,e);
  complete(S,available,left-1);
 }
}
static U comb(int n,int k){U a=1;for(int i=1;i<=k;++i)a=a*(n-k+i)/i;return a;}
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n,k;if(!(cin>>n>>k)||n!=N||k<4||k>7)return 2;
 for(int &x:own)if(!(cin>>x)||x<0||x>1)return 2;
 int C[2];if(!(cin>>C[0]>>C[1])||C[0]<0||C[1]<0)return 2;
 for(int j=0;j<2;++j)for(int i=0;i<C[j];++i){
  int w;if(!(cin>>w)||w<1||w>n)return 2;
  Mask b{};vector<int> in;int old=-1;
  for(int t=0;t<w;++t){
   int e;if(!(cin>>e)||e<=old||e>=n)return 2;
   old=e;
   if(own[e]==j)setb(b,e);else in.push_back(e);
  }
  if(in.empty())return 2;
  if(in.size()==1)D[j].single[in.front()].push_back(b);
  else if(in.size()==2)D[j].pairs[in[0]][in[1]].push_back(b);
  else if(in.size()<=7)D[j].more[key(in.data(),int(in.size()))].push_back(b);
 }
 Mask avail{};for(int e=0;e<n;++e)setb(avail,e);
 U declared=0;
 for(int c=0;c<n;++c){
  unset(avail,c);
  if(n-1-c<k-3)break;
  if(c<2)continue;
  for(int a=0;a<c-1;++a)for(int b=a+1;b<c;++b){
   Mask P{};setb(P,a);setb(P,b);setb(P,c);
   declared+=comb(n-1-c,k-3);
   complete(P,avail,k-3);
  }
 }
 if(declared!=comb(n,k))return 3;
 cerr<<declared<<" enumerated; "<<out<<" unrefuted; "<<nodes<<" cover states; "<<leaves<<" leaves\n";
 return 0;
}
