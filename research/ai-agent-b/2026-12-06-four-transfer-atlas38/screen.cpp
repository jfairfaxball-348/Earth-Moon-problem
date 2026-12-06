// Screen every four-transfer choice against explicit literal obstructions.
// Text input: n; n ownership bits; N0 N1; then N0+N1 rows k edge indices.
// Emit consecutive "a b c d" for every unrefuted choice on stdout.
#include <array>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
constexpr int Max=193;
using U=uint64_t;
using Mask=array<U,4>;
static void add(Mask &x,int i){x[i>>6]|=(U(1)<<(i&63));}
static bool contains(const Mask& x,int i){return ((x[i>>6]>>(i&63))&1);}
static bool disjoint(const Mask &a,const Mask &b){return !((a[0]&b[0])|(a[1]&b[1])|(a[2]&b[2])|(a[3]&b[3]));}
static unsigned key(const int *x,int sz){unsigned h=0;for(int i=0;i<sz;++i)h=(h<<8)|unsigned(x[i]+1);return h;}
struct Index {
 vector<Mask> singleton[Max];
 vector<Mask> pair[Max][Max];
 unordered_map<unsigned,vector<Mask>> many;
 bool covered(const Mask& T,const int* incoming,int n) const {
  for(int i=0;i<n;++i)for(const Mask& M:singleton[incoming[i]])if(disjoint(T,M))return true;
  for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)for(const Mask& M:pair[incoming[i]][incoming[j]])if(disjoint(T,M))return true;
  if(n<3||many.empty())return false;
  for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)for(int k=j+1;k<n;++k){
   const int v[3]={incoming[i],incoming[j],incoming[k]};
   auto it=many.find(key(v,3));
   if(it!=many.end())for(const Mask &M:it->second)if(disjoint(T,M))return true;
  }
  if(n==4){
   auto it=many.find(key(incoming,4));
   if(it!=many.end())for(const Mask &M:it->second)if(disjoint(T,M))return true;
  }
  return false;
 }
};
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n;if(!(cin>>n)||n!=Max)return 2;
 int own[Max];for(auto &q:own){if(!(cin>>q)||q<0||q>1)return 2;}
 int N[2];if(!(cin>>N[0]>>N[1])||N[0]<0||N[1]<0)return 2;
 static Index D[2];
 for(int j=0;j<2;j++)for(int i=0;i<N[j];++i){
  int sz,v,prev=-1;if(!(cin>>sz)||sz<=0||sz>n)return 2;
  vector<int> I;Mask S{};
  for(int p=0;p<sz;++p){
   if(!(cin>>v)||v<=prev||v>=n)return 2;
   prev=v;
   if(own[v]==j)add(S,v);else I.push_back(v);
  }
  if(I.empty())return 2;
  if(I.size()==1)D[j].singleton[I[0]].push_back(S);
  if(I.size()==2)D[j].pair[I[0]][I[1]].push_back(S);
  if(I.size()==3||I.size()==4)D[j].many[key(I.data(),I.size())].push_back(S);
 }
 U count=0,out=0;
 for(int a=0;a<n;++a)for(int b=a+1;b<n;++b)for(int c=b+1;c<n;++c){
  const int K[3]={a,b,c};
  int I[2][4],sz[2]={0,0};Mask P{};
  for(int v:K){int j=1-own[v];I[j][sz[j]++]=v;add(P,v);}
  for(int d=c+1;d<n;++d){
   ++count;
   Mask Q=P;add(Q,d);int j=1-own[d];I[j][sz[j]]=d;
   if(D[0].covered(Q,I[0],sz[0]+(j==0))||D[1].covered(Q,I[1],sz[1]+(j==1)))continue;
   ++out;cout<<a<<' '<<b<<' '<<c<<' '<<d<<'\n';
  }
 }
 cerr<<count<<" enumerated; "<<out<<" unrefuted\n";
 return 0;
}
