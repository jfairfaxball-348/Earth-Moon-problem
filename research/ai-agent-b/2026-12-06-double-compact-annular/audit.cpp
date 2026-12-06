// Test two fixed compact donor drawings using palette envelope and annular staircases.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using U=__uint128_t;
const int N=11;
int ctz(U x){uint64_t a=x;return a?__builtin_ctzll(a):64+__builtin_ctzll((uint64_t)(x>>64));}
int pc(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
U b(int i,int j){return U(1)<<(i*N+j);}
struct Socket{vector<int>A,B;U env;vector<U>L;};
vector<U> stair(const vector<int>&A,const vector<int>&B){
 set<U>M;
 int a=A.size(),b0=B.size();
 vector<int>w(a+b0,1);fill(w.begin(),w.begin()+a,0);
 do {
  int advance=0;
  for(int k=0;k<a+b0;k++){advance+=w[k]==0;}
  for(int i0=0;i0<a;i0++)for(int j0=0;j0<b0;j0++)for(int q:{-1,1}){
   int x=i0,y=j0;U e=b(A[x],B[y]);
   for(int d:w){if(d==0)x=(x+1)%a;else y=(y+q+b0)%b0;e|=b(A[x],B[y]);}
   M.insert(e);
  }
 }while(next_permutation(w.begin(),w.end()));
 return vector<U>(M.begin(),M.end());
}
struct PalBank{
 vector<array<int,121>> map;
 U cols(U u,int z){
  U v=0;for(;u;u&=u-1){int i=ctz(u);v|=U(1)<<map[z][i];}return v;
 }
 bool matching(U x){
  int E[9],order[9],match[9];fill(match,match+9,-1);
  for(int i=0;i<9;i++){E[i]=511^((x>>(i*9))&511);if(!E[i])return false;order[i]=i;}
  sort(order,order+9,[&](int a,int b){return __builtin_popcount((unsigned)E[a])<__builtin_popcount((unsigned)E[b]);});
  for(int i:order){
   int seen=0;
   auto dfs=[&](auto&&self,int q)->bool{
    for(int W=E[q]&~seen;W;W&=W-1){
     int j=__builtin_ctz((unsigned)W);
     if(seen>>j&1)continue;seen|=1<<j;
     if(match[j]<0||self(self,match[j])){match[j]=q;return true;}
    }
    return false;
   };
   if(!dfs(dfs,i))return false;
  }
  return true;
 }
 bool extends(U e){
  for(int i=0;i<(int)map.size();i++){if(matching(cols(e,i)))return true;}
  return false;
 }
};
int main(int argc,char**argv){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int k;cin>>k;vector<array<int,N>> P(k),Q(k);
 for(auto &c:P)for(auto &x:c)cin>>x;
 Q=P;PalBank B;
 for(auto p:P)for(auto q:Q){array<int,121> m{};for(int u=0;u<N;u++)for(int v=0;v<N;v++)m[u*N+v]=p[u]*9+q[v];B.map.push_back(m);}
 array<vector<Socket>,2> page;
 for(int j=0;j<2;j++){
  int a,b0;cin>>a>>b0;
  vector<vector<int>>A(a),C(b0);
  for(auto &s:A){int r;cin>>r;s.resize(r);for(auto&x:s)cin>>x;}
  for(auto &s:C){int r;cin>>r;s.resize(r);for(auto&x:s)cin>>x;}
  for(auto x:A)for(auto y:C){
   U e=0;for(int u:x)for(int v:y)e|=b(u,v);
   page[j].push_back({x,y,e,{}});
  }
 }
 int T=argc>1?stoi(argv[1]):120;
 auto end=chrono::steady_clock::now()+chrono::seconds(T);
 uint64_t scopes=0,env=0,opts=0,test=0;
 for(auto &x:page[0])for(auto &y:page[1]){
  if(chrono::steady_clock::now()>=end){cout<<"budget "<<scopes<<" "<<env<<" "<<opts<<" "<<test<<endl;return 0;}
  scopes++;
  if(B.extends(x.env|y.env))continue;
  env++;
  if(x.L.empty())x.L=stair(x.A,x.B);
  if(y.L.empty())y.L=stair(y.A,y.B);
  vector<pair<U,U>> Y;
  for(auto u:y.L)Y.push_back({u,B.cols(u,0)});
  for(auto u:x.L){
   U p=B.cols(u,0);
   for(auto [v,q]:Y){
    opts++;
    if(B.matching(p|q))continue;
    test++;
    if(!B.extends(u|v)){
     cout<<"candidate "<<scopes<<" "<<env<<" "<<opts<<" "<<test<<endl;
     for(auto w:{u,v}){
      bool f=true;for(;w;w&=w-1){int h=ctz(w);if(!f)cout<<' ';f=false;cout<<h;}cout<<endl;
     }
     return 0;
    }
   }
  }
 }
 cout<<"closed "<<scopes<<" "<<env<<" "<<opts<<" "<<test<<endl;
}
