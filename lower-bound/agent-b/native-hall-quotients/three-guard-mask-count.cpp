#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;
static unsigned J[32], T[3], V, guardK;
static vector<unsigned char> al;
static bool emit;
static uint64_t total,badK,certified,residual;
static vector<unsigned> att[3];
static int n;
void rec(int v,int m) {
 if(v==n) {
  if(m<2)return;
  ++total;
  for(auto a:T) if((a&guardK)==guardK){++badK;return;}
  for(int i=0;i<3;i++) {
   unsigned a=T[(i+1)%3],b=T[(i+2)%3];
   if(__builtin_popcount(a|b)-al[a]-al[b]<=6){++certified;return;}
  }
  ++residual;
  if(emit) cout<<"survivor "<<T[0]<<' '<<T[1]<<' '<<T[2]<<'\n';
  return;
 }
 for(int i=0;i<=min(m+1,2);i++) {
  T[i]|=1u<<v; rec(v+1,max(i,m));T[i]^=1u<<v;
 }
}
int main(int argc,char** argv){
 emit=argc>1;
 int m;cin>>n>>m>>guardK;V=(1u<<n)-1;
 for(int i=0,u,v;i<m;i++){cin>>u>>v;J[u]|=1u<<v;J[v]|=1u<<u;}
 al.resize(V+1);
 for(unsigned S=1;S<=V;S++){
  int i=__builtin_ctz(S);unsigned tail=S^(1u<<i);
  al[S]=max((int)al[tail],1+(int)al[tail&~J[i]]);
 }
 rec(0,-1);
 cout<<total<<" three-nonempty type partitions, "<<badK<<" contain literal K9, "<<certified<<" recolourable, "<<residual<<" not settled by sufficient bound\n";
}
