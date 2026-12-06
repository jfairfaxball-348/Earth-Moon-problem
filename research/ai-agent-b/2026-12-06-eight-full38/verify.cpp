#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <unordered_set>
#include <vector>
using namespace std;
static uint64_t clash[40][40][96],mask[96];
static bool adj[40][40];
int main(int argc,char**argv){
 if(argc!=2)return 2;
 ifstream in(argv[1]);
 int n,k,m,p,r;
 if(!(in>>n>>k>>m>>p>>r)||n!=38||k!=8||m!=193||p<1||p>6144||r<0)return 3;
 for(int i=0,u,v;i<m;i++){
  if(!(in>>u>>v)||u<0||u>=v||v>=n||adj[u][v])return 4;
  adj[u][v]=adj[v][u]=true;
 }
 int W=(p+63)/64;
 for(int j=0;j<p;j++){
  int c[40];for(int u=0;u<n;u++)if(!(in>>c[u])||c[u]<0||c[u]>=9)return 5;
  mask[j/64]|=uint64_t(1)<<(j%64);
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if(c[u]==c[v]){
   if(adj[u][v])return 6;
   clash[u][v][j/64]|=uint64_t(1)<<(j%64);
  }
 }
 unordered_set<uint64_t> expected;expected.reserve(r*2);
 for(int i=0;i<r;i++){
  uint64_t S=0,C=0;int u[9];
  for(int j=0,v;j<k;j++){
   if(!(in>>v)||v<0||v>=n||(S&(uint64_t(1)<<v)))return 7;
   S|=uint64_t(1)<<v;
  }
  if(!expected.insert(S).second)return 8;
  for(int j=0;j<9;j++){
   if(!(in>>u[j])||u[j]<0||u[j]>=n||(C&(uint64_t(1)<<u[j])))return 9;
   C|=uint64_t(1)<<u[j];
  }
  for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)if(!adj[u[a]][u[b]]&&(!(S&(uint64_t(1)<<u[a]))||!(S&(uint64_t(1)<<u[b]))))return 10;
 }
 int extra;if(in>>extra)return 11;
 int x[8]={0,1,2,3,4,5,6,7};uint64_t seen=0,rainbow=0,obstructed=0;
 while(true){
  ++seen;bool has=false;
  for(int w=0;w<W&&!has;w++){
   uint64_t f=0;
   for(int j=1;j<8;j++)for(int i=0;i<j;i++)f|=clash[x[i]][x[j]][w];
   has=(f!=mask[w]);
  }
  if(has)++rainbow;
  else{
   uint64_t S=0;for(int v:x)S|=uint64_t(1)<<v;
   if(expected.erase(S)!=1)return 12;
   ++obstructed;
  }
  int j=7;while(j>=0&&x[j]==n-8+j)--j;
  if(j<0)break;
  ++x[j];for(int z=j+1;z<8;z++)x[z]=x[z-1]+1;
 }
 if(!expected.empty()||seen!=48903492||obstructed!=static_cast<uint64_t>(r)||rainbow+obstructed!=seen)return 13;
 cout<<"verified "<<seen<<" rainbow "<<rainbow<<" K9 "<<obstructed<<" palettes "<<p<<"\n";
}
