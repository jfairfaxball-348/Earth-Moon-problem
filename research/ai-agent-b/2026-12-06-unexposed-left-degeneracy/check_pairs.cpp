#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using W=__uint128_t;
static int pop(W t){return __builtin_popcountll((uint64_t)t)+__builtin_popcountll((uint64_t)(t>>64));}
struct R{int m,good,robust;W G,Rb;array<W,9>S;};
int main(){
  int n,p; if(!(cin>>n>>p)||n!=19||p<=0||p>128)return 3;
  vector<array<int,19>> D(p);
  for(auto &v:D)for(int &x:v){cin>>x;if(x<0||x>8)return 3;}
  array<vector<R>,11> M;
  for(int i=0;i<(1<<19);++i){
    int k=__builtin_popcount((unsigned)i);
    if(k<8||k>10)continue;
    R q={};q.m=i;
    for(int j=0;j<p;++j){
      int m=0;
      for(int x=i;x;x&=x-1)m|=1<<D[j][__builtin_ctz((unsigned)x)];
      const int t=511^m;W v=(W)1<<j;
      if(!t)continue;
      q.good++;q.G|=v;
      if(t&(t-1)){q.robust++;q.Rb|=v;}
      else q.S[__builtin_ctz((unsigned)t)]|=v;
    }
    M[k].push_back(q);
  }
  for(int k=8;k<=10;++k)sort(M[k].begin(),M[k].end(),[](const R&a,const R&b){return array{a.good+a.robust,a.good,a.robust,a.m}<array{b.good+b.robust,b.good,b.robust,b.m};});
  // In the independent case the only admissible old palettes are ones
  // with at least one remaining colour at both vertices.
  vector<R> B=M[10];
  sort(B.begin(),B.end(),[](const R&a,const R&b){return a.good<b.good;});
  uint64_t seen=0;
  for(const R&a:M[9])for(const R&b:B){
    if(a.good+b.good>p)break;
    ++seen;
    if(!(a.G&b.G)){cout<<"open independent "<<a.m<<' '<<b.m<<" "<<seen<<"\n";return 0;}
  }
  cout<<"closed independent "<<M[9].size()*M[10].size()<<" "<<seen<<"\n";
  auto ok=[](const R&a,const R&b){
    if((a.G&b.Rb)|(a.Rb&b.G))return true;
    W U=a.G&b.G;
    if(!U)return false;
    for(int c=0;c<9&&U;++c)U&=~(a.S[c]&b.S[c]);
    return U!=0;
  };
  if(M[8][0].good!=p)return 3;
  seen=0;
  // The first support has only eight contacts and hence a nonempty list
  // in every old palette. If the second ever has two choices, it works.
  for(const R&b:M[10])if(!b.robust)for(const R&a:M[8]){
    ++seen;
    if(!ok(a,b)){cout<<"open adjacent "<<a.m<<' '<<b.m<<" "<<seen<<"\n";return 0;}
  }
  cout<<"closed adjacent-8-10 "<<M[8].size()*M[10].size()<<" "<<seen<<"\n";
  seen=0;
  for(unsigned i=0;i<M[9].size();++i){
    const R&a=M[9][i];
    if(a.good+a.robust>p)break; // later rows have no smaller good+robust.
    for(unsigned j=i;j<M[9].size();++j){
      const R&b=M[9][j];
      if(a.good+a.robust+b.good+b.robust>2*p)break;
      ++seen;
      if(!ok(a,b)){cout<<"open adjacent "<<a.m<<' '<<b.m<<" "<<seen<<"\n";return 0;}
    }
  }
  uint64_t m=M[9].size();
  cout<<"closed adjacent-9-9 "<<m*(m+1)/2<<" "<<seen<<"\n";
}
