// Independent multiset coverage verifier; no planarity library.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <sstream>
#include <vector>
using namespace std;
using Row=vector<int>;
map<int,vector<Row>> obstruction;
map<int,set<Row>> pending;
int root[2][5],F[32][32],C[2][32][32],cap[32],load[2][32],cnt[32];
long long total,covered,listed;int m;
int findroot(int p,int v){while(root[p][v]!=v)v=root[p][v];return v;}
bool same(int p,int a,int b){if(p){a^=31;b^=31;}for(int i=0;i<5;i++)for(int j=0;j<5;j++)if((a>>i&1)&&(b>>j&1)&&findroot(p,i)==findroot(p,j))return true;return false;}
void leaf(){total++;Row s;for(int a=0;a<32;a++)for(int k=0;k<cnt[a];k++)s.push_back(a);assert(s.size()==9);if(pending[m].erase(s)){listed++;return;}for(auto& o:obstruction[m])if(includes(s.begin(),s.end(),o.begin(),o.end())){covered++;return;}cerr<<"UNCOVERED "<<m<<"\n";abort();}
void rec(int lo,int left,int e){if(!left){leaf();return;}for(int a=lo;a<32;a++){int earlier=0;for(int x=0;x<a;x++)earlier+=cnt[x]*F[a][x];int mx=left;for(int p=0;p<2;p++)for(int s=0;s<32;s++)if(C[p][s][a])mx=min(mx,(cap[s]-load[p][s])/C[p][s][a]);for(int k=1;k<=mx;k++){int ne=e+k*earlier+k*(k-1)/2*F[a][a];if(ne>22)break;cnt[a]=k;for(int p=0;p<2;p++)for(int s=0;s<32;s++)load[p][s]+=k*C[p][s][a];rec(a+1,left-k,ne);for(int p=0;p<2;p++)for(int s=0;s<32;s++)load[p][s]-=k*C[p][s][a];}cnt[a]=0;}}
int main(int argc,char**argv){assert(argc==2);ifstream in(argv[1]);assert(in);string line;while(getline(in,line)){istringstream is(line);char tag;int mm,p,a;is>>tag>>mm;Row s;if(tag=='O'){is>>p;assert(p==0||p==1);}else assert(tag=='B');while(is>>a){assert(0<=a&&a<32);s.push_back(a);}assert(is_sorted(s.begin(),s.end()));if(tag=='O'){assert(!s.empty()&&s.size()<=9);obstruction[mm].push_back(s);}else{assert(s.size()==9);assert(pending[mm].insert(s).second);}}for(int mm:{0,1,3,5}){m=mm;for(int p=0;p<2;p++)iota(root[p],root[p]+5,0);for(int i=0;i<5;i++){int p=(m>>i&1)?0:1;root[p][findroot(p,i)]=findroot(p,(i+1)%5);}for(int a=0;a<32;a++)for(int b=0;b<32;b++)F[a][b]=same(0,a,b)&&same(1,a,b);for(int s=0;s<32;s++){cap[s]=max(0,2*__builtin_popcount((unsigned)s)-4);for(int p=0;p<2;p++)for(int a=0;a<32;a++)C[p][s][a]=max(0,__builtin_popcount((unsigned)(s&(p?(a^31):a)))-2);}total=covered=listed=0;rec(0,9,0);assert(pending[m].empty());cout<<m<<" total="<<total<<" obstruction-covered="<<covered<<" listed="<<listed<<"\n";}}
