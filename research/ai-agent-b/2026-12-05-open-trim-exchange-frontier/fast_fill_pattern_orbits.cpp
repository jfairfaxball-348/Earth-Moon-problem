// Canonical bank-colour assignment enumeration for ordered page fill patterns.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
using i64=long long;
using Edge=array<int,2>;
struct Data {
 int b,g,m,mode,r,k;
 vector<vector<int>> banks,group,adj,aut;
 vector<Edge> E;
 vector<int> used,lab;
 vector<Edge> overlap;
 i64 total=0,classes=0;
 bool canon(int depth) {
   for(const auto &p:aut) for(const auto &q:group) {
      for(int i=0;i<depth;++i) {
         if(p[i]>=depth)break;
         int x=q[lab[p[i]]];
         if(x>lab[i])break;
         if(x<lab[i])return false;
      }
   }
   return true;
 }
 bool valid(int depth) {
   for(auto e:overlap) if(e[0]<depth&&e[1]<depth && adj[lab[e[0]]][lab[e[1]]])return false;
   return true;
 }
 void out() {
   int stab=0;
   for(const auto &p:aut)for(const auto &q:group){
      bool ok=true;for(int i=0;i<m;++i)if(q[lab[p[i]]]!=lab[i]){ok=false;break;}
      stab+=ok;
   }
   assert(stab);
   i64 ways=1;for(int i=0;i<b;++i)for(int j=0;j<used[i];++j)ways*=int(banks[i].size())-j;
   assert(ways*g%stab==0);
   i64 w=ways*g/stab;
   vector<int> next(b),v(m);
   for(int j=0;j<m;++j)v[j]=banks[lab[j]][next[lab[j]]++];
   cout<<mode<<" "<<w;
   for(auto e:E){int u=v[e[0]],z=v[e[1]];if(u>z)swap(u,z);cout<<" "<<u<<" "<<z;}
   cout<<"\n";++classes;total+=w;
 }
 void rec(int i) {
   if(i==m){out();return;}
   for(int q=0;q<b;++q){
      if(used[q]>=int(banks[q].size()))continue;
      lab[i]=q;++used[q];
      if(valid(i+1)&&canon(i+1))rec(i+1);
      --used[q];
   }
 }
};
int main() {
 ios::sync_with_stdio(false);cin.tie(nullptr);
 Data D;cin>>D.b>>D.g;assert(D.b>0&&D.g>0);D.banks.resize(D.b);
 for(auto &X:D.banks){int n;cin>>n;X.resize(n);for(auto &u:X)cin>>u;}
 D.group.assign(D.g,vector<int>(D.b));for(auto &p:D.group)for(auto &u:p)cin>>u;
 D.adj.assign(D.b,vector<int>(D.b));for(auto &p:D.adj)for(auto &u:p)cin>>u;
 int H;cin>>H;assert(H>0);
 for(int j=0;j<H;++j){
   int c;cin>>D.mode>>D.m>>D.r>>D.k>>c;assert(D.m>0&&D.k>0&&c>0);
   D.E.resize(D.k);for(auto &e:D.E)cin>>e[0]>>e[1];
   D.aut.assign(c,vector<int>(D.m));for(auto &p:D.aut)for(auto &u:p)cin>>u;
   D.overlap.clear();
   for(int i=0;i<D.r;++i)for(int l=D.r;l<D.k;++l)if(D.E[i]==D.E[l])D.overlap.push_back(D.E[i]);
   D.used.assign(D.b,0);D.lab.assign(D.m,-1);D.classes=0;D.total=0;
   D.rec(0);cerr<<"pattern "<<j<<" mode "<<D.mode<<" orbits "<<D.classes<<" labelled "<<D.total<<"\n";
 }
}
