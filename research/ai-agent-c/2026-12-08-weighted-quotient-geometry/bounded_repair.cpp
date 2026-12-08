// Exact conflict-branching repair; compile g++ -O3 -std=c++17 bounded_repair.cpp -o repair
#include <boost/graph/adjacency_list.hpp>
#include <boost/graph/boyer_myrvold_planar_test.hpp>
#include <iostream>
#include <fstream>
#include <chrono>
#include <vector>
#include <algorithm>
#include <unordered_set>
using namespace std;using namespace boost;
using Graph=adjacency_list<vecS,vecS,undirectedS,no_property,property<edge_index_t,int>>;
using Edge=graph_traits<Graph>::edge_descriptor;
int n,m,limit;vector<pair<int,int>> E;vector<int> own,base,missing,best;
std::unordered_set<string> seen;long long nodes=0,prunes=0,leaves=0;
bool caphit=false;chrono::steady_clock::time_point deadline;
bool planar(int p,vector<int>& conflict){
 Graph g(n);vector<int> ix;
 for(int i=0;i<m;i++)if(own[i]==p){auto e=add_edge(E[i].first,E[i].second,g).first;put(edge_index,g,e,ix.size());ix.push_back(i);}
 vector<Edge>K;bool ok=boyer_myrvold_planarity_test(boyer_myrvold_params::graph=g,boyer_myrvold_params::kuratowski_subgraph=back_inserter(K),boyer_myrvold_params::edge_index_map=get(edge_index,g));
 conflict.clear();for(auto e:K)conflict.push_back(ix[get(edge_index,g,e)]);return ok;
}
bool dfs(int depth){
 if(chrono::steady_clock::now()>deadline){caphit=true;return false;}
 string key;for(int x:own)key.push_back(char('0'+x));if(!seen.insert(key).second)return false;nodes++;
 int a=count(own.begin(),own.end(),0),b=m-a;
 if(max(a,b)>72+limit-depth){prunes++;return false;}
 vector<int> c[2];bool ok[2];for(int p=0;p<2;p++)ok[p]=planar(p,c[p]);
 if(ok[0]&&ok[1]){best=own;return true;}
 if(depth==limit){leaves++;return false;}
 for(int p=0;p<2;p++)if(!ok[p]){
  auto &v=c[p];v.erase(remove_if(v.begin(),v.end(),[&](int j){return base[j]==2||own[j]!=base[j];}),v.end());
  if(v.empty()){prunes++;return false;}
 }
 int p=ok[0]?1:ok[1]?0:c[0].size()<=c[1].size()?0:1;
 for(int j:c[p]){own[j]=1-p;if(dfs(depth+1))return true;own[j]=p;if(caphit)return false;}
 return false;
}
int main(int argc,char**argv){
 cin>>n>>m;if(n!=26||m!=143)return 1;E.resize(m);for(auto &e:E)cin>>e.first>>e.second;
 base.resize(m);for(int i=0;i<m;i++){cin>>base[i];if(base[i]==2)missing.push_back(i);}
 limit=argc>1?atoi(argv[1]):3;deadline=chrono::steady_clock::now()+chrono::seconds(argc>2?atoi(argv[2]):60);
 for(int mask=0;mask<(1<<missing.size());mask++){
  own=base;for(int i=0;i<(int)missing.size();i++)own[missing[i]]=mask>>i&1;
  if(dfs(0)){cout<<"FOUND full split\n";for(int x:best)cout<<x<<' ';cout<<'\n';return 0;}
  if(caphit){cout<<"TIMEOUT at mask "<<mask<<" nodes "<<nodes<<'\n';return 0;}
 }
 cout<<"EXHAUSTED limit "<<limit<<" masks "<<(1<<missing.size())<<" nodes "<<nodes<<" prunes "<<prunes<<" leaves "<<leaves<<'\n';
}
