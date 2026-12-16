#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>
#include <unordered_map>
using I=long long;
struct Row {int c=0,d=0,t=0,a=0,b=0,e=0,f=0; I w=0;};
int maps[9][9][512];
bool diamond(int A,int B,int C,int D){
 if(!A||!B||!C||!D)return false;
 for(unsigned b=B;b;b&=b-1)for(unsigned c=C;c;c&=c-1){
  unsigned x=b&-b,y=c&-c;
  if(x!=y&&(A&~(x|y))&&(D&~(x|y)))return true;
 }
 return false;
}
std::vector<Row> readrows(bool seamed){
 int n;std::cin>>n;std::vector<Row> out;
 for(int i=0;i<n;++i){Row r;if(seamed)std::cin>>r.c>>r.d>>r.t;std::cin>>r.a>>r.b>>r.e>>r.f>>r.w;out.push_back(r);}
 return out;
}
int main(){
 for(int c=0;c<9;++c)for(int d=0;d<9;++d){
  std::vector<int> p={d};if(c!=d)p.push_back(c);
  for(int u=0;u<9;++u)if(u!=c&&u!=d)p.push_back(u);
  int bs[9];for(int i=0;i<9;++i)bs[p[i]]=1<<i;
  for(unsigned a=1;a<512;++a){unsigned b=a&(a-1);maps[c][d][a]=maps[c][d][b]|bs[std::countr_zero(a^b)];}
 }
 auto A=readrows(true);
 std::vector<Row> B[9][9];int t;std::cin>>t;
 for(int i=0,a,b;i<t;++i){std::cin>>a>>b;B[a][b]=readrows(true);}
 std::vector<Row> C[3]={readrows(false),readrows(false),readrows(false)};
 I rc[3]={};for(int i=0;i<3;++i)for(const auto&r:C[i])rc[i]+=r.w;
 std::unordered_map<uint64_t,std::array<I,2>> cache[2];
 I total[256]={}, good[256]={};
 for(const auto &p:A)for(const auto &q:B[p.c][p.d]){
  int mask=(p.c==q.c)+2*(p.c==q.d)+4*(3==q.d)+8*(3==q.t)+16*(p.t==q.d)+32*(p.t==q.t);
  int a=maps[q.c][q.d][511^(p.a|q.a)],b=maps[q.c][q.d][511^(p.b|q.b)],e=maps[q.c][q.d][511^(p.e|q.e)];
  int f=maps[q.c][q.d][511^(p.f|q.f)];
  int i=q.c!=q.d;
  for(int spoke=0;spoke<2;++spoke){
   int h=spoke?f&~maps[q.c][q.d][2]:f; // pin vertex 1 to hue 1
   uint64_t key=(uint64_t(a)<<27)|(b<<18)|(e<<9)|h;
   auto [it,first]=cache[i].try_emplace(key);
   if(first)for(int seam=0;seam<2;++seam)
    for(const auto &r:C[seam&&i?2:i])it->second[seam]+=r.w*diamond(a&~r.a,b&~r.b,e&~r.e,h&~r.f);
   for(int seam=0;seam<2;++seam){int k=mask+64*spoke+128*seam;
    total[k]+=p.w*q.w*rc[seam&&i?2:i];good[k]+=p.w*q.w*it->second[seam];}
  }
 }
 for(int i=0;i<256;++i){if(total[i]%2||good[i]%2)return 1;std::cout<<i<<" "<<total[i]/2<<" "<<good[i]/2<<"\n";}
}
