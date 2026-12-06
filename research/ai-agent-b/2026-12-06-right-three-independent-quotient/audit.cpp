#include <algorithm>
#include <iostream>
#include <array>
#include <cstdio>
#include <cstdint>
#include <map>
#include <set>
#include <vector>
using namespace std;
using U=__uint128_t;
int pop(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));}
struct Row{U m;uint32_t s;int p;};
int main(){
 int K;cin>>K;if(K>120)return 2;
 constexpr int n=20,N=1<<n;
 vector<U>M(N);
 for(int p=0;p<K;p++){
  array<int,n> P; for(auto &x:P)cin>>x;
  vector<uint16_t>D(N);
  for(int s=1;s<N;s++){int t=s&(s-1);D[s]=D[t]|(1<<P[__builtin_ctz(s^t)]);
   int k=__builtin_popcount(s);if(D[s]==511&&(k==9||k==10))M[s]|=U(1)<<p;}
 }
 array<vector<Row>,2>D;
 array<map<U,uint32_t>,2>A;
 for(uint32_t s=1;s<N;s++)if(M[s]){
  int k=__builtin_popcount(s);A[k-9][M[s]]=s;
 }
 for(int i=0;i<2;i++){
  for(auto [m,s]:A[i])D[i].push_back({m,s,pop(m)});
  sort(D[i].begin(),D[i].end(),[](Row a,Row b){return a.p>b.p;});
  cerr<<"d "<<i+9<<" unique "<<D[i].size()<<" max "<<D[i].at(0).p<<endl;
 }
 U full=(U(1)<<K)-1;
 uint64_t checked=0,pairs=0;
 for(int i=0;i<2;i++)for(auto a:D[i]){
   if(a.p+2*D[0][0].p<K)break;
   for(auto b:D[0]){
    if(a.p+b.p+D[0][0].p<K)break;
    U R=full^(a.m|b.m);int h=pop(R);if(h==0||h>D[0][0].p)continue;
    pairs++;
    for(auto c:D[0]){
     if(c.p<h)break;
     checked++;
     if((R&c.m)==R&&(a.m|c.m)!=full&&(b.m|c.m)!=full){cout<<"candidate "<<a.s<<" "<<b.s<<" "<<c.s<<endl;return 0;}
    }
   }
 }
 cout<<"closed "<<pairs<<" "<<checked<<endl;
}
