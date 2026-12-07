#include <bits/stdc++.h>
using namespace std;
using Mask=__uint128_t;
struct Key {uint64_t a,b; bool operator==(const Key& x)const{return a==x.a&&b==x.b;}};
struct Hash{size_t operator()(const Key& x)const{return x.a*0xa0761d6478bd642fULL ^ (x.b*0xe7037ed1a0b428dbULL);}};
struct Tri{vector<array<int,3>> f;};
int ps[13][13];
Key ky(Mask a){return {uint64_t(a),uint64_t(a>>64)};}
Mask canon(const Tri& t,int n){
 int deg[13]={};int pos[13][13][13];
 memset(pos,-1,sizeof(pos));
 int link[13][13][2],cnt[13][13]={};
 for(int i=0;i<(int)t.f.size();i++){
  auto O=t.f[i];sort(O.begin(),O.end());pos[O[0]][O[1]][O[2]]=i;
  for(int j=0;j<3;j++){
   int a=O[j],b=O[(j+1)%3],c=O[(j+2)%3];link[a][b][cnt[a][b]++]=c;link[b][a][cnt[b][a]++]=c;
  }
 }
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)deg[i]+=(cnt[i][j]>0);
 array<int,3> bestroot={1000,1000,1000};
 for(auto f:t.f)for(int r=0;r<3;r++)for(int s:{1,2}){
  array<int,3> x={deg[f[r]],deg[f[(r+s)%3]],deg[f[(r+2*s)%3]]};bestroot=min(bestroot,x);
 }
 Mask best=~Mask(0);
 for(auto f:t.f)for(int r=0;r<3;r++)for(int s:{1,2}){
  int u=f[r],v=f[(r+s)%3],w=f[(r+2*s)%3];
  if(array<int,3>{deg[u],deg[v],deg[w]}!=bestroot)continue;
  int I[13],i0=3;fill(I,I+13,-1);I[u]=0;I[v]=1;I[w]=2;
  array<int,3> que[25];que[0]={u,v,w};int end=1;unsigned seen=0;
  auto mark=[&](int a,int b,int c){
   array<int,3> H={a,b,c};sort(H.begin(),H.end());int x=pos[H[0]][H[1]][H[2]];
   assert(x>=0);unsigned bit=1U<<x;
   if(seen&bit)return false;
   seen|=bit;return true;
  };
  mark(u,v,w);
  for(int j=0;j<end;j++){
   auto A=que[j];
   for(int h=0;h<3;h++){
    int a=A[h],b=A[(h+1)%3],c=A[(h+2)%3];
    assert(cnt[a][b]==2);
    int k=link[a][b][0]==c?link[a][b][1]:link[a][b][0];
    if(I[k]<0)I[k]=i0++;
    if(mark(a,b,k)){que[end++]={b,a,k};}
   }
  }
  assert(end==(int)t.f.size()&&i0==n);
  Mask z=0;
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(cnt[a][b])z|=Mask(1)<<ps[min(I[a],I[b])][max(I[a],I[b])];
  best=min(best,z);
 }
 return best;
}
vector<Tri> extend(const vector<Tri>& A,int n){
 unordered_set<Key,Hash> seen;vector<Tri> out;
 for(const Tri& t:A){
  int m=t.f.size();vector<int> G[25];int occur[13][13][2],cnt[13][13]={};
  for(int i=0;i<m;i++){
   auto X=t.f[i];sort(X.begin(),X.end());
   for(int a=0;a<3;a++)for(int b=a+1;b<3;b++){
    int u=X[a],v=X[b];occur[u][v][cnt[u][v]++]=i;
   }
  }
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)if(cnt[a][b]==2){int u=occur[a][b][0],v=occur[a][b][1];G[u].push_back(v);G[v].push_back(u);}
  unordered_set<unsigned> m0;
  for(int i=0;i<m;i++){
   unsigned z=1U<<i;m0.insert(z);for(int j:G[i])m0.insert(z|(1U<<j));
   for(int j:G[i])for(int k:G[i])if(j<k)m0.insert(z|(1U<<j)|(1U<<k));
  }
  for(unsigned mm:m0){
   int r=__builtin_popcount(mm),cc[13][13]={},dv[13]={};vector<pair<int,int>> B;
   Tri a;
   for(int j=0;j<m;j++){
    if(!(mm&(1U<<j))){a.f.push_back(t.f[j]);continue;}
    auto X=t.f[j];sort(X.begin(),X.end());
    for(int i=0;i<3;i++)for(int k=i+1;k<3;k++)cc[X[i]][X[k]]++;
   }
   int inner=0;
   for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){
    if(cc[u][v]==2)inner++;
    else if(cc[u][v]==1){B.emplace_back(u,v);dv[u]++;dv[v]++;}
   }
   if(inner!=r-1||(int)B.size()!=r+2)continue;
   bool ok=true;
   for(int u=0;u<n;u++)if(dv[u]!=0&&dv[u]!=2)ok=false;
   if(!ok)continue;
   for(auto [u,v]:B)a.f.push_back({u,v,n});
   Key key=ky(canon(a,n+1));
   if(seen.insert(key).second)out.push_back(move(a));
  }
 }
 return out;
}
long long checks=0,tri_checked=0,shallow=0;int adj[12],H[12],D[12];
bool investigate(const Tri& t){
 fill(adj,adj+12,0);
 for(auto a:t.f)for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){adj[a[i]]|=1<<a[j];adj[a[j]]|=1<<a[i];}
 int eligible=0,twins=0;
 for(int a=0;a<12;a++){
  int d=__builtin_popcount(adj[a]);
  if(d>8)return false;
  if(d<=6)eligible|=1<<a;
  if(d<=7)twins|=1<<a;
  H[a]=4095&~(adj[a]|(1<<a));
 }
 if(__builtin_popcount(eligible)<5)return false;
 int seq[5],pairv[2];
 auto update=[&](int a,int b){D[a]^=1<<b;D[b]^=1<<a;};
 function<bool(int,int,int)> dfs=[&](int level,int z,int small){
  if(level==5){
   if(!(H[seq[4]]&(1<<seq[0]))||seq[1]>seq[4])return false;
   for(int a=0;a<12;a++)D[a]=H[a];
   for(int j=0;j<5;j++)update(seq[j],seq[(j+1)%5]);
   int L=twins&~z;
   if(__builtin_popcount(L)<2)return false;
   int a0=L;
   while(a0){
    int a=__builtin_ctz(a0);a0&=a0-1;int b0=D[a]&a0;
    while(b0){
     int b=__builtin_ctz(b0);b0&=b0-1;update(a,b);checks++;
     bool okay=true;int out[60],k=0;
     for(int a1=0;a1<12&&okay;a1++){
      if(__builtin_popcount(D[a1])<3){okay=false;break;}
      for(int b1=a1+1;b1<12;b1++)if((D[a1]>>b1)&1){
       if(__builtin_popcount(D[a1]&D[b1])<2){okay=false;break;}
       out[k++]=a1;out[k++]=b1;
      }
     }
     if(okay){shallow++;assert(k==60);if(true){
      cout<<"TWIN_NECESSARY_PASS";for(int v:seq)cout<<" "<<v;cout<<" / "<<a<<" "<<b<<endl;
      for(int j=0;j<2;j++){cout<<"PAGE "<<j;for(int x=0;x<12;x++)for(int y=x+1;y<12;y++)if(((j==0?adj[x]:D[x])>>y)&1)cout<<" "<<x<<","<<y;cout<<endl;}
      return true;
     }}
     update(a,b);
    }
   }
   return false;
  }
  int a=level==0?eligible:(eligible&~z&H[seq[level-1]])&~((1<<(small+1))-1);
  if(level==4)a&=H[seq[0]];
  while(a){int u=__builtin_ctz(a);a&=a-1;seq[level]=u;if(dfs(level+1,z|(1<<u),level==0?u:small))return true;}
  return false;
 };
 return dfs(0,0,-1);
}
int main(){
 for(int n=4;n<=12;n++){
  int i=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)ps[a][b]=i++;
 }
 // Candidate canon sets use a fixed 12-label edge-bit index whose restriction remains injective.
 int i=0;for(int a=0;a<12;a++)for(int b=a+1;b<12;b++)ps[a][b]=i++;
 vector<Tri> T={Tri{{{0,1,2},{0,1,3},{0,2,3},{1,2,3}}}};
 for(int n=4;n<12;n++){T=extend(T,n);cout<<"TRI_COUNTS "<<n+1<<" "<<T.size()<<endl;}
 for(auto &v:T){tri_checked++;if(investigate(v)){cout<<"COUNTS "<<tri_checked<<" "<<checks<<" "<<shallow<<endl;return 0;}}
 cout<<"TWIN_EXACT_NO "<<tri_checked<<" "<<checks<<" "<<shallow<<endl;
}
