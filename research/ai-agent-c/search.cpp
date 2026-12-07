#include <boost/graph/adjacency_list.hpp>
#include <boost/graph/boyer_myrvold_planar_test.hpp>
#include <bits/stdc++.h>
using namespace std; using namespace boost;
using G=adjacency_list<vecS,vecS,undirectedS,no_property,property<edge_index_t,int>>;using ED=graph_traits<G>::edge_descriptor;
int n,m;vector<pair<int,int>> E;vector<int> base,best;mt19937 rng;long long tests=0;
vector<int> obstruction(const vector<int>&s,int p){G g(n);vector<int> ids;for(int i=0;i<m;i++)if(s[i]==p){auto e=add_edge(E[i].first,E[i].second,g).first;put(edge_index,g,e,ids.size());ids.push_back(i);}vector<ED> k;++tests;bool ok=boyer_myrvold_planarity_test(boyer_myrvold_params::graph=g,boyer_myrvold_params::kuratowski_subgraph=back_inserter(k));vector<int> out;if(!ok)for(auto e:k)out.push_back(ids[get(edge_index,g,e)]);return out;}
void save(vector<int> s,string path){ofstream f(path);for(int i=0;i<m;i++)f<<E[i].first<<' '<<E[i].second<<' '<<s[i]<<'\n';}
int countmiss(const vector<int>&s){return count(s.begin(),s.end(),2);}
int main(int argc,char**argv){int seed=atoi(argv[1]),steps=atoi(argv[2]);rng.seed(seed);cin>>n>>m;for(int i=0,u,v,p;i<m;i++){cin>>u>>v>>p;E.emplace_back(u,v);base.push_back(p);}best=base;int bm=countmiss(best);vector<int>s=base; vector<int>age(m,-1000);int last=0; for(int t=0;t<steps;t++){if(t-last>2500){s=best;last=t;fill(age.begin(),age.end(),-1000);for(int j=0;j<3+(rng()%8);j++){int e=rng()%m;s[e]=2;}}
 vector<int> miss;for(int i=0;i<m;i++)if(s[i]==2)miss.push_back(i);if(miss.empty())break;int e=miss[rng()%miss.size()];int p=rng()%2; auto q=s; q[e]=p;auto k=obstruction(q,p);if(k.empty()){s=q;}else{
 int b=-1;shuffle(k.begin(),k.end(),rng);int tries=0;for(int f:k)if(f!=e && ++tries<=5){q=s;q[e]=p;q[f]=2;if(!obstruction(q,p).empty())continue;q[f]=1-p;auto k2=obstruction(q,1-p);if(k2.empty()){b=f;break;}q[f]=2;if(b==-1 && (t-age[f]>12 || rng()%8==0))b=f;}
 if(b==-1)continue;q=s;q[e]=p;q[b]=2;if(!obstruction(q,p).empty())continue; q[b]=1-p;auto k2=obstruction(q,1-p);if(!k2.empty()){q[b]=2;if(rng()%3==0){shuffle(k2.begin(),k2.end(),rng);for(int h:k2)if(h!=b && t-age[h]>8){q[b]=1-p;q[h]=2;if(obstruction(q,1-p).empty()){age[h]=t;break;}q[h]=1-p;q[b]=2;}}}s=q;age[e]=t;age[b]=t;}
 int a=countmiss(s);if(a<bm){bm=a;best=s;last=t;cerr<<"seed "<<seed<<" step "<<t<<" missing "<<bm<<" tests "<<tests<<endl;save(best,"best-"+to_string(seed)+".txt");if(!bm)break;}if(a>bm+8){s=best;}}
 cerr<<"done "<<seed<<" missing "<<bm<<" tests "<<tests<<endl;return 0;}
