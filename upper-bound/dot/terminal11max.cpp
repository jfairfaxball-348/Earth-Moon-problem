#include<bits/stdc++.h>
using namespace std;const int N=11,ALL=(1<<N)-1;
int pc(int x){return __builtin_popcount((unsigned)x);}
int D[N],A[N],d[N],f[N];int vis[1<<N][128]{},stamp=0;
vector<int>cliques[N];
long long graphs=0,forcebad=0,nopair=0,closed=0,remaining=0,maxpairs=0,quickcount=0,rej8=0,rejheavy=0;
bool cl(int S,int *a){for(int x=S;x;x&=x-1){int u=__builtin_ctz((unsigned)x);if(pc(a[u]&S)!=pc(S)-1)return false;}return true;}
bool gallai(int S){if(pc(S)<=2)return true;int disc[N]{},low[N]{},clk=0;vector<pair<int,int>>st;bool valid=true;
 function<void(int,int)>dfs=[&](int u,int p){disc[u]=low[u]=++clk;for(int X=(A[u]&S)&~(p>=0?1<<p:0);X&&valid;X&=X-1){int v=__builtin_ctz((unsigned)X);if(!disc[v]){st.push_back({u,v});dfs(v,u);if(!valid)return;low[u]=min(low[u],low[v]);if(low[v]>=disc[u]){
 int M=0,e=0,deg[N]{};while(true){auto[x,y]=st.back();st.pop_back();M|=(1<<x)|(1<<y);e++;deg[x]++;deg[y]++;if(x==u&&y==v)break;}int k=pc(M);bool clique=2*e==k*(k-1),odd=k%2;for(int w=0;w<N;w++)if(M>>w&1)odd&=deg[w]==2;valid&=clique||odd;
 }}else if(disc[v]<disc[u]){st.push_back({u,v});low[u]=min(low[u],disc[v]);}}};
 for(int u=0;u<N&&valid;u++)if((S>>u&1)&&!disc[u])dfs(u,-1);return valid;}
void getcliques(){for(auto &v:cliques)v.clear();for(int u=0;u<N;u++){
 int R=D[u];for(int S=R;;S=(S-1)&R){if(cl(S|1<<u,D))cliques[u].push_back(S|1<<u);if(!S)break;}
 sort(cliques[u].begin(),cliques[u].end(),[](int a,int b){return pc(a)>pc(b);});}}
bool quick(int H){quickcount++;for(int i=0;i<N;i++){f[i]=d[i]+8-N+(H>>i&1);assert(f[i]>=0&&f[i]<=2);}++stamp;
 function<bool(int,int)>rec=[&](int S,int slots){if(!S)return true;if(!slots||pc(S)>6*pc(slots))return false;if(vis[S][slots]==stamp)return false;
 int u=__builtin_ctz((unsigned)S);for(int X:cliques[u])if((X&S)==X){int w=0;for(int k=X;k;k&=k-1)w+=f[__builtin_ctz((unsigned)k)];if(w>6)continue;int av=slots&~((1<<w)-1);if(av&&rec(S^X,slots^(av&-av)))return true;}vis[S][slots]=stamp;return false;};
 return rec(ALL,127);}
void run(string g){fill(D,D+N,0);for(int j=1,k=0;j<N;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){D[i]|=1<<j;D[j]|=1<<i;}for(int i=0;i<N;i++){A[i]=ALL^D[i]^(1<<i);d[i]=pc(D[i]);}
 int P=0,X=0,Y=0;for(int i=0;i<N;i++){if(d[i]==N-6)P|=1<<i;else if(d[i]==N-7)X|=1<<i;else Y|=1<<i;}
 // If K5 core of K7-minus-edge touches X or P, both flags forced high impossible.
 for(int u=0;u<N;u++)for(int v=u+1;v<N;v++)if(D[u]>>v&1){int R=A[u]&A[v];if(pc(R)<5)continue;for(int S=R;S;S=(S-1)&R)if(pc(S)==5&&(S&(P|X))&&cl(S,A)){forcebad++;return;}}
 vector<pair<int,int>>cases;map<int,int>memo;
 auto good=[&](int S){auto it=memo.find(S);if(it!=memo.end())return bool(it->second);bool yes=gallai(S);memo[S]=yes;return yes;};
 for(int H=X;;H=(H-1)&X){int J=X^H;if(H<=J&&good(P|H)&&good(P|J))cases.push_back({Y|H,Y|J});if(!H)break;}
 if(cases.empty()){nopair++;return;}maxpairs+=cases.size();
 getcliques();map<int,bool>qMemo;
 auto safe=[&](int H){auto it=qMemo.find(H);if(it!=qMemo.end())return it->second;return qMemo[H]=quick(H);};
 vector<pair<int,int>>rem;for(auto[a,b]:cases){if(pc(a)>pc(b))swap(a,b);if(!safe(a)&&!safe(b))rem.push_back({a,b});}
 if(rem.empty()){closed++;return;}
 // Extra universal local reducibility checks if Hall quick failed.
 for(int S=0;S<=ALL;S++)if(pc(S)==8&&cl(S,A)){rej8++;return;}
 for(int S=0;S<=ALL;S++)if(pc(S)==7&&cl(S,A)){int h=0;for(int u=0;u<N;u++)if(!(S>>u&1)&&pc(A[u]&S)>=5)h++;if(h>=2){rejheavy++;return;}}
 remaining++;cout<<g<<" "<<rem.size();for(auto[a,b]:rem)cout<<" "<<a<<":"<<b;cout<<"\n";}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);string g;while(cin>>g){graphs++;run(g);if(graphs%10000==0)cerr<<"at "<<graphs<<" closed "<<closed<<" remaining "<<remaining<<" maxpairs "<<maxpairs<<" quick "<<quickcount<<"\n";}cerr<<"FINAL graphs "<<graphs<<" forcebad "<<forcebad<<" nopair "<<nopair<<" closed "<<closed<<" rem "<<remaining<<" K8 "<<rej8<<" heavy "<<rejheavy<<" maxpairs "<<maxpairs<<" quick "<<quickcount<<"\n";}
