// Independent final attachment verifier, order 19. Enumerates row multiplicity
// blocks and uses independent colour-class cover DP instead of vertex DSATUR.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
const int N=12,A=(1<<N)-1,K=7,COL=(1<<K)-1;
int pc(int a){return __builtin_popcount((unsigned)a);}
int low(int a){return __builtin_ctz((unsigned)a);}
long long profiles=0,attachments=0,yescol=0,k8=0,bad=0;
struct Search{
 string g;int e,D,C;int q[N]{},c[N]{},rem[N]{},rows[K]{};
 vector<int> masks,ind,fclq,choice[K];int suffix[K+1];
 unsigned seen[K][1<<N]{};unsigned tag=0;
 Search(string g,int e,int D,int C):g(g),e(e),D(D),C(C){
  for(int j=1,k=0;j<N;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){q[i]|=1<<j;q[j]|=1<<i;}
  int sum=0,active=0;for(int i=0;i<N;i++){c[i]=rem[i]=pc(q[i])-4+(D>>i&1);assert(c[i]>=0&&c[i]<=6);sum+=c[i];if(c[i])active|=1<<i;}
  assert(sum==C);
  for(int s=0;s<=A;s++){
   if(s&&pc(s)<=2&&(s&active)==s)masks.push_back(s);
   bool i=true,f=true;
   for(int t=s;t;t&=t-1){int v=low(t);if(pc(q[v]&s)!=pc(s)-1)i=false;if(q[v]&s)f=false;if(!i&&!f)break;}
   if(i)ind.push_back(s);if(f&&s)fclq.push_back(s);
  }
  sort(ind.begin(),ind.end(),[](int a,int b){return pc(a)>pc(b);});
 }
 bool cover(int j,int S){
  if(!S)return true;if(j==K||(S&~suffix[j]))return false;
  if(seen[j][S]==tag)return false;
  for(int I:choice[j])if((I&S)==I&&cover(j+1,S^I))return true;
  seen[j][S]=tag;return false;
 }
 bool color(){
  int allowed[K];for(int i=0;i<K;i++)allowed[i]=A^rows[i];
  sort(allowed,allowed+K,[](int a,int b){return pc(a)<pc(b);});
  suffix[K]=0;for(int i=K-1;i>=0;i--){suffix[i]=suffix[i+1]|allowed[i];choice[i].clear();for(int s:ind)if((s&allowed[i])==s)choice[i].push_back(s);}
  ++tag;return cover(0,A);
 }
 void leaf(){
  attachments++;if(color()){yescol++;return;}
  for(int S:fclq){int x=pc(S);for(int r:rows)x+=(r&S)==S;if(x>=8){k8++;return;}}
  bad++;cout<<g<<" "<<e<<" "<<D<<" "<<C<<" rows=";for(int r:rows)cout<<r<<",";cout<<"\n";
 }
 void recur(int start,int slots){
  int sum=0;for(int x:rem){if(x>slots)return;sum+=x;}if(sum<slots||sum>2*slots)return;
  if(!slots){if(!sum)leaf();return;}
  for(int at=start;at<(int)masks.size();at++){
   int M=masks[at],lim=slots;
   for(int t=M;t;t&=t-1)lim=min(lim,rem[low(t)]);
   for(int k=1;k<=lim;k++){for(int t=M;t;t&=t-1)rem[low(t)]-=k;for(int j=K-slots;j<K-slots+k;j++)rows[j]=M;recur(at+1,slots-k);for(int t=M;t;t&=t-1)rem[low(t)]+=k;}
  }
 }
};
int main(){string g;int e,D,C;while(cin>>g>>e>>D>>C){profiles++;Search s(g,e,D,C);s.recur(0,7);}cerr<<"profiles="<<profiles<<" attachments="<<attachments<<" colored="<<yescol<<" K8_excluded="<<k8<<" unresolved="<<bad<<"\n";}
