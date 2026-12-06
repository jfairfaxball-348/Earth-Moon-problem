#include <algorithm>
#include <array>
#include <cstdint>
#include <functional>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
const int n=19,N=1<<n;
int pop(uint32_t x){return __builtin_popcount(x);}
int bit(uint32_t x){return __builtin_ctz(x);}
struct P{array<uint32_t,9> M{};array<int,n>C{};};
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int K;cin>>K;vector<P>D(K);
 map<uint32_t,set<uint32_t>> C;
 for(auto &p:D){
  for(int j=0;j<n;j++){cin>>p.C[j];p.M[p.C[j]]|=1u<<j;}
  for(auto a:p.M)for(auto b:p.M)C[a].insert(b);
 }
 int m;cin>>m;array<uint32_t,n> adj{};for(int i=0,u,v;i<m;i++){cin>>u>>v;adj[u]|=1u<<v;adj[v]|=1u<<u;}
 array<vector<uint32_t>,n> old_classes;for(auto&[a,b]:C)for(uint32_t x=a;x;x&=x-1)old_classes[bit(x)].push_back(a);
 vector<uint8_t>A(N);A[0]=1;for(int x=1;x<N;x++){int w=x&(x-1);A[x]=A[w]&&((w&adj[bit(x)])==(uint32_t)w);}
 string line;getline(cin,line);uint64_t G=0,closed=0,open=0,steps=0;
 while(getline(cin,line)){
  istringstream s(line);uint32_t T=0,U=0;int r=0;
  if(!(s>>T>>r>>U))continue;
  G++;if(r!=2)return 2;
  const uint32_t H=(N-1)^T;int q=pop(H),total=27-q,maxs=total-12;
  vector<uint32_t> F;
  for(uint32_t uu=U;uu;uu&=uu-1)for(auto c:old_classes[bit(uu)]){
   for(auto v:C[c])if((T&v)==v){F.push_back(c);break;}
  }
  sort(F.begin(),F.end(),[](uint32_t a,uint32_t b){if(pop(a)!=pop(b))return pop(a)<pop(b);return a<b;});
  vector<uint32_t> V;
  for(auto c:F)if(none_of(V.begin(),V.end(),[&](uint32_t s){return (s&c)==s;}))V.push_back(c);
  vector<uint32_t> M{0};
  for(auto c:V){
   vector<uint32_t> X;
   for(auto s:M){
    if(s&c)X.push_back(s);
    else if(pop(s)<maxs)for(uint32_t a=c;a;a&=a-1)X.push_back(s|(a&-a));
   }
   sort(X.begin(),X.end(),[](uint32_t a,uint32_t b){if(pop(a)!=pop(b))return pop(a)<pop(b);return a<b;});
   M.clear();for(auto s:X)if(none_of(M.begin(),M.end(),[&](uint32_t t){return (s&t)==t;}))M.push_back(s);
  }
  vector<vector<uint32_t>> Kc;
  for(auto v:M){
   if(pop(v)<2)return 3;
   Kc.emplace_back();for(auto x=v;x;x=(x-1)&v)if(A[x])Kc.back().push_back(x);
  }
  map<uint32_t,int> rank;vector<int> sel;
  function<bool(int,int,int)> rec=[&](int i,int k,int left){
   steps++;if(k==0)return true;
   for(;i<(int)M.size();i++){
    int w=pop(M[i]);if(w*k>left)break;
    bool b=true;
    for(auto v:Kc[i])if(rank[v]+int((H&v)==v)+pop(v)>=8){b=false;break;}
    if(!b)continue;
    for(auto v:Kc[i])rank[v]++;
    sel.push_back(i);if(rec(i,k-1,left-w))return true;
    sel.pop_back();for(auto v:Kc[i])rank[v]--;
   }
   return false;
  };
  if(rec(0,7,total)){
   open++;cout<<T<<' '<<U;
   for(auto i:sel)cout<<' '<<M[i];
   cout<<'\n';
  }else closed++;
 }
 cerr<<"groups "<<G<<" closed "<<closed<<" abstract "<<open<<" nodes "<<steps<<endl;
}
