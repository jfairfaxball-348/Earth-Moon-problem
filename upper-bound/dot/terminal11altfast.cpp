#include<bits/stdc++.h>
using namespace std;const int N=11,ALL=(1<<N)-1;
int pc(int x){return __builtin_popcount((unsigned)x);}
int D[N],A[N],d[N],f[N];int vis[1<<N][128]{},stamp=0;
vector<int>cliques[N];
long long graphs=0,forcebad=0,nopair=0,closed=0,remaining=0,maxpairs=0,quickcount=0,rej8=0,rejheavy=0;
bool cl(int S,int *a){for(int x=S;x;x&=x-1){int u=__builtin_ctz((unsigned)x);if(pc(a[u]&S)!=pc(S)-1)return false;}return true;}
vector<int>comps(int S){vector<int>V;while(S){int R=S&-S;for(int last=0;last!=R;){last=R;for(int u=0;u<N;u++)if(R>>u&1)R|=A[u]&S;}V.push_back(R);S^=R;}return V;}
bool gallai(int S){
 if(pc(S)<=2)return true;auto C=comps(S);if(C.size()>1){for(int x:C)if(!gallai(x))return false;return true;}
 for(int u=0;u<N;u++)if(S>>u&1){C=comps(S^(1<<u));if(C.size()>1){for(int x:C)if(!gallai(x|(1<<u)))return false;return true;}}
 bool cl=true,cy=pc(S)%2;for(int u=0;u<N;u++)if(S>>u&1){int z=pc(A[u]&S);cl&=z==pc(S)-1;cy&=z==2;}return cl||cy;
}
void getcliques(){for(auto &v:cliques)v.clear();for(int u=0;u<N;u++){
 int R=D[u];for(int S=R;;S=(S-1)&R){if(cl(S|1<<u,D))cliques[u].push_back(S|1<<u);if(!S)break;}
 sort(cliques[u].begin(),cliques[u].end(),[](int a,int b){return pc(a)>pc(b);});}}
bool quick(int H){
 quickcount++;for(int i=0;i<N;i++){f[i]=d[i]+8-N+(H>>i&1);assert(f[i]>=0&&f[i]<=2);}
 int hist[8]{};
 function<bool(int,int)>rec=[&](int S,int classes){
  if(!S)return true;if(classes>=7)return false;
  int u=__builtin_ctz((unsigned)S);
  for(int X:cliques[u])if((S&X)==X){
   int w=0;for(int k=X;k;k&=k-1)w+=f[__builtin_ctz((unsigned)k)];
   if(w>=7)continue;int l=7-w;hist[l]++;
   int cnt=0;bool ok=true;for(int k=1;k<=7;k++){cnt+=hist[k];if(cnt>k){ok=false;break;}}
   if(ok&&rec(S^X,classes+1))return true;
   hist[l]--;
  }
  return false;
 };
 return rec(ALL,0);
}
void run(string g){fill(D,D+N,0);for(int j=1,k=0;j<N;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){D[i]|=1<<j;D[j]|=1<<i;}for(int i=0;i<N;i++){A[i]=ALL^D[i]^(1<<i);d[i]=pc(D[i]);}
 int P=0,X=0,Y=0;for(int i=0;i<N;i++){if(d[i]==N-6)P|=1<<i;else if(d[i]==N-7)X|=1<<i;else Y|=1<<i;}
 // If K5 core of K7-minus-edge touches X or P, both flags forced high impossible.
 // A core of K7-e has six neighbours, so only degree-six vertices
 // can be both forced-high and pair-incompatible. Their full six-neighbour
 // set is directly a K6-e iff they lie in such a core.
 for(int v=0;v<N;v++)if(X>>v&1){int e=0;for(int u=0;u<N;u++)if(A[v]>>u&1)e+=pc(D[u]&A[v]);if(e==2){forcebad++;return;}}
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
