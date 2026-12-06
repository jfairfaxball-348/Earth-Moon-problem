// Independent fixed-palette hinge-book replay using direct component-mask assignments.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
constexpr int ALL=511,MAX=18;
struct P{int a,b,need;vector<int> masks;};
struct Shape{int w[4],h,a,n;array<int,9>x,y;vector<pair<int,int>>edges;};
struct Faces{
 array<vector<int>,512> mass;
 vector<int> masks,all;
};
static int card(int x){return __builtin_popcount(unsigned(x));}
static Faces read(){
 int t;if(!(cin>>t)||t<1||t>150)abort();
 Faces F;
 for(int i=0;i<t;++i){
  int m,e;if(!(cin>>m>>e)||m<1||m>ALL||e<0)abort();
  F.mass[m].push_back(e);F.all.push_back(e);
 }
 for(int m=1;m<=ALL;++m)if(!F.mass[m].empty()){
  F.masks.push_back(m);sort(F.mass[m].rbegin(),F.mass[m].rend());
 }
 sort(F.all.rbegin(),F.all.rend());return F;
}
static Shape shape(int r,array<int,4>w,int h){
 Shape Z{};for(int i=0;i<4;++i)Z.w[i]=w[i];Z.h=h;Z.n=r+2;
 vector<array<int,3>>E={{{0,1,h}}};int v=2;
 for(int i=0;i<4;++i)for(int z=0;z<w[i];++z,++v){
  E.push_back({0,v,i/2});E.push_back({1,v,i%2});
 }
 int off=0;
 for(int j=0;j<2;++j){
  array<int,9>L{};iota(L.begin(),L.end(),0);
  for(auto e:E)if(e[2]==j){
   int u=L[e[0]],v0=L[e[1]];
   for(auto &x:L)if(x==v0)x=u;
  }
  array<int,9>D;D.fill(-1);
  for(int i=0;i<r+2;++i){
   if(D[L[i]]<0)D[L[i]]=off++;
   (j?Z.y:Z.x)[i]=D[L[i]];
  }
  if(!j)Z.a=off;
 }
 Z.edges.resize(off);return Z;
}
static bool structural(const Shape&S){
 for(int a=2;a<S.n;++a)for(int b=a+1;b<S.n;++b)if(S.x[a]==S.x[b]&&S.y[a]==S.y[b])return false;
 return true;
}
static vector<P> profiles(const bool seen[512]){
 vector<int>A;vector<P>Q;
 for(int x=1;x<512;++x)if(2<=card(x)&&card(x)<=5){
  bool has=false;for(int s=x;s;s=(s-1)&x)if(seen[s]){has=true;break;}
  if(has)A.push_back(x);
 }
 for(int a:A)for(int b:A){
  if(!(a&b))continue;
  int i=card(a),j=card(b),d=card(a&b),r=i*j-d*(d+1)/2,need=3*r+7-i-j;
  if(r<3||r>7||need>23)continue;
  array<bool,512> seen_pairs{};bool fit=true;
  for(int u=1;u<512;u<<=1)if(a&u)for(int v=1;v<512;v<<=1)if((b&v)&&u!=v){
   seen_pairs[u|v]=true;if(!seen[u|v])fit=false;
  }
  if(!fit)continue;
  P z{a,b,need,{}};
  for(int t=1;t<512;++t)if(seen_pairs[t])z.masks.push_back(ALL^t);
  assert((int)z.masks.size()==r);Q.push_back(z);
 }
 return Q;
}
struct Search{
 const Faces*F;const Shape&S;const P&P0;
 array<int,MAX>assigned{};
 array<array<int,512>,2>used{};
 array<vector<int>,MAX>dom;
 array<vector<pair<int,int>>,MAX>inc;
 array<int,512>target;
 int slots,req[2],strict[2],counter=0;
 Search(const Faces*f,const Shape&s,const P&p):F(f),S(s),P0(p){
  slots=S.edges.size();
  assigned.fill(-1);target.fill(-1);
  for(int z=0;z<(int)P0.masks.size();++z)target[P0.masks[z]]=z;
  req[0]=ALL^P0.a;req[1]=ALL^P0.b;strict[0]=card(P0.a)==2;strict[1]=card(P0.b)==2;
  for(int i=0;i<S.n;++i){
   inc[S.x[i]].emplace_back(S.y[i],i);inc[S.y[i]].emplace_back(S.x[i],i);
  }
  for(int j=0;j<slots;++j){
   for(int m:F[j>=S.a].masks){
    bool ok=true,leaf=false;
    for(auto [k,l]:inc[j]){
      if(l<2&&strict[l]&&(m&req[l])!=m)ok=false;
      if(l>=2)leaf=true;
    }
    if(leaf&&none_of(P0.masks.begin(),P0.masks.end(),[&](int z){return (z&m)==m;}))ok=false;
    if(ok)dom[j].push_back(m);
   }
  }
 }
 bool candidate(int i,int v,int taken,int&extra)const{
   extra=0;
   for(auto [j,k]:inc[i])if(assigned[j]>=0){
    int m=v|assigned[j];
    if(k<2){if((m&req[k])!=req[k]||(strict[k]&&m!=req[k]))return false;}
    else{
     int l=target[m];if(l<0||((taken|extra)&(1<<l)))return false;extra|=1<<l;
    }
   }
   return true;
 }
 bool dfs(int left,int taken,int mass){
  ++counter;
  if(!left)return mass>=P0.need;
  int bound=mass;
  for(int p=0;p<2;++p){
   vector<int>x;int n=0;array<bool,512>B{};
   for(int j=0;j<slots;++j)if((left>>j&1)&&((j>=S.a)==p)){
    ++n;for(int v:dom[j])B[v]=true;
   }
   for(int v:F[p].masks)if(B[v])for(int k=used[p][v];k<(int)F[p].mass[v].size();++k)x.push_back(F[p].mass[v][k]);
   sort(x.rbegin(),x.rend());for(int k=0;k<n&&k<(int)x.size();++k)bound+=x[k];
  }
  if(bound<P0.need)return false;
  int q=-1;vector<pair<int,int>>D;
  for(int i=0;i<slots;++i)if(left>>i&1){
   vector<pair<int,int>>a;for(int m:dom[i]){int z;if(candidate(i,m,taken,z))a.emplace_back(m,z);}
   if(a.empty())return false;
   if(q<0||a.size()<D.size()||(a.size()==D.size()&&inc[i].size()>inc[q].size()))q=i,D=move(a);
  }
  int p=q>=S.a;
  for(auto [m,z]:D){
   int k=used[p][m]++,gain=k<(int)F[p].mass[m].size()?F[p].mass[m][k]:0;
   assigned[q]=m;bool yes=dfs(left^(1<<q),taken|z,mass+gain);assigned[q]=-1;--used[p][m];
   if(yes)return true;
  }
  return false;
 }
};
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 vector<vector<Shape>>S(8);
 for(int n=3;n<=7;++n)for(int a=0;a<=n;++a)for(int b=0;b<=n-a;++b)for(int c=b;c<=n-a-b;++c)
   for(int h=0;h<2;++h)S[n].push_back(shape(n,{a,b,c,n-a-b-c},h));
 int n;if(!(cin>>n)||n!=163)return 2;uint64_t slots=0,found=0,visits=0;
 for(int i=0;i<n;++i){
  int id;if(!(cin>>id)||id!=i)return 3;
  Faces F[2]={read(),read()};
  bool seen[512]={};
  for(int a:F[0].masks)for(int b:F[1].masks){if(card(a|b)>7)return 4;seen[ALL^(a|b)]=true;}
  auto P=profiles(seen);
  for(int k=3;k<=7;++k)for(const auto&Z:S[k]){
   ++slots;
   if(!structural(Z))continue;
   int cap=0;int a=Z.a,b=Z.edges.size()-a;
   for(int j=0;j<min(a,(int)F[0].all.size());++j)cap+=F[0].all[j];
   for(int j=0;j<min(b,(int)F[1].all.size());++j)cap+=F[1].all[j];
   for(const auto&Q:P)if((int)Q.masks.size()==k&&Q.need<=cap){
     Search A(F,Z,Q);
     if(A.dfs((1<<(a+b))-1,0,0)){
        cout<<i<<' '<<k;
        for(int h:Z.w)cout<<' '<<h;
        cout<<' '<<Z.h<<' '<<Q.a<<' '<<Q.b<<'\n';++found;
     }
     visits+=A.counter;
   }
  }
  if(i%20==0)cerr<<i<<' '<<slots<<' '<<found<<' '<<visits<<'\n';
 }
 cerr<<"final "<<slots<<' '<<found<<' '<<visits<<'\n';
}
