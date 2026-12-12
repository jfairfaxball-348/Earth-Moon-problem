#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <utility>
#include <vector>
using namespace std;
int main(){
 int n,m,b,p,r;
 cin>>n>>m>>b>>p>>r; assert(n==107&&b==3&&p>0&&r==2);
 vector<array<bool,3>> own(n);
 for(int j=0;j<3;j++){
  int k;cin>>k; assert(k==37);
  while(k--){int x;cin>>x;own[x][j]=true;}
 }
 vector<pair<int,int>> E(m);
 for(auto &[x,y]:E){cin>>x>>y;assert(0<=x&&x<y&&y<n);}
 vector<vector<vector<int>>> rosters;
 for(int i=0;i<r;i++){
  int k,q;cin>>k>>q;
  vector<vector<int>> Z(k,vector<int>(q));
  for(auto &R:Z)for(int &u:R)cin>>u;
  rosters.push_back(Z);
 }
 vector<int> o(n,-1);
 for(int i=0;i<n;i++)for(int j=0;j<3;j++)if(own[i][j]&&o[i]<0)o[i]=j;
 using Perm=array<int,9>;
 vector<Perm> perms;
 Perm id{0,1,2,3,4,5,6,7,8};Perm now=id;
 do{perms.push_back(now);}while(next_permutation(now.begin(),now.end()));
 vector<pair<int,int>> cross01, cross2;
 vector<int> shared01,shared2;
 for(int i=0;i<n;i++){if(own[i][0]&&own[i][1])shared01.push_back(i);if(own[i][2]&&(own[i][0]||own[i][1]))shared2.push_back(i);assert(o[i]>=0);}
 for(auto [u,v]:E){
  if(o[u]==o[v])continue;
  if(max(o[u],o[v])==2)cross2.push_back({u,v});else cross01.push_back({u,v});
 }
 assert(shared2.size()==2);
 for(int t=0;t<p;t++){
  vector<int> w(n);for(int &c:w){cin>>c;assert(0<=c&&c<9);}
  for(auto [u,v]:E)assert(w[u]!=w[v]);
  for(int j=0;j<3;j++){int mask=0;for(int i=0;i<n;i++)if(own[i][j])mask|=1<<w[i];assert(mask==511);}
  int h0=w[shared2[0]],h1=w[shared2[1]];
  array<vector<const Perm*>,81> buckets;
  for(auto &p:perms)buckets[9*p[h0]+p[h1]].push_back(&p);
  array<uint64_t,4> counts{};
  array<const Perm*,3> map{&id,&id,&id};
  auto colour=[&](int u){return (*map[o[u]])[w[u]];};
  auto rejects=[&](const vector<vector<int>>& obs){
   int k=obs[0].size(), first=-1;
   for(const auto &R:obs){
    int mask=0;for(int u:R)mask|=1<<colour(u);
    if(__builtin_popcount((unsigned)mask)!=k||(first>=0&&mask!=first))return false;
    first=mask;
   }
   return true;
  };
  for(const Perm &b0:perms){
   map[1]=&b0;bool ok=true;
   for(int u:shared01)if(b0[w[u]]!=w[u]){ok=false;break;}
   if(!ok)continue;
   for(auto [u,v]:cross01)if(colour(u)==colour(v)){ok=false;break;}
   if(!ok)continue;
   int i=9*colour(shared2[0])+colour(shared2[1]);
   for(auto c0:buckets[i]){
    map[2]=c0;bool yes=true;
    for(auto [u,v]:cross2)if(colour(u)==colour(v)){yes=false;break;}
    if(!yes)continue;
    int k=rejects(rosters[0])+2*rejects(rosters[1]);counts[k]++;
   }
  }
  cout<<"orbit "<<t<<" accepted "<<counts[0]<<" first-only "<<counts[1]<<" second-only "<<counts[2]<<" both "<<counts[3]<<" total "<<counts[0]+counts[1]+counts[2]+counts[3]<<"\n";
 }
}
