// Classify edge/vertex 7-critical graphs J on 15 vertices, max degree <=7,
// e=49, containing K6. Q on remaining 9 vertices.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <functional>
#include <string>
#include <vector>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
int bit(int x){return __builtin_ctz((unsigned)x);}
const int N=8,K=6,A=(1<<N)-1,COLS=63;
long long graphs=0,profiles=0,gallai_bad=0,hall_safe=0,survivors=0,attach=0,colors=0,k7=0,notcritical=0,critical=0;
struct QGraph{
 int a[N]{},f[N]{},deg[N]{},q=0;
 int c[N]{},rem[N]{},rows[K]{},forb[N]{},assigned[N]{};
 vector<int> edges,masks; vector<vector<int>> parts;
 int ef,C;string g;
 QGraph(string g):g(g){
  assert(g[0]-63==N);for(int j=1,k=0;j<N;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){a[i]|=1<<j;a[j]|=1<<i;q++;edges.push_back((1<<i)|(1<<j));}
  for(int i=0;i<N;i++){f[i]=A^a[i]^(1<<i);deg[i]=pc(a[i]);}
  for(int s=1;s<=A;s++)if(pc(s)<=3)masks.push_back(s); vector<int> P; partitions(A,6,P);
 }
 void partitions(int S,int k,vector<int>&P){
  if(!S){if(!k)parts.push_back(P);return;}if(k==0||pc(S)<k)return;
  int v=S&-S,R=S^v;
  for(int z=R;;z=(z-1)&R){
   int t=z|v;if(pc(t)<=pc(S)-k+1){
    bool cl=true;for(int W=t;W;W&=W-1)cl&=pc(a[bit(W)]&t)==pc(t)-1;
    if(cl){P.push_back(t);partitions(S^t,k-1,P);P.pop_back();}
   }if(!z)break;
  }
 }
 bool gallai(int S){
  int num[N]{},low[N]{},time=0;vector<pair<int,int>> stk;bool ok=true;
  function<void(int,int)> dfs=[&](int v,int par){
   num[v]=low[v]=++time;
   for(int W=f[v]&S;W;W&=W-1){int w=bit(W);if(w==par)continue;
    if(!num[w]){stk.push_back({v,w});dfs(w,v);low[v]=min(low[v],low[w]);
     if(low[w]>=num[v]){
      int U=0,E=0,d[N]{};
      while(true){auto [x,y]=stk.back();stk.pop_back();U|=(1<<x)|(1<<y);E++;d[x]++;d[y]++;if(x==v&&y==w)break;}
      int n=pc(U);bool cl=2*E==n*(n-1),cy= n%2==1;for(int W=U;W;W&=W-1)cy&=d[bit(W)]==2;
      ok&=cl||cy;
     }
    }else if(num[w]<num[v]){low[v]=min(low[v],num[w]);stk.push_back({v,w});}
   }
  };
  for(int W=S;W;W&=W-1)if(!num[bit(W)])dfs(bit(W),-1);return ok;
 }
 bool hall(){
  for(auto &P:parts){
   int large=0,medium=0,small=0;
   for(int t:P){int w=0;for(int W=t;W;W&=W-1)w+=c[bit(W)];large+=w>=6;medium+=w>=5;small+=w>=4;}
   if(!large&&(C<11||medium<2)&&(C<14||small<3))return true;
  }return false;
 }
 bool colour(int S){
  if(!S)return true;int v=-1,best=0;
  for(int z=S;z;z&=z-1){int i=bit(z),L=COLS^forb[i];for(int t=f[i]&~S;t;t&=t-1)L&=~assigned[bit(t)];if(!L)return false;if(v<0||pc(L)<pc(best)){v=i;best=L;}}
  for(int t=best;t;t&=t-1){assigned[v]=t&-t;if(colour(S^(1<<v)))return true;}assigned[v]=0;return false;
 }
 bool trycol(){
  bool indep[1<<N]{};indep[0]=1;for(int S=1;S<=A;S++){int v=bit(S),T=S^(1<<v);indep[S]=!(f[v]&T)&&indep[T];}
  bool R[1<<N]{},T[1<<N]{};R[0]=1;
  for(int j=0;j<K;j++){fill(T,T+A+1,0);int avail=0;for(int v=0;v<N;v++)if(!(forb[v]>>j&1))avail|=1<<v;
   for(int S=0;S<=A;S++)if(R[S]){int U=avail&~S;for(int W=U;;W=(W-1)&U){if(indep[W])T[S|W]=1;if(!W)break;}}
   if(T[A])return true;copy(T,T+A+1,R);
  }return false;
 }
 bool fullK7(){
  for(int S=1;S<=A;S++){int shared=COLS;bool cl=true;for(int z=S;z;z&=z-1){int i=bit(z);cl=cl&&pc(f[i]&S)==pc(S)-1;shared&=forb[i];}if(cl&&pc(S)+pc(shared)>=7)return true;}return false;
 }
 bool edgecritical(){
  for(int i=0;i<N;i++){
   for(int j=0;j<K;j++)if(forb[i]>>j&1){forb[i]^=1<<j;bool ok=trycol();forb[i]^=1<<j;if(!ok)return false;}
   for(int j=i+1;j<N;j++)if(f[i]>>j&1){f[i]^=1<<j;f[j]^=1<<i;bool ok=trycol();f[i]^=1<<j;f[j]^=1<<i;if(!ok)return false;}
  }
  int copy[N];for(int i=0;i<N;i++)copy[i]=forb[i];
  for(int i=0;i<K;i++)for(int j=i+1;j<K;j++){
   for(int s=0;s<N;s++)forb[s]=(copy[s]&~(1<<j))|((copy[s]>>j&1)?1<<i:0);
   bool ok=trycol();for(int s=0;s<N;s++)forb[s]=copy[s];if(!ok)return false;
  }
  return true;
 }
 void output(){
  int G[14]{};auto edge=[&](int i,int j){G[i]|=1<<j;G[j]|=1<<i;};
  for(int i=0;i<K;i++)for(int j=i+1;j<K;j++)edge(i,j);
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)if(f[i]>>j&1)edge(K+i,K+j);
  for(int i=0;i<K;i++)for(int z=rows[i];z;z&=z-1)edge(i,K+bit(z));
  string g="M";int b=0,k=0;for(int j=1;j<14;j++)for(int i=0;i<j;i++){b=(b<<1)|(G[i]>>j&1);if(++k==6){g+=char(63+b);b=k=0;}}if(k)g+=char(63+(b<<(6-k)));cout<<g<<"\n";
 }
 void leaf(){
  attach++;fill(forb,forb+N,0);for(int j=0;j<K;j++)for(int z=rows[j];z;z&=z-1)forb[bit(z)]|=1<<j;
  if(trycol()){colors++;return;}if(fullK7()){k7++;return;}if(!edgecritical()){notcritical++;return;}critical++;output();
 }
 void rowdfs(int r,int start,int left){
  int k=K-r;if(left<k||left>3*k)return;
  int must=0,possible=0;for(int i=0;i<N;i++){if(rem[i]>k)return;if(k&&rem[i]==k)must|=1<<i;if(rem[i])possible|=1<<i;}
  if(!k){if(!left)leaf();return;}if(pc(must)>3)return;
  for(int j=start;j<(int)masks.size();j++){int M=masks[j];if((M&must)!=must||(M&possible)!=M)continue;rows[r]=M;for(int z=M;z;z&=z-1)rem[bit(z)]--;rowdfs(r+1,j,left-pc(M));for(int z=M;z;z&=z-1)rem[bit(z)]++;}
 }
 void prof(int i,int left,int L){
  if(i==N){if(left)return;profiles++;if(!gallai(L)){gallai_bad++;return;}if(hall()){hall_safe++;return;}survivors++;copy(c,c+N,rem);rowdfs(0,0,C);return;}
  for(int j=0;j<=2&&j<=left;j++){c[i]=deg[i]+j-1;if(c[i]>=0&&c[i]<=5)prof(i+1,left-j,L|(!j?1<<i:0));}
 }
 void run(){for(ef=46;ef<=47;ef++){C=ef-43+q;if(C<6||C>18)continue;prof(0,ef-35-q,0);}}
};
int main(){string g;while(cin>>g){graphs++;QGraph x(g);x.run();}cerr<<"graphs="<<graphs<<" profiles="<<profiles<<" gallai_bad="<<gallai_bad<<" hall_safe="<<hall_safe<<" survivors="<<survivors<<" attachments="<<attach<<" colorable="<<colors<<" K7="<<k7<<" notcritical="<<notcritical<<" critical="<<critical<<"\n";}

