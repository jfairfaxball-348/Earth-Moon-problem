// Independent replay of order-17 K7 capacity filter. Block decomposition
// by articulation deletion (not Tarjan); partitions by recursive clique cover
// (not list of matching/triangle/K4 patterns). Same graph6 input.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
int pc(int a){return __builtin_popcount((unsigned)a);}
int low(int a){return __builtin_ctz((unsigned)a);}
#ifndef ORDER
#define ORDER 17
#endif
const int N=12,ALL=(1<<N)-1;long long uniformSafe=0,k8graphs=0;
struct Check{
 int a[N]{},b[N]{},q=0;int c[N]{},weights[4096]{};
 signed char mem[4096][8][2];
 vector<int> cliques[N];
 Check(string g){
  int k=0;for(int j=1;j<N;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){a[i]|=1<<j;a[j]|=1<<i;q++;}
  for(int i=0;i<N;i++)b[i]=ALL^a[i]^(1<<i);
 }
 vector<int> goodEdges;
 bool match(int start,int mask,int k){if(!k)return true;for(int i=start;i<(int)goodEdges.size();i++)if(!(goodEdges[i]&mask)&&match(i+1,mask|goodEdges[i],k-1))return true;return false;}
 bool uniform(){int w[N],cnt=0;for(int i=0;i<N;i++){w[i]=min(6,pc(a[i])-3);cnt+=w[i]>=6;}if(cnt>1)return false;for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)if((a[i]>>j&1)&&w[i]+w[j]<=5)goodEdges.push_back((1<<i)|(1<<j));return match(0,0,5);}
 void initcliques(){for(int S=1;S<=ALL;S++)if(pc(S)<=6){
   bool yes=true;for(int z=S;z;z&=z-1)if(pc(a[low(z)]&S)!=pc(S)-1){yes=false;break;}
   if(yes)cliques[low(S)].push_back(S);
  }
  for(auto &v:cliques)sort(v.begin(),v.end(),[](int x,int y){return pc(x)>pc(y);});
 }
 bool has8(){for(int S=0;S<=ALL;S++)if(pc(S)==8){bool yes=true;for(int z=S;z;z&=z-1)if(a[low(z)]&S){yes=false;break;}if(yes)return true;}return false;}
 vector<int> components(int S){
  vector<int> out;
  while(S){int now=S&-S,old=0;while(now!=old){old=now;for(int z=old;z;z&=z-1)now|=b[low(z)]&S;}out.push_back(now);S^=now;}return out;
 }
 bool gallai(int S){
  if(pc(S)<=2)return true;
  auto comps=components(S);if(comps.size()>1){for(int U:comps)if(!gallai(U))return false;return true;}
  for(int z=S;z;z&=z-1){
   int v=z&-z;auto comps2=components(S^v);
   if(comps2.size()>1){for(int U:comps2)if(!gallai(U|v))return false;return true;}
  }
  bool clique=true,cycle=pc(S)%2==1;
  for(int z=S;z;z&=z-1){int d=pc(b[low(z)]&S);if(d!=pc(S)-1)clique=false;if(d!=2)cycle=false;}
  return clique||cycle;
 }
 bool cover(int S,int p,int big,bool twocells){
  if(pc(S)<p||pc(S)>6*p)return false;
  if(!S)return p==0;
  if(!p)return false;
  auto &v=mem[S][p][big];if(v!=-1)return v;
  for(int R:cliques[low(S)])if((R&S)==R){
   int w=weights[R];if(w>6)continue;
   int nb=big+(twocells&&w==6);
   if(nb<=1&&cover(S^R,p-1,nb,twocells)){v=1;return true;}
  }
  v=0;return false;
 }
 bool check(int C){
  for(int S=1;S<=ALL;S++)weights[S]=weights[S&(S-1)]+c[low(S)];
  fill(&mem[0][0][0],&mem[0][0][0]+4096*8*2,-1);
  return cover(ALL,7,0,C>=13);
 }
};
int main(){string g;long long graphs=0,total=0,bad=0,safe=0,unres=0,ng=0;
 while(cin>>g){graphs++;Check v(g);if(v.uniform()){uniformSafe++;continue;}if(v.has8()){k8graphs++;continue;}v.initcliques();bool printed=false;
  for(int ef=72;ef<=76;ef++){
   int base=21+N*(N-1)/2;int C=ef-base+v.q,d=ef-base-v.q-N*(8-N);if(C<7||C>14||d<0||d>N)continue;
   for(int D=0;D<=ALL;D++)if(pc(D)==d){
    bool valid=true;int sum=0;for(int i=0;i<N;i++){v.c[i]=pc(v.a[i])+8-N+(D>>i&1);sum+=v.c[i];if(v.c[i]<0||v.c[i]>6)valid=false;}
    if(!valid)continue;assert(sum==C);total++;
    if(!v.gallai(ALL^D)){bad++;continue;}
    if(v.check(C)){safe++;continue;}
    unres++;printed=true;cout<<g<<" "<<ef<<" "<<D<<" "<<C<<"\n";
   }
  }
  if(printed)ng++;
 }
 cerr<<"graphs="<<graphs<<" uniform_safe_graphs="<<uniformSafe<<" K8_in_S_graphs="<<k8graphs<<" degree_profiles="<<total<<" gallai_excluded="<<bad<<" hall_safe="<<safe<<" unresolved_profiles="<<unres<<" unresolved_graphs="<<ng<<"\n";
}
