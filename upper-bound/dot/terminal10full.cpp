#include<bits/stdc++.h>
using namespace std;
const int N=10,ALL=(1<<N)-1;
int pc(int x){return __builtin_popcount((unsigned)x);}
long long graphs=0,rej8=0,rejheavy=0,nopair=0,closed=0,remaining=0,relevant=0,qflags=0,remainflags=0,paircount=0,remainpairs=0;
int D[N],A[N],d[N];vector<array<int,7>>parts;
vector<int>comps(int S){vector<int>V;while(S){int X=S&-S;for(int last=0;last!=X;){last=X;for(int i=0;i<N;i++)if(X>>i&1)X|=A[i]&S;}V.push_back(X);S^=X;}return V;}
bool gallai(int S){if(pc(S)<=2)return true;auto C=comps(S);if(C.size()>1){for(int x:C)if(!gallai(x))return false;return true;}for(int u=0;u<N;u++)if(S>>u&1){C=comps(S^(1<<u));if(C.size()>1){for(int x:C)if(!gallai(x|(1<<u)))return false;return true;}}bool clique=true,odd=pc(S)%2;for(int u=0;u<N;u++)if(S>>u&1){int k=pc(A[u]&S);clique&=k==pc(S)-1;odd&=k==2;}return clique||odd;}
bool cl(int S,const int*a){for(int u=0;u<N;u++)if(S>>u&1)if(pc(a[u]&S)!=pc(S)-1)return false;return true;}
void partitions(int S,int k,array<int,7>&P){
 if(!S){for(int i=k;i<7;i++)P[i]=0;parts.push_back(P);return;}
 if(k>=7||pc(S)>5*(7-k))return;
 int u=S&-S,v=__builtin_ctz((unsigned)u),R=(S^u)&D[v];
 for(int x=R;;x=(x-1)&R){
  if(pc(x)<=4&&cl(x|u,D)){P[k]=x|u;partitions(S^(x|u),k+1,P);}
  if(!x)break;
 }
}
bool quick(int H){
 int f[N];for(int i=0;i<N;i++){f[i]=d[i]-2+(H>>i&1);assert(f[i]>=0);}
 for(auto&P:parts){int hist[8]{};for(int S:P){if(!S)continue;int k=7;for(int x=S;x;x&=x-1)k-=f[__builtin_ctz((unsigned)x)];hist[max(0,k)]++;}
  int t=0;bool ok=true;for(int k=0;k<7;k++){t+=hist[k];if(t>k){ok=false;break;}}if(ok)return true;
 }
 return false;
}
void run(string g){
 fill(D,D+N,0);for(int j=1,k=0;j<N;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){D[i]|=1<<j;D[j]|=1<<i;}
 for(int i=0;i<N;i++){A[i]=ALL^D[i]^(1<<i);d[i]=pc(D[i]);}
 for(int S=0;S<=ALL;S++)if(pc(S)==8&&cl(S,A)){rej8++;return;}
 for(int S=0;S<=ALL;S++)if(pc(S)==7&&cl(S,A)){int h=0;for(int u=0;u<N;u++)if(!(S>>u&1)&&pc(A[u]&S)>=5)h++;if(h>=2){rejheavy++;return;}}
 int force=0,proh=0,bothnot=0;for(int i=0;i<N;i++){if(d[i]==1)force|=1<<i;if(d[i]==4)proh|=1<<i;if(d[i]==3)bothnot|=1<<i;}
 for(int S=0;S<=ALL;S++)if(pc(S)==7){int e=0,NV=0;for(int u=0;u<N;u++)if(S>>u&1){int x=pc(D[u]&S);e+=x;if(x)NV|=1<<u;}if(e==2)force|=S^NV;}
 if(force&proh){nopair++;return;}
 vector<int>flags;for(int H=0;H<=ALL;H++)if((H&force)==force&&!(H&proh)&&gallai(ALL^H))flags.push_back(H);
 vector<pair<int,int>>P;set<int>Hs;
 for(int X:flags)for(int Y:flags)if(X<=Y&&!(X&Y&bothnot)){P.push_back({X,Y});Hs.insert(X);Hs.insert(Y);}
 if(P.empty()){nopair++;return;}
 relevant+=Hs.size();paircount+=P.size();parts.clear();array<int,7>C{};partitions(ALL,0,C);sort(parts.begin(),parts.end(),[](auto &a,auto &b){return count(a.begin(),a.end(),0)>count(b.begin(),b.end(),0);});
 set<int>safe;for(int H:Hs)if(quick(H))safe.insert(H);qflags+=safe.size();
 vector<pair<int,int>>rem;set<int>Hrem;for(auto[X,Y]:P)if(!safe.count(X)&&!safe.count(Y)){rem.push_back({X,Y});Hrem.insert(X);Hrem.insert(Y);}
 if(rem.empty()){closed++;return;}
 remaining++;remainflags+=Hrem.size();remainpairs+=rem.size();
 cout<<g<<" "<<Hrem.size()<<" "<<rem.size();for(int H:Hrem)cout<<" "<<H;cout<<" |";for(auto[X,Y]:rem)cout<<" "<<X<<":"<<Y;cout<<"\n";
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);string g;while(cin>>g){graphs++;run(g);if(graphs%10000==0)cerr<<"at "<<graphs<<" remaining "<<remaining<<" flags "<<remainflags<<" pairs "<<remainpairs<<"\n";}
 cerr<<"FINAL graphs "<<graphs<<" K8 "<<rej8<<" heavy "<<rejheavy<<" nopair "<<nopair<<" closed "<<closed<<" remaining "<<remaining<<" relevantflags "<<relevant<<" quickflags "<<qflags<<" remainflags "<<remainflags<<" paircount "<<paircount<<" remainpairs "<<remainpairs<<"\n";}
