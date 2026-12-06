// For each n<=25 graph, check hereditary density and rigid saturated subsets.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n,m;
 while(cin>>n>>m){
  uint32_t B[25]={}; for(int i=0,u,v;i<m;i++){cin>>u>>v;B[u]|=1u<<v;B[v]|=1u<<u;}
  if(n<4||n>25){cout<<"none"<<endl;continue;}
  uint32_t all=(1u<<n)-1;
  array<uint32_t,301> cl{};int nc=0;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if(B[u]>>v&1)cl[nc++]=(1u<<u)|(1u<<v);
  // A possible combination of Q0,Q1 using 6 or 5 shared incidences.
  vector<pair<uint32_t,uint32_t>> tri;
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if(B[u]>>v&1)for(int w=v+1;w<n;w++)if((B[u]&B[v])>>w&1)
   tri.push_back({(1u<<u)|(1u<<v)|(1u<<w),0});
  vector<uint16_t> e(all+1);
  bool ans=false;int deficit=6*n-12-m;
  for(uint32_t S=1;S<=all;S++){
   uint32_t w=S&(S-1);int v=__builtin_ctz(S^w);e[S]=e[w]+__builtin_popcount(w&B[v]);
   int k=__builtin_popcount(S);if(k<3)continue;
   int d=6*k-12-e[S];
   if(d<0){cout<<"density "<<S<<endl;ans=true;break;}
   if(d>1||k<4||k==n||deficit>=7)continue;
   uint32_t bd=0,W=all^S;while(W){int j=__builtin_ctz(W);W&=W-1;bd|=B[j]&S;}
   int best=bd?2:0;
   vector<uint32_t> U,T;
   for(int a=0;a<nc;a++)if((cl[a]&bd)==cl[a])U.push_back(cl[a]);
   for(auto [t,_]:tri)if((t&bd)==t)T.push_back(t);
   if(!U.empty())best=U.size()>=2?4:3;
   if(!T.empty())best=max(best,4);
   for(auto t:T){
    if(best>=6)break;
    for(auto u:T)if(__builtin_popcount(t&u)<=1){best=6;break;}
    if(best<5)for(auto uv:U)if(__builtin_popcount(uv&t)<=1){best=5;break;}
   }
   if(d==1){
    // A deficient page may use a quadrilateral. With 0..2 occupied corners
    // no boundary edge is required in the relaxation; with 3 at least
    // a two-edge path is required, with 4 a four-cycle is required.
    if(bd)best=max(best,min(2,__builtin_popcount(bd))+(!T.empty()?3:!U.empty()?2:1));
    auto add=[&](int q, const vector<uint32_t>& F){
      int p=bd?1:0;
      for(auto e:U)if(find(F.begin(),F.end(),e)==F.end()){p=2;break;}
      for(auto t:T){
       bool ok=true;
       for(auto e:F)if((e&t)==e){ok=false;break;}
       if(ok){p=3;break;}
      }
      best=max(best,q+p);
    };
    for(int i=0;i<(int)U.size()&&best<7;i++)for(int j=i+1;j<(int)U.size()&&best<7;j++)
     if(U[i]&U[j])add(3,{U[i],U[j]});
    if(best<7&&__builtin_popcount(bd)>=4)for(int i=0;i<(int)U.size()&&best<7;i++)for(int j=i+1;j<(int)U.size()&&best<7;j++){
     if(U[i]&U[j])continue;
     int a=__builtin_ctz(U[i]),b=__builtin_ctz(U[i]&(U[i]-1));
     int c=__builtin_ctz(U[j]),w=__builtin_ctz(U[j]&(U[j]-1));
     for(int h=0;h<2;h++,swap(c,w))
      if((B[a]>>c&1)&&(B[b]>>w&1))add(4,{U[i],U[j],(1u<<a)|(1u<<c),(1u<<b)|(1u<<w)});
    }
   }
   if(d+6-best>deficit){cout<<(d?"face1 ":"face ")<<S<<endl;ans=true;break;}
  }
  if(!ans)cout<<"none"<<endl;
 }
}
