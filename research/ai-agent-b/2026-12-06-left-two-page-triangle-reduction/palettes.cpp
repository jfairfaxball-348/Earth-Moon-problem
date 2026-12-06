// Enumerate normalized proper nine-palettes of the 19-label left piece with terminal edge.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
constexpr int N=19;
array<int,N> E,c,order={5,7,8,6,9,10,16,17,18,0,1,2,3,4,11,12,13,14,15};
int A[19][19],cnt;bool single[19][171],both[171][171];
vector<pair<int,int>>pairIx;
array<vector<int>,N>past;
void visit(int p,int used){
 if(p==N){
  assert(used==9);
  ++cnt;
  for(int i=0;i<N;++i)cout<<c[i]<<(i==N-1?'\n':' ');
  array<int,9>sizes{};for(int x:c)++sizes[x];
  vector<int>P;for(int i=0;i<171;++i){auto [u,v]=pairIx[i];if(c[u]==c[v])P.push_back(i);}
  for(int x:P)for(int y:P)both[x][y]=true;
  for(int u=0;u<N;++u)if(sizes[c[u]]==1)for(int x:P)single[u][x]=true;
  return;
 }
 int u=order[p],seen=0;
 for(int v:past[p])seen|=1<<c[v];
 for(int j=0;j<min(used+1,9);++j)if(!(seen>>j&1)){
   c[u]=j;visit(p+1,used+(j==used));
 }
}
void cliques(const array<int,N>&G,int V,int k,int W,vector<int>&out){
 if(!k){out.push_back(W);return;}
 while(__builtin_popcount(unsigned(V))>=k){
  int x=__builtin_ctz(unsigned(V));V^=1<<x;
  cliques(G,V&G[x],k-1,W|(1<<x),out);
 }
}
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n,m;if(!(cin>>n>>m)||n!=N||m!=95)return 2;
 for(int i=0;i<m;++i){int x,y;cin>>x>>y;assert(0<=x&&x<y&&y<N);E[x]|=1<<y;E[y]|=1<<x;}
 assert(!(E[7]>>8&1));E[7]|=1<<8;E[8]|=1<<7;
 for(int u=0;u<N;++u)for(int v=u+1;v<N;++v){A[u][v]=A[v][u]=(int)pairIx.size();pairIx.emplace_back(u,v);}
 for(int i=0;i<N;++i)for(int j=0;j<i;++j)if(E[order[i]]>>order[j]&1)past[i].push_back(order[j]);
 visit(0,0);cerr<<"palettes "<<cnt<<'\n';assert(cnt==87000);
 int ns=0,ne=0;
 for(int u=0;u<N;++u){
  array<int,N>G{};for(int i=0;i<171;++i)if(!single[u][i]){auto [a,b]=pairIx[i];G[a]|=1<<b;G[b]|=1<<a;}
  vector<int>P;cliques(G,((1<<N)-1)^(1<<u),8,0,P);
  for(int t:P)cerr<<"singleton-exception "<<u<<' '<<(t|(1<<u))<<'\n';
  ns+=P.size();
 }
 for(int e=0;e<171;++e){
  auto [u,v]=pairIx[e];if(E[u]>>v&1)continue;
  assert(both[e][e]);
  array<int,N>G{};for(int i=0;i<171;++i)if(!both[e][i]){auto [a,b]=pairIx[i];G[a]|=1<<b;G[b]|=1<<a;}
  vector<int>P;cliques(G,(1<<N)-1,9,0,P);
  for(int t:P)cerr<<"equalization-exception "<<u<<' '<<v<<' '<<t<<'\n';
  ne+=P.size();
 }
 cerr<<"final "<<cnt<<" singleton-exceptions "<<ns<<" equalization-exceptions "<<ne<<'\n';
}
