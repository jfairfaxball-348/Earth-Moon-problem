#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
int main(){
 int n,k,m;if(!(std::cin>>n>>k>>m)||n!=19||k!=9)return 2;
 const int N=1<<19;std::vector<uint8_t>d(N,0);
 for(int i=0;i<m;i++){
  std::array<int,9>A{};for(auto &a:A)if(!(std::cin>>a)||!a||(a&~(N-1)))return 2;
  std::array<int,512>S{};for(int t=1;t<512;t++){
   int x=__builtin_ctz(unsigned(t));S[t]=S[t^(1<<x)]|A[x];
   d[S[t]]=std::max<unsigned>(d[S[t]],__builtin_popcount(unsigned(t)));
  }
 }
 int ng;if(!(std::cin>>ng)||ng!=1600)return 2;
 std::vector<std::array<int,19>>G(ng);
 for(auto &g:G)for(auto &x:g){if(!(std::cin>>x)||x<0||x>=19)return 2;x=1<<x;}
 auto e=d;
 for(int u=1;u<N;u++)if(e[u]){
    for(auto &g:G){int x=u,v=0;while(x){int k=__builtin_ctz(unsigned(x));x&=x-1;v|=g[k];}
     d[v]=std::max(d[v],e[u]);}
 }
 for(int b=0;b<19;b++)for(int u=0;u<N;u++)if(u>>b&1)d[u]=std::max(d[u],d[u^(1<<b)]);
 int H[20][10]{};for(int u=0;u<N;u++){int k=__builtin_popcount(unsigned(u));H[k][d[(N-1)^u]]++;}
 for(int k=0;k<=19;k++){
  std::cout<<k;for(int j=0;j<=9;j++)std::cout<<' '<<H[k][j];std::cout<<'\n';
 }
 return H[9][0]+H[9][1]!=0;
}
