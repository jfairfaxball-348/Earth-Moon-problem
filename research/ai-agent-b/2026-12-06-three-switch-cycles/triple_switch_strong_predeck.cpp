#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
using U=uint32_t;
struct E{int u,v;};
U adj[22]{};
vector<char> ok[7];
vector<U> cy[7];
int bitindex(int k,int u,int v){if(u>v)swap(u,v);int x=0;for(int a=0;a<u;a++)x+=k-1-a;return x+v-u-1;}
void init(int k){
  vector<int> a(k);for(int i=0;i<k;i++)a[i]=i;
  do{for(int r=3;r<=k;r++){U z=0;for(int j=0;j<r;j++)z|=1u<<bitindex(k,a[j],a[(j+1)%r]);cy[k].push_back(z);}}while(next_permutation(a.begin(),a.end()));
  auto &C=cy[k];sort(C.begin(),C.end());C.erase(unique(C.begin(),C.end()),C.end());
  const int d=k*(k-1)/2,N=1<<d;
  ok[k].assign(N,0);
  for(size_t i=0;i<C.size();i++)for(size_t j=i+1;j<C.size();j++)if(!(C[i]&C[j]))ok[k][C[i]|C[j]]=1;
  for(int b=0;b<d;b++)for(int j=0;j<N;j++)if((j>>b&1)&&ok[k][j^(1<<b)])ok[k][j]=1;
}
int main(int argc,char**argv){
 if(argc!=2)return 1;
 for(int k=5;k<=6;k++)init(k);
 int n,m,x,y;U side;cin>>n>>m>>x>>y>>side;if(n!=21||m!=99)return 2;
 for(int i=0;i<m;i++){int u,v;cin>>u>>v;adj[u]|=1u<<v;adj[v]|=1u<<u;}
 for(int u=0;u<n;u++){adj[u]|=1u<<n;adj[n]|=1u<<u;}
 auto crosses=[&](E e){return e.u!=x&&e.v!=x&&e.u!=y&&e.v!=y&&(((side>>e.u)^(side>>e.v))&1);};
 vector<E>A,old;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if(!(adj[u]>>v&1))A.push_back({u,v});else old.push_back({u,v});
 for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if(crosses({u,v})&&(adj[u]>>v&1))return 3;
 auto link=[&](E e,bool b){if(b){adj[e.u]|=1u<<e.v;adj[e.v]|=1u<<e.u;}else{adj[e.u]&=~(1u<<e.v);adj[e.v]&=~(1u<<e.u);}};
 auto S0=(1u<<x)|(1u<<y)|(1u<<n);long long fails[7]{},retained=0,visited=0,newthin=0,tooMany=0,mandatoryHist[4]{};
 ofstream out(argv[1]);
 for(int i=0;i<int(A.size());i++)for(int j=i+1;j<int(A.size());j++)for(int t=j+1;t<int(A.size());t++){
    ++visited;array<E,3> L={A[i],A[j],A[t]};vector<E>C;for(E e:L)if(crosses(e))C.push_back(e);
    if(C.size()<2){fails[3+C.size()]++;continue;}
    for(E e:L)link(e,true);
    int fail=0;
    for(int mask=0;mask<(1<<C.size());mask++){
       U s=S0;
       for(int q=0;q<int(C.size());q++)s|=1u<<((mask>>q&1)?C[q].u:C[q].v);
       int k=__builtin_popcount(s);if(k<5){fail=k;break;}
       int e0=0,b=0;
       for(U v=s;v;v&=v-1){int u=__builtin_ctz(v);for(U w=v&(v-1);w;w&=w-1){int z=__builtin_ctz(w);if(adj[u]>>z&1)e0|=1<<b;b++;}}
       if(!ok[k][e0]){fail=k;break;}
    }
    vector<E> must;
    bool thin=false;
    if(!fail){
       for(E e:L)if(__builtin_popcount(adj[e.u]&adj[e.v])<2){thin=true;break;}
       if(!thin){
          for(E e:old)if(__builtin_popcount(adj[e.u]&adj[e.v])<2)must.push_back(e);
       }
    }
    for(E e:L)link(e,false);
    if(fail)fails[fail]++;
    else if(thin)++newthin;
    else if(must.size()>3)++tooMany;
    else{
       mandatoryHist[must.size()]++;++retained;for(E e:L)out<<e.u<<" "<<e.v<<" ";
       out<<must.size();for(E e:must)out<<" "<<e.u<<" "<<e.v;out<<"\n";
    }
 }
 cout<<"{\"visited\":"<<visited<<",\"cut3\":"<<fails[3]<<",\"cut4\":"<<fails[4]<<",\"cut5\":"<<fails[5]<<",\"cut6\":"<<fails[6]<<",\"new_edge_thin\":"<<newthin<<",\"too_many_old_thin\":"<<tooMany<<",\"mandatory_counts\":["<<mandatoryHist[0]<<","<<mandatoryHist[1]<<","<<mandatoryHist[2]<<","<<mandatoryHist[3]<<"],\"retained\":"<<retained<<"}\n";
 return 0;
}
