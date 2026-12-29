// Exact enumeration of 7 clique rows (each 1 or 2 neighbours in S) for
// unresolved K7 capacity profiles. All row permutations are equivalent.
// Input Q.g6 e(F) degree8-mask-in-S total-cross-edges from k7_capacity.cpp.
#include <algorithm>
#include <array>
#include <cassert>
#include <string>
#include <iostream>
#include <vector>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
int bit(int x){return __builtin_ctz((unsigned)x);}
const int N=13,K=7,FULL=(1<<N)-1,ALL=(1<<K)-1;
long long profiles=0,attachments=0,colored=0,uncolored=0,k8=0;
struct Search{
 string g;int ef,D,C;
 int Q[N]{},F[N]{},c[N]{},rem[N]{},row[K]{},avail[N]{},col[N]{};
 vector<int> masks;
 Search(string g,int ef,int D,int C):g(g),ef(ef),D(D),C(C){
  int k=0;for(int j=1;j<N;j++)for(int i=0;i<j;i++,k++)if(((g[1+k/6]-63)>>(5-k%6))&1){Q[i]|=1<<j;Q[j]|=1<<i;}
  int sum=0;
  for(int i=0;i<N;i++){F[i]=FULL^Q[i]^(1<<i);rem[i]=c[i]=pc(Q[i])-5+(D>>i&1);assert(c[i]>=0&&c[i]<=6);sum+=c[i];}
  assert(sum==C);
  for(int x=1;x<=FULL;x++)if(pc(x)<=2)masks.push_back(x);
 }
 // Independent DSATUR/list-color check; colors fixed by K7, no symmetry pruning.
 bool color(int left){
  if(!left)return true;
  int v=-1,best=0;
  for(int z=left;z;z&=z-1){
   int i=bit(z),A=ALL^col[i];
   for(int w=F[i]&~left;w;w&=w-1)A&=~avail[bit(w)]; // assigned vertices store chosen bit
   if(!A)return false;
   if(v<0||pc(A)<pc(best)){v=i;best=A;if(pc(A)==1)break;}
  }
  for(int A=best;A;A&=A-1){avail[v]=A&-A;if(color(left^(1<<v)))return true;}
  avail[v]=0;return false;
 }
 void leaf(){
  attachments++;
  fill(col,col+N,0);
  for(int j=0;j<K;j++)for(int x=row[j];x;x&=x-1)col[bit(x)]|=1<<j;
  fill(avail,avail+N,0);
  if(color(FULL)){colored++;return;}
  // A mixed clique uses an S clique and their common clique-row neighbors.
  for(int S=1;S<=FULL;S++){int common=ALL;bool clique=true;for(int z=S;z;z&=z-1){int i=bit(z);if(pc(F[i]&S)!=pc(S)-1){clique=false;break;}common&=col[i];}if(clique&&pc(S)+pc(common)>=8){k8++;return;}}
  uncolored++;
  cout<<g<<" "<<ef<<" "<<D<<" "<<C<<" rows=";for(int x:row)cout<<x<<",";cout<<"\n";
 }
 void dfs(int r,int start,int left){
  int k=K-r;
  if(left<k||left>2*k)return;
  int must=0,possible=0;
  for(int i=0;i<N;i++){
   if(rem[i]>k)return;
   if(rem[i]==k&&k)must|=1<<i;
   if(rem[i])possible|=1<<i;
  }
  if(!k){if(!left)leaf();return;}
  if(pc(must)>2)return;
  for(int q=start;q<(int)masks.size();q++){
   int M=masks[q];if((M&must)!=must||(M&possible)!=M)continue;
   row[r]=M;
   for(int z=M;z;z&=z-1)rem[bit(z)]--;
   dfs(r+1,q,left-pc(M));
   for(int z=M;z;z&=z-1)rem[bit(z)]++;
  }
 }
};
int main(){string g;int e,D,C;while(cin>>g>>e>>D>>C){profiles++;Search s(g,e,D,C);s.dfs(0,0,C);}
 cerr<<"profiles="<<profiles<<" attachments="<<attachments<<" colored="<<colored<<" K8_excluded="<<k8<<" unresolved="<<uncolored<<"\n";
}
