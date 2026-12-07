#include <boost/graph/adjacency_list.hpp>
#include <boost/graph/boyer_myrvold_planar_test.hpp>
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <vector>
#include <unordered_set>
using namespace std;using namespace boost;
using G=adjacency_list<vecS,vecS,undirectedS,no_property,property<edge_index_t,int>>;
using ED=graph_traits<G>::edge_descriptor;using P=pair<int,int>;
vector<P>A,B,S;int n,cap,w=-1;long nodes=0,pruned=0;bool capped=false;std::unordered_set<uint64_t>seen;
chrono::steady_clock::time_point start;
bool plan(const vector<P>&e,vector<int>*ob=nullptr){G g(n);for(int i=0;i<(int)e.size();i++){auto x=add_edge(e[i].first,e[i].second,g).first;put(edge_index,g,x,i);}if(!ob)return boyer_myrvold_planarity_test(g);vector<ED>K;bool ok=boyer_myrvold_planarity_test(boyer_myrvold_params::graph=g,boyer_myrvold_params::kuratowski_subgraph=back_inserter(K));if(!ok)for(auto x:K)ob->push_back(get(edge_index,g,x));return ok;}
bool dfs(uint64_t mask){if(!seen.insert(mask).second)return false;nodes++;if(nodes>cap||chrono::duration<double>(chrono::steady_clock::now()-start).count()>6.0){capped=true;return false;}
vector<P>p=A,q=S;vector<int>id(S.size(),-1);for(int i=0;i<(int)B.size();i++){if(mask>>i&1)p.push_back(B[i]);else{q.push_back(B[i]);id.push_back(i);}}
int limit=w<0?3*(n-1)-6:3*(n-2)-6;
if(p.size()>limit||!plan(p)){pruned++;return false;}vector<int>ob;if(plan(q,&ob)){cout<<"FOUND "<<nodes<<" "<<p.size()<<" "<<q.size()<<"\n";for(int i=0;i<(int)B.size();i++)if(mask>>i&1)cout<<B[i].first<<" "<<B[i].second<<"\n";return true;}
if(p.size()==limit)return false;
for(int i:ob){int k=id[i];if(k<0||(w>=0&&(B[k].first==w||B[k].second==w)))continue;if(dfs(mask|(uint64_t(1)<<k)))return true;if(capped)return false;}return false;}
int main(){int a,b,s;cin>>n>>a>>b>>s>>cap;A.resize(a);B.resize(b);S.resize(s);for(auto&e:A)cin>>e.first>>e.second;for(auto&e:B)cin>>e.first>>e.second;for(auto&e:S)cin>>e.first>>e.second;cin>>w;start=chrono::steady_clock::now();bool found=dfs(0);if(!found)cout<<(capped?"CAPPED":"EXHAUSTED")<<" "<<nodes<<" "<<pruned<<"\n";}
