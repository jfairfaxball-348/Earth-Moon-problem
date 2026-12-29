#include<bits/stdc++.h>
using namespace std;
const int N=10,ALL=(1<<N)-1;
int pc(int x){return __builtin_popcount((unsigned)x);}
long long graphs=0,rej8=0,rejheavy=0,nopair=0,closed=0,remaining=0,relevant=0,qflags=0,remainflags=0,paircount=0,remainpairs=0;
int D[N],A[N],d[N];vector<array<int,7>>parts;
bool gallai(int S){
 int disc[N]{},low[N]{},clk=0;vector<pair<int,int>>st;bool valid=true;
 function<void(int,int)>dfs=[&](int u,int p){disc[u]=low[u]=++clk;for(int v=0;v<N&&valid;v++)if(v!=p&&(S&A[u])>>v&1){
  if(!disc[v]){st.push_back({u,v});dfs(v,u);if(!valid)return;low[u]=min(low[u],low[v]);if(low[v]>=disc[u]){
   int M=0,e=0,deg[N]{};while(true){auto[x,y]=st.back();st.pop_back();M|=(1<<x)|(1<<y);e++;deg[x]++;deg[y]++;if(x==u&&y==v)break;}
   int k=pc(M);bool clique=2*e==k*(k-1),odd=k%2;for(int i=0;i<N;i++)if(M>>i&1)odd&=deg[i]==2;valid&=clique||odd;
  }}else if(disc[v]<disc[u]){st.push_back({u,v});low[u]=min(low[u],disc[v]);}
 }};
 for(int i=0;i<N&&valid;i++)if((S>>i&1)&&!disc[i])dfs(i,-1);return valid;
}
bool cl(int S,const int*a){for(int u=0;u<N;u++)if(S>>u&1)if(pc(a[u]&S)!=pc(S)-1)return false;return true;}
vector<int>cliques[N];int stamp=0,vis[1<<N][128]{};
void partitions(int,int,array<int,7>&){
 for(auto &c:cliques)c.clear();
 for(int S=1;S<=ALL;S++)if(cl(S,D))for(int u=0;u<N;u++)if(S>>u&1)cliques[u].push_back(S);
 for(auto &c:cliques)sort(c.begin(),c.end(),[](int x,int y){return pc(x)>pc(y);});
}
bool quick(int H){
 int f[N];for(int i=0;i<N;i++){f[i]=d[i]-2+(H>>i&1);assert(f[i]>=0);}
 ++stamp;
 function<bool(int,int)>rec=[&](int S,int slots){
  if(!S)return true;if(!slots||pc(S)>5*pc(slots))return false;
  if(vis[S][slots]==stamp)return false;
  int u=__builtin_ctz((unsigned)S);
  for(int X:cliques[u])if((X&S)==X){
   int w=0;for(int k=X;k;k&=k-1)w+=f[__builtin_ctz((unsigned)k)];
   if(w>6)continue;int avail=slots&~((1<<w)-1);if(!avail)continue;
   // Use the smallest sufficient capacity slot. Swapping with a later
   // class assigned a smaller adequate slot cannot hurt that later class.
   if(rec(S^X,slots^(avail&-avail)))return true;
  }
  vis[S][slots]=stamp;return false;
 };
 return rec(ALL,127);
}
void run(string g){
 fill(D,D+N,0);for(int j=1,k=0;j<N;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){D[i]|=1<<j;D[j]|=1<<i;}
 for(int i=0;i<N;i++){A[i]=ALL^D[i]^(1<<i);d[i]=pc(D[i]);}
 for(int S=0;S<=ALL;S++)if(pc(S)==8&&cl(S,A)){rej8++;return;}
 for(int S=0;S<=ALL;S++)if(pc(S)==7&&cl(S,A)){int h=0;for(int u=0;u<N;u++)if(!(S>>u&1)&&pc(A[u]&S)>=5)h++;if(h>=2){rejheavy++;return;}}
 int force=0,proh=0,bothnot=0;for(int i=0;i<N;i++){if(d[i]==1)force|=1<<i;if(d[i]==4)proh|=1<<i;if(d[i]==3)bothnot|=1<<i;}
 for(int u=0;u<N;u++)for(int v=u+1;v<N;v++)if(D[u]>>v&1){
  int X=A[u]&A[v];for(int S=X;S;S=(S-1)&X)if(pc(S)==5&&cl(S,A))force|=S;
 }
 if(force&proh){nopair++;return;}
 vector<int>flags;for(int H=0;H<=ALL;H++)if((H&force)==force&&!(H&proh)&&gallai(ALL^H))flags.push_back(H);
 vector<pair<int,int>>P;set<int>Hs;
 for(int X:flags)for(int Y:flags)if(X<=Y&&!(X&Y&bothnot)){P.push_back({X,Y});Hs.insert(X);Hs.insert(Y);}
 if(P.empty()){nopair++;return;}
 relevant+=Hs.size();paircount+=P.size();parts.clear();array<int,7>C{};partitions(ALL,0,C);
 set<int>safe;for(int H:Hs)if(quick(H))safe.insert(H);qflags+=safe.size();
 vector<pair<int,int>>rem;set<int>Hrem;for(auto[X,Y]:P)if(!safe.count(X)&&!safe.count(Y)){rem.push_back({X,Y});Hrem.insert(X);Hrem.insert(Y);}
 if(rem.empty()){closed++;return;}
 remaining++;remainflags+=Hrem.size();remainpairs+=rem.size();
 cout<<g<<" "<<Hrem.size()<<" "<<rem.size();for(int H:Hrem)cout<<" "<<H;cout<<" |";for(auto[X,Y]:rem)cout<<" "<<X<<":"<<Y;cout<<"\n";
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);string g;while(cin>>g){graphs++;run(g);if(graphs%10000==0)cerr<<"at "<<graphs<<" remaining "<<remaining<<" flags "<<remainflags<<" pairs "<<remainpairs<<"\n";}
 cerr<<"FINAL graphs "<<graphs<<" K8 "<<rej8<<" heavy "<<rejheavy<<" nopair "<<nopair<<" closed "<<closed<<" remaining "<<remaining<<" relevantflags "<<relevant<<" quickflags "<<qflags<<" remainflags "<<remainflags<<" paircount "<<paircount<<" remainpairs "<<remainpairs<<"\n";}
