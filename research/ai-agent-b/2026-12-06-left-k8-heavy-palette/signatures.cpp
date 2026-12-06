#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
#include <algorithm>
#include <array>
#include <map>
using namespace std;
struct P{array<uint32_t,9> M;array<uint16_t,19> C;};
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);int k;cin>>k;
 vector<P>D(k);for(auto &p:D)for(int i=0,t;i<19;i++){cin>>t;p.M[t]|=1u<<i;p.C[i]=1u<<t;}
 uint32_t T,B,full=(1u<<19)-1;
 while(cin>>T>>B){
  int c=__builtin_popcount(T);
  for(int s=2;s<=2;s++){
   vector<pair<uint32_t,int>> U;
   for(uint32_t x=B;x;x=(x-1)&B)if(__builtin_popcount(x)==s)U.push_back({x,0});
   sort(U.begin(),U.end());
   for(const auto &p:D){
    if(U.empty())break;
    uint16_t missing=0;for(int j=0;j<9;j++)if((p.M[j]&T)==p.M[j])missing|=1u<<j;
    if(!missing)continue;
    map<pair<int,int>,int> A;
    vector<pair<uint32_t,int>> V;
    for(auto [x,a]:U){
     uint32_t w=x;uint16_t u=0;while(w){int i=__builtin_ctz(w);w&=w-1;u|=p.C[i];}
     if((u&missing)||__builtin_popcount(u)<s)continue;
     pair<int,int> b={a,u};auto i=A.emplace(b,A.size());V.push_back({x,i.first->second});
    }
    U.swap(V);
   }
   if(U.empty())continue;
   map<int,vector<uint32_t>> V;
   for(auto [u,a]:U)V[a].push_back(u);
   for(auto &[a,L]:V){cout<<T<<' '<<s;for(auto u:L)cout<<' '<<u;cout<<'\n';}
  }
 }
}
