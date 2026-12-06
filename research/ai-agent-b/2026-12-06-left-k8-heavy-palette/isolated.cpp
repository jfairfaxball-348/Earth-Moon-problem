#include <algorithm>
#include <cstdint>
#include <iostream>
#include <array>
#include <vector>
using namespace std;
int main(){
 const int n=19,N=1<<n;vector<uint32_t> good(N);
 int k;cin>>k;
 for(int j=0;j<k;j++){
  array<uint32_t,9> M{};
  for(int u=0,c;u<n;u++){cin>>c;M[c]|=1u<<u;}
  uint32_t singleton=0;
  for(auto a:M)if(__builtin_popcount(a)==1)singleton|=a;
  for(auto a:M)good[a]|=singleton;
 }
 for(int i=0;i<n;i++)for(int u=0;u<N;u++)if(u>>i&1)good[u]|=good[u^(1<<i)];
 for(int u=0;u<N;u++){
  int c=__builtin_popcount(u);if(c<6||c>10)continue;
  uint32_t bad=(N-1)^good[u];if(__builtin_popcount(bad)>1)cout<<u<<' '<<bad<<'\n';
 }
}
