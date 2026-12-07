#include <boost/graph/adjacency_list.hpp>
#include <boost/graph/boyer_myrvold_planar_test.hpp>
#include <iostream>
#include <vector>
#include <set>
using namespace std; using namespace boost;
using G=adjacency_list<vecS,vecS,undirectedS,no_property,property<edge_index_t,int>>;
using ED=graph_traits<G>::edge_descriptor;
using P=pair<int,int>;
int main(){int n,m,k,mode;cin>>n>>m>>mode;vector<P>E(m);for(auto&p:E)cin>>p.first>>p.second;cin>>k;while(k--){int u,v;cin>>u>>v;G g(n);for(int i=0;i<m;i++){auto ed=add_edge(E[i].first,E[i].second,g).first;put(edge_index,g,ed,i);}auto ed=add_edge(u,v,g).first;put(edge_index,g,ed,m);vector<ED> obs;bool ok=boyer_myrvold_planarity_test(boyer_myrvold_params::graph=g,boyer_myrvold_params::kuratowski_subgraph=back_inserter(obs));if(ok){cout<<"A "<<u<<' '<<v<<'\n';continue;}if(mode==0)continue;set<int> idx;for(auto x:obs)idx.insert(get(edge_index,g,x));for(int i:idx){if(i==m||(mode==2&&E[i].second==100))continue;G h(n);for(int t=0;t<m;t++)if(t!=i)add_edge(E[t].first,E[t].second,h);add_edge(u,v,h);if(boyer_myrvold_planarity_test(h))cout<<"R "<<u<<' '<<v<<' '<<E[i].first<<' '<<E[i].second<<'\n';}}}
