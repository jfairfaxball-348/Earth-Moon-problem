// Classify edge/vertex 7-critical graphs J on 15 vertices, max degree <=7,
// e=49, containing K6. Q on remaining 9 vertices.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
int bit(int x){return __builtin_ctz((unsigned)x);}
const int N=9,K=6,A=(1<<N)-1,COLS=63;
long long graphs=0,profiles=0,gallai_bad=0,hall_safe=0,survivors=0,attach=0,colors=0,k7=0,notcritical=0,critical=0;
struct QGraph{
 int a[N]{},f[N]{},deg[N]{},q=0;
 int c[N]{},rem[N]{},rows[K]{},forb[N]{},assigned[N]{};
 vector<int> edges,masks;
 int ef,C;string g;
 QGraph(string g):g(g){
  assert(g[0]-63==N);for(int j=1,k=0;j<N;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){a[i]|=1<<j;a[j]|=1<<i;q++;edges.push_back((1<<i)|(1<<j));}
  for(int i=0;i<N;i++){f[i]=A^a[i]^(1<<i);deg[i]=pc(a[i]);}
  for(int s=1;s<=A;s++)if(pc(s)<=2)masks.push_back(s);
 }
 vector<int> comps(int S){
  vector<int> v;while(S){int R=S&-S,old=0;while(R!=old){old=R;for(int z=old;z;z&=z-1)R|=f[bit(z)]&S;}v.push_back(R);S^=R;}return v;
 }
 bool gallai(int S){
  if(pc(S)<=2)return true;auto z=comps(S);if(z.size()>1){for(int x:z)if(!gallai(x))return false;return true;}
  for(int t=S;t;t&=t-1){int v=t&-t;auto z=comps(S^v);if(z.size()>1){for(int x:z)if(!gallai(x|v))return false;return true;}}
  bool cl=true,cy=pc(S)%2==1;for(int z=S;z;z&=z-1){int d=pc(f[bit(z)]&S);cl=cl&&d==pc(S)-1;cy=cy&&d==2;}return cl||cy;
 }
 bool hall(){
  auto safe=[&](vector<int> parts){
   int five=0;
   for(int p:parts){int sum=0;for(int z=p;z;z&=z-1)sum+=c[bit(z)];if(sum>=6)return false;five+=sum>=5;}
   return C<11||five<=1;
  };
  auto test=[&](vector<int> parts,int U){for(int z=A^U;z;z&=z-1)parts.push_back(z&-z);return safe(parts);};
  for(int p:edges)for(int r:edges)if(p<r&&!(p&r))for(int t:edges)if(r<t&&!((p|r)&t))if(test({p,r,t},p|r|t))return true;
  for(int p=0;p<=A;p++)if(pc(p)==3||pc(p)==4){bool cl=true;for(int z=p;z;z&=z-1)cl=cl&&pc(a[bit(z)]&p)==pc(p)-1;if(cl){if(pc(p)==4){if(test({p},p))return true;}else for(int r:edges)if(!(p&r)&&test({p,r},p|r))return true;}}
  return false;
 }
 bool colour(int S){
  if(!S)return true;int v=-1,best=0;
  for(int z=S;z;z&=z-1){int i=bit(z),L=COLS^forb[i];for(int t=f[i]&~S;t;t&=t-1)L&=~assigned[bit(t)];if(!L)return false;if(v<0||pc(L)<pc(best)){v=i;best=L;}}
  for(int t=best;t;t&=t-1){assigned[v]=t&-t;if(colour(S^(1<<v)))return true;}assigned[v]=0;return false;
 }
 bool trycol(){fill(assigned,assigned+N,0);return colour(A);}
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
  int G[15]{};auto edge=[&](int i,int j){G[i]|=1<<j;G[j]|=1<<i;};
  for(int i=0;i<K;i++)for(int j=i+1;j<K;j++)edge(i,j);
  for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)if(f[i]>>j&1)edge(K+i,K+j);
  for(int i=0;i<K;i++)for(int z=rows[i];z;z&=z-1)edge(i,K+bit(z));
  string g="N";int b=0,k=0;for(int j=1;j<15;j++)for(int i=0;i<j;i++){b=(b<<1)|(G[i]>>j&1);if(++k==6){g+=char(63+b);b=k=0;}}if(k)g+=char(63+(b<<(6-k)));cout<<g<<"\n";
 }
 void leaf(){
  attach++;fill(forb,forb+N,0);for(int j=0;j<K;j++)for(int z=rows[j];z;z&=z-1)forb[bit(z)]|=1<<j;
  if(trycol()){colors++;return;}if(fullK7()){k7++;return;}if(!edgecritical()){notcritical++;return;}critical++;output();
 }
 void rowdfs(int r,int start,int left){
  int k=K-r;if(left<k||left>2*k)return;
  int must=0,possible=0;for(int i=0;i<N;i++){if(rem[i]>k)return;if(k&&rem[i]==k)must|=1<<i;if(rem[i])possible|=1<<i;}
  if(!k){if(!left)leaf();return;}if(pc(must)>2)return;
  for(int j=start;j<(int)masks.size();j++){int M=masks[j];if((M&must)!=must||(M&possible)!=M)continue;rows[r]=M;for(int z=M;z;z&=z-1)rem[bit(z)]--;rowdfs(r+1,j,left-pc(M));for(int z=M;z;z&=z-1)rem[bit(z)]++;}
 }
 void prof(int i,int left,int L){
  if(i==N){if(left)return;profiles++;if(!gallai(L)){gallai_bad++;return;}if(hall()){hall_safe++;return;}survivors++;copy(c,c+N,rem);rowdfs(0,0,C);return;}
  for(int j=0;j<=1&&j<=left;j++){c[i]=deg[i]+j-2;if(c[i]>=0&&c[i]<=5)prof(i+1,left-j,L|(!j?1<<i:0));}
 }
 void run(){ef=49;C=q-2;if(C<6||C>12)return;prof(0,16-q,0);}
};
int main(){string g;while(cin>>g){graphs++;QGraph x(g);x.run();}cerr<<"graphs="<<graphs<<" profiles="<<profiles<<" gallai_bad="<<gallai_bad<<" hall_safe="<<hall_safe<<" survivors="<<survivors<<" attachments="<<attach<<" colorable="<<colors<<" K7="<<k7<<" notcritical="<<notcritical<<" critical="<<critical<<"\n";}
