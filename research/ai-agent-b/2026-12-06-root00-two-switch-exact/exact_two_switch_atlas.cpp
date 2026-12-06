#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using B=uint64_t;
using U=uint32_t;
using Pair=array<int,2>;
struct Pal{B fits[4]={};};
struct Added{int a,b;B cuts[2]={};};
int id(int a,int b){ return a*22+b; }
int low(U x){return __builtin_ctz(x);}
int pop(U x){return __builtin_popcount(x);}

int face_test(array<U,22> H){
  int all[484],m=0,k=0;fill(all,all+484,-1);
  array<vector<int>,120> E;
  array<array<int,3>,1600>T;
  for(int u=0;u<22;u++)for(U J=H[u]&(~U(0)<<(u+1));J;J&=J-1){
    int v=low(J);
    if(pop(H[u]&H[v])<2)return 1;
    all[id(u,v)]=m++;
  }
  if(m!=120)throw 5;
  for(int u=0;u<22;u++)for(U J=H[u]&(~U(0)<<(u+1));J;J&=J-1){
    int v=low(J);
    for(U W=(H[u]&H[v])&(~U(0)<<(v+1));W;W&=W-1){
      int w=low(W);
      array<int,3>Z={all[id(u,v)],all[id(u,w)],all[id(v,w)]};
      T[k]=Z;for(int e:Z)E[e].push_back(k);
      k++;
    }
  }
  signed char f[1600]={};int yes[120]={},maybe[120]={};
  vector<int>C;C.reserve(8*k+120);
  for(int e=0;e<m;e++){maybe[e]=E[e].size();C.push_back(e);}
  for(size_t p=0;p<C.size();p++){
     int e=C[p],a=yes[e],b=maybe[e];
     if(a>2||a+b<2)return 2;
     if(!b)continue;
     int flag=a+b==2?1:(a==2?-1:0);
     if(!flag)continue;
     for(int z:E[e]){
         if(f[z])continue;
         f[z]=flag;
         for(int h:T[z]){
             maybe[h]--;
             if(flag==1)yes[h]++;
             C.push_back(h);
         }
     }
  }
  return 0;
}

int main(int argc,char**argv){
  if(argc!=3)return 1;
  ofstream save(string(argv[1])+"/remaining.tsv");
  double budget=stod(argv[2]);using C=chrono::steady_clock;auto t=C::now();
  int n,m,a,b,s,K,P;
  cin>>n>>m>>a>>b>>s>>K>>P;
  if(n!=21||m!=99||K>128) return 2;
  vector<Pair>O(m);array<U,22>G={};
  for(auto &e:O){cin>>e[0]>>e[1];G[e[0]]|=U(1)<<e[1];G[e[1]]|=U(1)<<e[0];}
  vector<Pair>C0(K); // each bitmask pair U,V is a valid connectedness obligation
  for(auto &e:C0)cin>>e[0]>>e[1];
  vector<Added>I;
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){
     if(u==a||u==b||v==a||v==b||((G[u]>>v)&1)||(((s>>u)&1)==((s>>v)&1)))continue;
     Added z;z.a=u;z.b=v;
     for(int j=0;j<K;j++){
       auto q=C0[j];if((((q[0]>>u)&1)&&((q[1]>>v)&1))||(((q[1]>>u)&1)&&((q[0]>>v)&1)))z.cuts[j/64]|=B(1)<<(j%64);
     }
     I.push_back(z);
  }
  if(I.size()>256)return 3;
  vector<vector<Pal>> single(m),doubles(m*m);vector<Pal> root;
  for(int i=0;i<P;i++){
     int c[21];for(int &x:c)cin>>x;
     vector<int> fails;
     for(int j=0;j<m;j++){auto e=O[j];if(c[e[0]]==c[e[1]])fails.push_back(j);}
     if(fails.size()>2)continue;
     Pal p;for(int j=0;j<int(I.size());j++)if(c[I[j].a]!=c[I[j].b])p.fits[j/64]|=B(1)<<(j%64);
     if(fails.empty())root.push_back(p);else if(fails.size()==1)single[fails[0]].push_back(p);
     else doubles[fails[0]*m+fails[1]].push_back(p);
  }
  vector<Pair> add;
  for(int i=0;i<int(I.size());i++)for(int j=i+1;j<int(I.size());j++){
    auto e=I[i],f=I[j];if(e.a!=f.a&&e.a!=f.b&&e.b!=f.a&&e.b!=f.b)add.push_back({i,j});
  }
  long long walls=0,palette=0,degree=0,thin=0,cover=0,rem=0,processed=0;bool expired=false;
  for(int i=0;i<m&&!expired;i++)for(int j=i+1;j<m;j++){
    if(chrono::duration<double>(C::now()-t).count()>budget-.12){expired=true;break;}
    processed++;
    auto H=G;auto remove=[&](Pair e){H[e[0]]&=~(U(1)<<e[1]);H[e[1]]&=~(U(1)<<e[0]);};
    remove(O[i]);remove(O[j]);B required[2]={};
    for(int k0=0;k0<K;k0++){
      auto cut=C0[k0];bool ok=false;
      for(U Q=cut[0];Q;Q&=Q-1)if(H[low(Q)]&cut[1]){ok=true;break;}
      if(!ok)required[k0/64]|=B(1)<<(k0%64);
    }
    vector<Pal>P0=root;P0.insert(P0.end(),single[i].begin(),single[i].end());P0.insert(P0.end(),single[j].begin(),single[j].end());P0.insert(P0.end(),doubles[i*m+j].begin(),doubles[i*m+j].end());
    for(auto a0:add){
      auto a=I[a0[0]],b=I[a0[1]];
      if(((~(a.cuts[0]|b.cuts[0]))&required[0])||((~(a.cuts[1]|b.cuts[1]))&required[1])){walls++;continue;}
      bool stop=false;
      for(auto &l:P0)if(((l.fits[a0[0]/64]>>(a0[0]%64))&1)&&((l.fits[a0[1]/64]>>(a0[1]%64))&1)){stop=true;break;}
      if(stop){palette++;continue;}
      auto Q=H;Q[a.a]|=U(1)<<a.b;Q[a.b]|=U(1)<<a.a;Q[b.a]|=U(1)<<b.b;Q[b.b]|=U(1)<<b.a;
      bool bad=false;for(int v=0;v<n;v++)if(pop(Q[v])<5){bad=true;break;}
      if(bad){degree++;continue;}
      for(int v=0;v<n;v++){Q[v]|=U(1)<<n;Q[n]|=U(1)<<v;}
      int z=face_test(Q);if(z==1){thin++;continue;}if(z==2){cover++;continue;}
      rem++;save<<O[i][0]<<" "<<O[i][1]<<" "<<O[j][0]<<" "<<O[j][1]<<" "<<a.a<<" "<<a.b<<" "<<b.a<<" "<<b.b<<"\n";
    }
  }
  save.close();
  ofstream out(string(argv[1])+"/status.json");
  out<<"{\"state\":\""<<(expired?"budget":"complete")<<"\",\"seconds\":"<<chrono::duration<double>(C::now()-t).count()
     <<",\"deletion_masks\":"<<processed<<",\"added_pairs\":"<<add.size()<<",\"cut\":"<<walls
     <<",\"palette\":"<<palette<<",\"degree\":"<<degree<<",\"thin\":"<<thin<<",\"incidence\":"<<cover<<",\"remaining\":"<<rem<<"}\n";
}
