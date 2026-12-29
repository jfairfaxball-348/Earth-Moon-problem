// Independent orbit generation by canonical U-U graph and sorted T columns.
#include <bits/stdc++.h>
using namespace std; using U=uint32_t;
int pc(U x){return __builtin_popcount(x);}
int main(int argc,char**argv){
 int mode=46;int lo=0,hi=8;
 vector<pair<int,int>> E,Ue;int ix[9][9];memset(ix,-1,sizeof ix);
 for(int a=0;a<5;a++)for(int b=a+1;b<9;b++){ix[a][b]=ix[b][a]=E.size();E.push_back({a,b});if(b<5)Ue.push_back({a,b});}
 vector<array<int,5>> UP;array<int,5>p={0,1,2,3,4};do{UP.push_back(p);}while(next_permutation(p.begin(),p.end()));
 vector<array<int,4>> TP;array<int,4>q={5,6,7,8};do{TP.push_back(q);}while(next_permutation(q.begin(),q.end()));
 auto moveU=[&](U W,auto &p){U Z=0;for(int k=0;k<10;k++)if(W>>k&1){auto[a,b]=Ue[k];int x=p[a],y=p[b];if(x>y)swap(x,y);auto it=find(Ue.begin(),Ue.end(),make_pair(x,y));Z|=1u<<(it-Ue.begin());}return Z;};
 auto mk=[&](U W,array<int,4>C,auto &p){U R=0;for(int k=0;k<10;k++)if(W>>k&1){auto[a,b]=Ue[k];R|=1u<<ix[p[a]][p[b]];}
  for(int &c:C){int d=0;for(int a=0;a<5;a++)if(c>>a&1)d|=1<<p[a];c=d;}
  sort(C.rbegin(),C.rend());
  for(int t=0;t<4;t++)for(int a=0;a<5;a++)if(C[t]>>a&1)R|=1u<<ix[a][t+5];return R;
 };
 set<U> base;
 for(U W=0;W<1024;W++){
  bool ok=true;vector<array<int,5>> aut;
  for(auto &p:UP){U Z=moveU(W,p);if(Z<W){ok=false;break;}if(Z==W)aut.push_back(p);}if(!ok)continue;
  int e=pc(W);if(e>hi)continue;
  for(int a=31;a>=0;a--)for(int b=a;b>=0;b--)for(int c=b;c>=0;c--)for(int d=c;d>=0;d--){
   int r=e+pc(a)+pc(b)+pc(c)+pc(d);if(r<lo||r>hi)continue;
   array<int,4>C={a,b,c,d};U R=mk(W,C,UP[0]);bool canonical=true;
   for(auto &p:aut)if(mk(W,C,p)<R){canonical=false;break;}if(!canonical)continue;
   for(auto &p:UP)R=min(R,mk(W,C,p));assert(base.insert(R).second);
  }
 }
 long long count=0;int gc[10]{},fc[10]{};
 for(U R:base){
  int r=pc(R);gc[r]++;
  vector<array<int,9>> autos;vector<pair<int,int>> misses;
  int M[9]{},adj[9]{};
  for(int k=0;k<30;k++){auto[a,b]=E[k];if(R>>k&1){misses.push_back(E[k]);M[a]++;M[b]++;}else{adj[a]|=1<<b;adj[b]|=1<<a;}}
  for(auto &p:UP)for(auto &q:TP){
   array<int,9>T;copy(p.begin(),p.end(),T.begin());copy(q.begin(),q.end(),T.begin()+5);
   bool yes=true;for(auto [a,b]:misses)if(!(R>>ix[T[a]][T[b]]&1)){yes=false;break;}if(yes)autos.push_back(T);
  }
  vector<int> i4;
  for(int a=0;a<9;a++)for(int b=a+1;b<9;b++)for(int c=b+1;c<9;c++)for(int d=c+1;d<9;d++){int S=(1<<a)|(1<<b)|(1<<c)|(1<<d);if(!(adj[a]&S)&&!(adj[b]&S)&&!(adj[c]&S)&&!(adj[d]&S))i4.push_back(S);}
  for(int H=0;H<512;H++){
   bool yes=true;for(auto &T:autos){int K=0;for(int u=0;u<9;u++)if(H>>u&1)K|=1<<T[u];if(K<H){yes=false;break;}}if(!yes)continue;
   int g=pc(H>>5),h=pc(H);if(!g)continue;
   for(int u=0;u<5;u++)if(8-M[u] > 7+(H>>u&1))yes=false;
   for(int S:i4)if(pc(S&H)>g)yes=false;if(!yes)continue;
   int hiT=0,loT=0;for(int t=5;t<9;t++){if(H>>t&1)hiT+=3+M[t];else loT+=2+M[t];}
   vector<tuple<int,int,int>> P;
   for(int e=87;e<=88;e++){
    int Hj=2*e-161-h;if(Hj<0||Hj>14)continue;
    for(int j=mode;j<=56;j++){
     int z=e-33-j-r-h;if(z<0)continue;
     int X=max(0,Hj-hiT);
     if(g<3&&2*X>loT)continue;
     if(g==3&&X)continue;
     if(g==2&&e+j==136)continue;
     P.push_back({e,j,z});
    }
   }
   if(P.empty())continue;
   // Independent Tarjan blocks of the degree-seven induced exterior graph.
   int low=511^H,disc[9]{},up[9]{},clk=0;vector<pair<int,int>>st;bool valid=true;
   function<void(int,int)>dfs=[&](int v,int par){
    disc[v]=up[v]=++clk;for(int u=0;u<9;u++)if((low>>u&1)&&(adj[v]>>u&1)&&u!=par){
     if(!disc[u]){st.push_back({v,u});dfs(u,v);up[v]=min(up[v],up[u]);if(up[u]>=disc[v]){
      int S=0,ed=0,deg[9]{};while(true){auto[a,b]=st.back();st.pop_back();S|=(1<<a)|(1<<b);ed++;deg[a]++;deg[b]++;if(a==v&&b==u)break;}
      int n=pc(S);bool c=2*ed==n*(n-1),o=n%2;for(int k=0;k<9;k++)if(S>>k&1)o&=deg[k]==2;valid&=c||o;
     }}else if(disc[u]<disc[v]){st.push_back({v,u});up[v]=min(up[v],disc[u]);}
    }
   };
   for(int v=0;v<9;v++)if((low>>v&1)&&!disc[v])dfs(v,-1);
   if(!valid)continue;count++;fc[r]++;cout<<r<<" "<<R<<" "<<H;for(auto[e,j,z]:P)cout<<" "<<e<<":"<<j<<":"<<z;cout<<"\n";
  }
 }
 for(int r=lo;r<=hi;r++)cerr<<"r="<<r<<" graphs="<<gc[r]<<" flags="<<fc[r]<<"\n";
 cerr<<"total base="<<base.size()<<" flags="<<count<<"\n";
}
