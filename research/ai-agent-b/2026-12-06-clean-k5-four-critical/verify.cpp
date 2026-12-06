#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint32_t;
int pop(U x){return __builtin_popcount(x);}
int low(U x){return __builtin_ctz(x);}
struct Proof{
 int n;
 array<U,7> A{};
 bool colour(U l,int k,array<U,4>& V,int used){
   if(!l)return true;
   int v=-1,z=-1;
   for(U Z=l;Z;Z&=Z-1){
      int u=low(Z),avail=0;
      for(int i=0;i<used;i++)avail+=(A[u]&V[i])!=0;
      int a=16*avail+pop(A[u]&l);
      if(a>z){z=a;v=u;}
   }
   U x=1u<<v;
   for(int i=0;i<min(k,used+1);i++)if(!(A[v]&V[i])){
      V[i]|=x;if(colour(l&~x,k,V,max(used,i+1)))return true;V[i]^=x;
   }
   return false;
 }
 bool possible(U l,int k){array<U,4>V{};return colour(l,k,V,0);}
 bool critical(){
    U l=(1u<<n)-1;
    for(int u=0;u<n;u++)if(pop(A[u])<3)return false;
    if(possible(l,3)||!possible(l,4))return false;
    for(int u=0;u<n;u++)if(!possible(l^(1u<<u),3))return false;
    return true;
 }
};
int main(){
 int er[8]={};
 for(int n=4;n<=7;n++){
   vector<pair<int,int>> E;
   for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)E.emplace_back(u,v);
   for(U B=0;B<(1u<<E.size());B++){
      if(n==6&&pop(B)!=10)continue;
      if(n==7&&pop(B)!=11)continue;
      Proof H;H.n=n;
      for(U W=B;W;W&=W-1){auto [u,v]=E[low(W)];H.A[u]|=1u<<v;H.A[v]|=1u<<u;}
      if(!H.critical())continue;
      er[n]++;
      if(n==6){
         vector<int> degrees;for(int v=0;v<n;v++)degrees.push_back(pop(H.A[v]));
         sort(degrees.begin(),degrees.end());assert((degrees==vector<int>{3,3,3,3,3,5}));
      }
      if(n==7){
         // Any independent 4-set after one deletion contains at
         // most one old edge before the deletion. Rule it out.
         for(U S=1;S<(1u<<n);S++)if(pop(S)==4){
            int e=0;for(U W=S;W;W&=W-1)e+=pop(H.A[low(W)]&S);
            assert(e>=4);
         }
      }
   }
 }
 assert(er[4]==1&&er[5]==0&&er[6]==72&&er[7]==630);
 for(int i=4;i<=7;i++)cout<<i<<": "<<er[i]<<" labelled critical graphs in the required edge scope\n";
}
