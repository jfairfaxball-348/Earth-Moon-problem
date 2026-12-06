#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <chrono>
#include <unordered_map>
#include <sstream>
using namespace std;
int w,n,m,tar, lim[8],cur[8],row[6],external[8],all;
long long bodies,leaf,non6,edgecrit,dominated;
bool prune=false; std::vector<int> validrow[9];
const vector<int>* cert=nullptr;long long forest_pruned=0;
vector<int> bysz[9];
int bc(int x){return __builtin_popcount((unsigned)x);}
bool extend(int todo, array<int,8> opts, const int A[]){
  if(!todo)return true;
  int u=-1,mv=7;
  for(int q=todo;q;q&=q-1){int x=__builtin_ctz((unsigned)q),g=bc(opts[x]);if(g<mv){u=x;mv=g;if(!g)return false;if(g==1)break;}}
  int left=todo^(1<<u);
  for(int p=opts[u];p;p&=p-1){
    int c=p&-p;auto V=opts;
    for(int q=A[u]&left;q;q&=q-1)V[__builtin_ctz((unsigned)q)]&=~c;
    if(extend(left,V,A))return true;
  }
  return false;
}
bool colour(int x=-1,int y=-1){
  array<int,8> U;U.fill(63);int A[8];copy(external,external+w,A);
  int names[6]={0,1,2,3,4,5};
  if(x>=0 && y<6){assert(x<y);names[y]=x;}
  for(int i=0;i<6;++i){
    int Q=row[i];if(x==i && y>=6)Q&=~(1<<(y-6));
    for(;Q;Q&=Q-1)U[__builtin_ctz((unsigned)Q)]&=~(1<<names[i]);
  }
  if(x>=6){A[x-6]&=~(1<<(y-6));A[y-6]&=~(1<<(x-6));}
  return extend(all,U,A);
}
void leaf0(){
  ++leaf;
  if(cert){
    int low=0;
    for(int u=0;u<w;u++)if(bc(external[u])+cur[u]+(row[5]>>u&1)==6)low|=1<<u;
    bool good=false;
    for(int m:*cert)if((m&low)==m){good=true;break;}
    if(!good){++forest_pruned;return;}
  }
  if(prune){
    int Q[14]={};
    for(int a=0;a<6;++a){
      Q[a]=(63^(1<<a))|(row[a]<<6);
      for(int t=row[a];t;t&=t-1)Q[6+__builtin_ctz((unsigned)t)]|=1<<a;
    }
    for(int a=0;a<w;++a)Q[6+a]|=external[a]<<6;
    for(int a=0;a<n;++a)for(int b=a+1;b<n;++b)
      if(!(Q[a]>>b&1)&&((Q[a]&~Q[b])==0||(Q[b]&~Q[a])==0)){++dominated;return;}
  }
  if(colour())return;
  ++non6;
  for(int a=0;a<n;++a)for(int b=a+1;b<n;++b){
    bool f=(b<6)||(a<6?row[a]>>(b-6)&1:external[a-6]>>(b-6)&1);
    if(f&&!colour(a,b))return;
  }
  ++edgecrit;
  for(int b=0;b<w;++b)cout<<external[b]<<' ';
  for(int x:row)cout<<x<<' ';
  cout<<'\n'<<flush;
}
void go(int k,int lower,int rest){
  int left=6-k;
  if(!left){if(!rest)leaf0();return;}
  if(rest<left||rest>w*left)return;
  int need=0;
  for(int i=0;i<w;++i){need+=max(0,lim[i]-cur[i]);if(cur[i]+left<lim[i]||cur[i]>5)return;}
  if(rest<need)return;
  if(k==5){
    for(int b:validrow[rest])if(b>=lower) {
      bool ok=true;for(int j=0;j<w;++j){int u=cur[j]+(b>>j&1);if(u<lim[j]||u>5){ok=false;break;}}
      if(ok){row[k]=b;leaf0();}
    }
    return;
  }
  int valid=all;for(int i=0;i<w;++i)if(cur[i]>=5)valid^=1<<i;
  int must=0;for(int i=0;i<w;++i)if(cur[i]+left==lim[i])must|=1<<i;
  for(int len=max(1,bc(must));len<=min(w,rest-(left-1));++len)for(int b:validrow[len]){
    if(b<lower||(b&valid)!=b||(b&must)!=must)continue;
    row[k]=b;
    for(int i=0;i<w;++i)cur[i]+=b>>i&1;
    go(k+1,b,rest-len);
    for(int i=0;i<w;++i)cur[i]-=b>>i&1;
  }
}
int main(int argc,char**argv){
  if(argc<4)return 2;
  w=atoi(argv[1]);m=atoi(argv[2]);n=w+6;assert(w==7||w==8);all=(1<<w)-1;
  for(int t=1;t<=all;++t)bysz[bc(t)].push_back(t);
  ifstream f(argv[3]);uint32_t h;
  int start=argc>4?atoi(argv[4]):0,end=argc>5?atoi(argv[5]):0,job=-1;
  prune=(argc>6&&atoi(argv[6]));
  unordered_map<uint32_t,vector<int>> filters;
  if(argc>7){
     ifstream q(argv[7]);if(!q)return 3;
     string line;while(getline(q,line)){istringstream r(line);uint32_t h;if(!(r>>h))continue;int c;while(r>>c)filters[h].push_back(c);}
  }
  auto last=chrono::steady_clock::now();
  while(f>>h){
    ++job;if(job<start)continue;if(end&&job>=end)break;
    if(argc>7){
       auto g=filters.find(h);if(g==filters.end())continue;
       cert=&g->second;
    }
    int compedges=bc((int)h);tar=m-15-w*(w-1)/2+compedges;
    if(tar<6)continue;
    int a0=0;for(int i=0;i<w;++i)external[i]=all^(1<<i);
    for(int i=0;i<w;++i)for(int j=i+1;j<w;++j,++a0)
      if(h>>a0&1){external[i]^=1<<j;external[j]^=1<<i;}
    for(int i=0;i<w;++i)lim[i]=max(0,6-bc(external[i]));
    for(int k=1;k<=w;++k){
      validrow[k].clear();
      for(int b:bysz[k]){
       bool ok=true;
       if(prune)for(int u=0;u<w;++u)if(!(b>>u&1)&&!(external[u]&~b)){ok=false;break;}
       if(ok)validrow[k].push_back(b);
      }
    }
    ++bodies;fill(cur,cur+w,0);go(0,1,tar);
    auto now=chrono::steady_clock::now();
    if(chrono::duration_cast<chrono::seconds>(now-last).count()>=8){
       cerr<<"completed_index "<<job<<" leaves "<<leaf<<" non6 "<<non6<<" edgecritical "<<edgecrit<<'\n';last=now;
    }
  }
  cerr<<"bodies "<<bodies<<" leaves "<<leaf<<" non6 "<<non6<<" edgecritical "<<edgecrit<<" dominated "<<dominated<<" forest_pruned "<<forest_pruned<<" final_body_index "<<job<<'\n';
}
