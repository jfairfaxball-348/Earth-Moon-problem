// Enumerate exact high-graph support masks and edge-density necessary conditions.
// C++17, input graph6 (short form) one graph per line. argv[1] minimum F order.
// Use nauty geng -q -d3 h minedges:maxedges | ./support_bound min_order
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
struct Solver{
 int h,all,e; vector<int> adj,ord;
 vector<int> s4,s5,cs; bool colored=false,three=false;
 Solver(const string &g){
  h=g[0]-63; assert(h>=4&&h<=20); all=(1<<h)-1;
  adj.assign(h,0);int k=0;e=0;
  for(int j=1;j<h;j++)for(int i=0;i<j;i++,k++)
   if(((g[1+k/6]-63)>>(5-k%6))&1){adj[i]|=1<<j;adj[j]|=1<<i;e++;}
  for(int i=0;i<h;i++)ord.push_back(i);
  sort(ord.begin(),ord.end(),[&](int a,int b){return pc(adj[a])>pc(adj[b]);});
  cs.assign(4,0);
 }
 bool threecolor(int left,int used){
  if(!left)return true;
  int v=-1,best=99,deg=-1;
  for(int S=left;S;S&=S-1){int i=__builtin_ctz((unsigned)S),avail=0;for(int j=0;j<3;j++)avail+=!(adj[i]&cs[j]);if(!avail)return false;
   if(avail<best||(avail==best&&pc(adj[i])>deg)){v=i;best=avail;deg=pc(adj[i]);}}
  for(int j=0;j<min(used+1,3);j++)if(!(adj[v]&cs[j])){cs[j]|=1<<v;bool yes=threecolor(left^(1<<v),max(used,j+1));cs[j]^=1<<v;if(yes)return true;}
  return false;
 }
 void dfs(int i,int used){
  if(s4.empty()||three)return; // any F has a degree-eight vertex
  if(i==h){
   colored=true;
   if(used<4){three=true;s4.clear();s5.clear();return;}
   auto bad=[&](int s){for(int c:cs)if(!(s&c))return true;return false;};
   s4.erase(remove_if(s4.begin(),s4.end(),bad),s4.end());
   s5.erase(remove_if(s5.begin(),s5.end(),bad),s5.end());return;
  }
  int v=ord[i];
  for(int j=0;j<min(used+1,4);j++)if(!(adj[v]&cs[j])){
   cs[j]|=1<<v;dfs(i+1,max(used,j+1));cs[j]^=1<<v;
  }
 }
 // Return viable (n,n8) pairs after testing every high subset U.
 vector<pair<int,int>> profiles(int minN){
  if(threecolor(all,0))return {};
  for(int x=0;x<=all;x++){if(pc(x)==4)s4.push_back(x);if(pc(x)==5)s5.push_back(x);}
  dfs(0,0);
  if(!colored||s4.empty())return {};
  // Use fixed support. Each degree-eight vertex uses a size-4 supporting mask,
  // each degree-seven vertex uses a size-4 or size-5 supporting mask.
  vector<pair<int,int>> out;
  int q=6*h-e;
  // 7(eF)>=27n-13 and q>=12+eF-2n implies 13n<=7q-71.
  for(int n=minN;13*n<=7*q-71;n++)for(int n8=1;n8<=n;n8++){
   if((7*n+n8)%2)continue;int ef=(7*n+n8)/2;
   if(7*ef<27*n-13||q<12+ef-2*n)continue;
   out.emplace_back(n,n8);
  }
  for(int u=1;u<=all&&!out.empty();u++){
   int l8=4,l7=5,eu=0;
   for(int s:s4)l8=min(l8,pc(s&u));
   l7=l8;for(int s:s5)l7=min(l7,pc(s&u));
   if(!l8&&!l7)continue;
   for(int i=0;i<h;i++)if(u>>i&1)eu+=pc(adj[i]&u);
   int qu=6*pc(u)-eu/2;
   auto bad=[&](pair<int,int> p){
    auto [n,n8]=p;int ef=(7*n+n8)/2;
    return qu<12+ef-6*n+l7*(n-n8)+l8*n8;
   };
   out.erase(remove_if(out.begin(),out.end(),bad),out.end());
  }
  return out;
 }
};
int main(int argc,char**argv){
 int minN=argc>1?stoi(argv[1]):17;
 string g;long long tested=0,no4=0,survive=0,profilecount=0;
 while(cin>>g){
  if(g[0]=='>')continue;
  Solver s(g);auto p=s.profiles(minN);tested++;
  if(!s.colored||s.s4.empty())no4++;
  if(!p.empty()){
   survive++;profilecount+=p.size();
   cout<<g<<" e="<<s.e<<" support4="<<s.s4.size()<<" support5="<<s.s5.size()<<" profiles=";
   for(auto [n,n8]:p)cout<<n<<":"<<n8<<",";cout<<"\n";
  }
 }
 cerr<<"tested="<<tested<<" no_4_support_or_not_4colorable="<<no4<<" survivors="<<survive<<" profilecount="<<profilecount<<"\n";
}
