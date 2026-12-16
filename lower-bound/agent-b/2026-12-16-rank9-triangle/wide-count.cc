// Counts by exact local seam histograms. All masks contain seen hues, not available hues.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>
#include <unordered_map>
using I=long long;
struct Row {int c=0,d=0,a=0,b=0,e=0,f=0; I w=0;};
struct Count {I any=0,pair=0,triangle=0,emptyA=0,emptyB=0,both=0,bridgeOnly=0,triangleOnly=0,diamond=0;};
int maps[9][9][512];
int pop[512];
bool pair(int a,int b){return a&&b&&pop[a|b]>=2;}
bool tri(int a,int b,int c){return pair(a,b)&&pair(a,c)&&pair(b,c)&&pop[a|b|c]>=3;}
bool path(int a,int b,int c){return a&&b&&(c&~(pop[a]==1?a:0)&~(pop[b]==1?b:0));}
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
 for(int i=0;i<n;++i){Row r;if(seamed)std::cin>>r.c>>r.d;std::cin>>r.a>>r.b>>r.e>>r.f>>r.w;out.push_back(r);}
 return out;
}
int main(){
 for(int i=0;i<512;++i)pop[i]=std::popcount((unsigned)i);
 for(int c=0;c<9;++c)for(int d=0;d<9;++d){
  std::vector<int> p={d};if(c!=d)p.push_back(c);
  for(int u=0;u<9;++u)if(u!=c&&u!=d)p.push_back(u);
  int bs[9];for(int i=0;i<9;++i)bs[p[i]]=1<<i;
  for(unsigned a=1;a<512;++a){unsigned b=a&(a-1);maps[c][d][a]=maps[c][d][b]|bs[std::countr_zero(a^b)];}
 }
 auto A=readrows(true);
 std::vector<Row> B[9][9];int t;std::cin>>t;
 for(int i=0,a,b;i<t;++i){std::cin>>a>>b;B[a][b]=readrows(true);}
 std::vector<Row> C[2]={readrows(false),readrows(false)};
 std::cerr<<"block histograms: "<<A.size()<<" "<<C[0].size()<<" "<<C[1].size()<<"\n";
 std::unordered_map<uint64_t,Count> cache[2];
 Count total;
 for(const auto &p:A)for(const auto &q:B[p.c][p.d]){
  int a=maps[q.c][q.d][511^(p.a|q.a)],b=maps[q.c][q.d][511^(p.b|q.b)],e=maps[q.c][q.d][511^(p.e|q.e)];
  int f=maps[q.c][q.d][511^(p.f|q.f)];
  uint64_t key=(uint64_t(a)<<27)|(b<<18)|(e<<9)|f;int i=q.c!=q.d;auto [it,is_new]=cache[i].try_emplace(key);
  auto &x=it->second;
  if(is_new){
   for(const auto &r:C[i]){
    int A=a&~r.a,B=b&~r.b,E=e&~r.e,F=f&~r.f;
    x.any+=r.w;
    x.pair+=pair(A,B)*r.w;
    bool tf=tri(A,B,E);
    x.triangle+=tf*r.w;
    x.diamond+=(tf&&diamond(A,B,E,F))*r.w;
    x.emptyA+=!A*r.w;
    x.emptyB+=!B*r.w;
    x.both+=(!A&&!B)*r.w;
    x.bridgeOnly+=(A&&B&&!pair(A,B))*r.w;
    x.triangleOnly+=(!tf&&path(A,B,E)&&path(A,E,B)&&path(B,E,A))*r.w;
   }
  }
  I w=p.w*q.w;total.any+=x.any*w;total.pair+=x.pair*w;total.triangle+=x.triangle*w;total.diamond+=x.diamond*w;
  total.emptyA+=x.emptyA*w;total.emptyB+=x.emptyB*w;total.both+=x.both*w;
  total.bridgeOnly+=x.bridgeOnly*w;total.triangleOnly+=x.triangleOnly*w;
 }
 if(total.any!=1179904320000LL||total.pair%2||total.triangle%2||total.triangle>total.pair||total.diamond>total.triangle||total.diamond%2)return 1;
 std::cout<<"original "<<total.any/2<<" pair rejected "<<(total.any-total.pair)/2<<" triangle rejected "<<(total.any-total.triangle)/2<<" newly blocked by triangle "<<(total.pair-total.triangle)/2<<"\n";
 if((total.emptyA|total.emptyB|total.both|total.bridgeOnly|total.triangleOnly)&1)return 2;
 std::cout<<"first empty "<<total.emptyA/2<<" second empty "<<total.emptyB/2<<" both empty "<<total.both/2<<" bridge only "<<total.bridgeOnly/2<<" genuine all-three-edge cut "<<total.triangleOnly/2<<"\n";
 std::cout<<"diamond rejected "<<(total.any-total.diamond)/2<<" newly blocked by diamond "<<(total.triangle-total.diamond)/2<<"\n";
 if(total.emptyA/2!=297639360000LL||
    (total.any-total.pair)/2!=352034424000LL||
    (total.any-total.triangle)/2!=363801175200LL||
    (total.any-total.diamond)/2!=364735332288LL||
    total.bridgeOnly/2!=49557528000LL||total.triangleOnly/2!=8983620000LL)return 3;
 std::cerr<<"palette states "<<cache[0].size()<<" "<<cache[1].size()<<"\n";
}
