// Order 19 (e=72..76), Q on 12 vertices. Input geng -q -d3 -D10 12 22:29.
// Uniform Hall matching of five pairs, then exact degree-profile search.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
#include <string>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
int bit(int x){return __builtin_ctz((unsigned)x);}
const int N=13, FULL=(1<<N)-1;
long long uniformSafe=0, k8graphs=0, noProfile=0;
struct Graph {
 int a[N]{},f[N]{},qdeg[N]{},e=0;
 vector<int> cliques[N];
 int num[N],low[N],cnt;bool ok;vector<pair<int,int>> stk;
 Graph(const string &g){
  assert(g[0]-63==N);int k=0;
  for(int j=1;j<N;j++)for(int i=0;i<j;i++,k++)if(((g[1+k/6]-63)>>(5-k%6))&1){a[i]|=1<<j;a[j]|=1<<i;e++;}
  for(int i=0;i<N;i++){qdeg[i]=pc(a[i]);f[i]=FULL^a[i]^(1<<i);}
 }
 bool vc(int S,int k){
  int v=-1,w=-1;for(int z=S;z;z&=z-1)if(a[bit(z)]&S){v=bit(z);w=bit(a[v]&S);break;}
  if(v<0)return true;if(!k)return false;return vc(S^(1<<v),k-1)||vc(S^(1<<w),k-1);
 }
 bool hasK8(){return vc(FULL,5);}
 // Four disjoint compatible Q edges and three singletons; all pairs weight <=5.
 // At most one singleton has weight six. This suffices for all Csum values.
 bool match4(int S,int k,int skip,const int adj[N]){
  if(!k)return true;if(pc(S)<2*k)return false;
  int v=-1,best=99;for(int z=S;z;z&=z-1){int b=bit(z),d=pc(adj[b]&S);if(d<best){best=d;v=b;if(!d)break;}}
  int R=S^(1<<v);
  for(int z=adj[v]&R;z;z&=z-1)if(match4(R^(z&-z),k-1,skip,adj))return true;
  return skip>0&&match4(R,k,skip-1,adj);
 }
 bool uniform(){
  int w[N],adj[N]{},big=0;
  for(int i=0;i<N;i++){w[i]=min(6,qdeg[i]-4);big+=w[i]>=6;}
  if(e>=36&&big>1)return false;
  for(int i=0;i<N;i++)for(int z=a[i];z;z&=z-1){int j=bit(z);if(w[i]+w[j]<=(e<=35?6:5))adj[i]|=1<<j;}
  return match4(FULL,6,1,adj);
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
  for(int S=1;S<=FULL;S++)if(pc(S)<=7){bool yes=true;for(int z=S;z;z&=z-1)if(pc(a[bit(z)]&S)!=pc(S)-1){yes=false;break;}if(yes)cliques[bit(S)].push_back(S);}
  for(auto &v:cliques)sort(v.begin(),v.end(),[](int x,int y){return pc(x)>pc(y);});
 }
 int wt[1<<N];signed char memo[1<<N][8][2];
 bool cover(int S,int p,int big,bool tight){
  if(!S)return p==0;if(!p||pc(S)<p||pc(S)>p+6)return false;
  auto &v=memo[S][p][big];if(v>=0)return v;
  for(int R:cliques[bit(S)])if((R&S)==R){int w=wt[R],nb=big+(tight&&w==6);if(w<=6&&nb<=1&&cover(S^R,p-1,nb,tight)){v=1;return true;}}
  v=0;return false;
 }
 bool safe(int C,const int c[N]){
  for(int S=1;S<=FULL;S++)wt[S]=wt[S&(S-1)]+c[bit(S)];
  fill(&memo[0][0][0],&memo[0][0][0]+(1<<N)*8*2,-1);
  return cover(FULL,7,0,C>=13);
 }
};
int main(){
 string g;long long tested=0,graphs=0,degrees=0,gallaiBad=0,good=0,unresolved=0;
 while(cin>>g){
  tested++;Graph q(g);
  if(q.uniform()){uniformSafe++;continue;}
  if(q.hasK8()){k8graphs++;continue;}
  int forced=0,forbidden=0;for(int i=0;i<N;i++){if(q.qdeg[i]==4)forced|=1<<i;if(q.qdeg[i]==11)forbidden|=1<<i;}
  int optional=FULL^(forced|forbidden);q.partitions();bool output=false;
  for(int ef:{76}){
   int C=ef-99+q.e;int n8=ef-34-q.e;
   if(C<7||C>14||n8<0||n8>N)continue;
   for(int sub=optional;;sub=(sub-1)&optional){int D=sub|forced;if(pc(D)==n8){
    int c[N];bool ok=true;
    for(int i=0;i<N;i++){c[i]=q.qdeg[i]-5+(D>>i&1);if(c[i]<0||c[i]>6){ok=false;break;}}
    assert(ok);
    degrees++;
    if(!q.gallai(FULL^D))gallaiBad++;
    else if(q.safe(C,c))good++;
    else {unresolved++;output=true;cout<<g<<" "<<ef<<" "<<D<<" "<<C<<"\n";}
   }if(!sub)break;}
  }
  if(output)graphs++;
 }
 cerr<<"graphs="<<tested<<" uniform_safe_graphs="<<uniformSafe<<" K8_in_S_graphs="<<k8graphs<<" degree_profiles="<<degrees<<" gallai_excluded="<<gallaiBad<<" hall_safe="<<good<<" unresolved_profiles="<<unresolved<<" unresolved_graphs="<<graphs<<"\n";
}
