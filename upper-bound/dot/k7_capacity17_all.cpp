// Exact capacity test for a K7 in a hypothetical order-17 max-degree-8
// 8-critical graph with 64–68 edges. Input complement Q of remaining 10 vertices,
// graph6 (nauty geng -q -d1 -D8 10 9:16). Output unresolved degree profiles only.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <string>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
int bit(int x){return __builtin_ctz((unsigned)x);}
const int N=10, FULL=(1<<N)-1;
struct Graph {
 int a[N]{},f[N]{},qdeg[N]{},e=0;
 vector<array<int,3>> parts;
 int num[N],low[N],cnt;bool ok;vector<pair<int,int>> stk;
 Graph(const string &g){
  assert(g[0]-63==N);int k=0;
  for(int j=1;j<N;j++)for(int i=0;i<j;i++,k++)if(((g[1+k/6]-63)>>(5-k%6))&1){a[i]|=1<<j;a[j]|=1<<i;e++;}
  for(int i=0;i<N;i++){qdeg[i]=pc(a[i]);f[i]=FULL^a[i]^(1<<i);}
 }
 bool hasK8(){
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
   int S=FULL^(1<<i)^(1<<j);bool ind=true;
   for(int k=S;k;k&=k-1)if(a[bit(k)]&S){ind=false;break;}
   if(ind)return true;
  }
  return false;
 }
 void block(int B){
  int n=pc(B);bool clique=true,cycle=n%2==1;
  for(int v=B;v;v&=v-1){int d=pc(f[bit(v)]&B);if(d!=n-1)clique=false;if(d!=2)cycle=false;}
  if(!clique&&!cycle)ok=false;
 }
 void dfs(int v,int pa,int L){
  num[v]=low[v]=++cnt;
  for(int z=f[v]&L;z;z&=z-1){
   int w=bit(z);
   if(w==pa)continue;
   if(!num[w]){
    stk.push_back({v,w});dfs(w,v,L);low[v]=min(low[v],low[w]);
    if(low[w]>=num[v]){
     int B=0;pair<int,int> p;do{p=stk.back();stk.pop_back();B|=(1<<p.first)|(1<<p.second);}while(p!=make_pair(v,w));
     block(B);
    }
   } else if(num[w]<num[v]){stk.push_back({v,w});low[v]=min(low[v],num[w]);}
  }
 }
 bool gallai(int L){
  fill(num,num+N,0);cnt=0;ok=true;stk.clear();
  for(int z=L;z;z&=z-1)if(!num[bit(z)])dfs(bit(z),-1,L);
  return ok;
 }
 void partitions(){
  vector<int> edges,tri,k4;
  for(int S=1;S<=FULL;S++)if(pc(S)>=2&&pc(S)<=4){
   bool cl=true;for(int z=S;z;z&=z-1)if(pc(a[bit(z)]&S)!=pc(S)-1){cl=false;break;}
   if(cl)(pc(S)==2?edges:pc(S)==3?tri:k4).push_back(S);
  }
  for(int a:k4)parts.push_back({a,0,0});
  for(int a:tri)for(int b:edges)if(!(a&b))parts.push_back({a,b,0});
  for(int i=0;i<(int)edges.size();i++)for(int j=i+1;j<(int)edges.size();j++)if(!(edges[i]&edges[j]))
   for(int k=j+1;k<(int)edges.size();k++)if(!(edges[k]&(edges[i]|edges[j])))parts.push_back({edges[i],edges[j],edges[k]});
 }
 bool safe(int C,const int c[N]) {
  // Each of seven colors is forbidden on at most 2 vertices. Hall failure
  // needs one part with >=7 incidences or two with >=6 each (C>=13,
  // since six rows use two cells and the remaining row uses at least one).
  for(auto p:parts){
   int big=0,used=0;bool good=true;
   for(int S:p)if(S){int x=0;used|=S;for(int z=S;z;z&=z-1)x+=c[bit(z)];
    if(x>=7){good=false;break;}if(x>=6)big++;}
   if(!good)continue;
   for(int z=FULL^used;z;z&=z-1)if(c[bit(z)]>=6)big++;
   if(C<13||big<=1)return true;
  }
  return false;
 }
};
int main(){
 string g;long long tested=0,graphs=0,degrees=0,gallaiBad=0,good=0,unresolved=0;
 while(cin>>g){
  tested++;Graph q(g);
  if(q.hasK8())continue;
  q.partitions();bool output=false;
  for(int ef:{64,65,66,67,68}){
   int C=ef-66+q.e;int n8=ef-46-q.e;
   if(C<7||C>14||n8<0||n8>N)continue;
   for(int D=0;D<=FULL;D++)if(pc(D)==n8){
    int c[N];bool ok=true;
    for(int i=0;i<N;i++){c[i]=q.qdeg[i]-2+(D>>i&1);if(c[i]<0||c[i]>6){ok=false;break;}}
    if(!ok)continue;
    degrees++;
    if(!q.gallai(FULL^D)){gallaiBad++;continue;}
    if(q.safe(C,c)){good++;continue;}
    unresolved++;output=true;
    cout<<g<<" "<<ef<<" "<<D<<" "<<C<<"\n";
   }
  }
  if(output)graphs++;
 }
 cerr<<"graphs="<<tested<<" degree_profiles="<<degrees<<" gallai_excluded="<<gallaiBad<<" hall_safe="<<good<<" unresolved_profiles="<<unresolved<<" unresolved_graphs="<<graphs<<"\n";
}
