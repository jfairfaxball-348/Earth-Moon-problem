// Independently verify the finite list-extension cases of ORDER20_76_NO_K7.md.
// For each possible near-K4 joined to I3 exterior, enumerate list assignments
// of the minimum required sizes up to permutation of the color palette.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
int bit(int x){return __builtin_ctz((unsigned)x);}
struct Case{
 int n,k;array<int,7>a{},l{};
 string key()const{
  vector<int> p(n);for(int i=0;i<n;i++)p[i]=i;string best;
  do{string s;for(int i:p)s+=char('0'+l[i]);for(int j=1;j<n;j++)for(int i=0;i<j;i++)s+=char('0'+(a[p[i]]>>p[j]&1));
   if(best.empty()||s<best)best=s;
  }while(next_permutation(p.begin(),p.end()));return best;
 }
};
struct Checker{
 Case c;int lists[7]{},assigned[7]{};vector<int> order;long long checked=0,bad=0;
 Checker(Case c):c(c){for(int i=0;i<c.n;i++)order.push_back(i);sort(order.begin(),order.end(),[&](int a,int b){return c.l[a]<c.l[b];});}
 bool color(int left){
  if(!left)return true;int v=-1,best=0;
  for(int s=left;s;s&=s-1){int i=bit(s),L=lists[i];for(int z=c.a[i]&~left;z;z&=z-1)L&=~assigned[bit(z)];if(!L)return false;if(v<0||pc(L)<pc(best)){v=i;best=L;}}
  for(int z=best;z;z&=z-1){assigned[v]=z&-z;if(color(left^(1<<v)))return true;}assigned[v]=0;return false;
 }
 void split(int depth,const vector<int>& groups,int at,int need,int L,vector<int>&next){
  if(at==(int)groups.size()){
   if(!need){lists[order[depth]]=L;rec(depth+1,next);}return;
  }
  int G=groups[at],cnt=pc(G),rest=0;for(int j=at+1;j<(int)groups.size();j++)rest+=pc(groups[j]);
  int choose=0,R=G;
  for(int q=0;q<=cnt;q++){
   if(q>=max(0,need-rest)&&q<=need){
    if(choose)next.push_back(choose);if(R)next.push_back(R);
    split(depth,groups,at+1,need-q,L|choose,next);
    if(R)next.pop_back();if(choose)next.pop_back();
   }
   if(R){choose|=R&-R;R&=R-1;}
  }
 }
 void rec(int depth,const vector<int>&groups){
  if(depth==c.n){checked++;fill(assigned,assigned+7,0);if(!color((1<<c.n)-1)){bad++;if(bad==1){cerr<<"counterexample n="<<c.n<<" k="<<c.k<<" adjacency=";for(int i=0;i<c.n;i++)cerr<<c.a[i]<<",";cerr<<" lists=";for(int i=0;i<c.n;i++)cerr<<lists[i]<<",";cerr<<" sizes=";for(int i=0;i<c.n;i++)cerr<<c.l[i]<<",";cerr<<"\n";}}return;}
  vector<int> next;split(depth,groups,0,c.l[order[depth]],0,next);
 }
};
int main(){
 vector<pair<int,int>> E;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)if(i<4)E.push_back({i,j});
 assert(E.size()==18);
 set<string> keys[3];vector<Case> cases[3];
 auto keep=[&](int type,Case c){for(int i=0;i<c.n;i++)assert(c.l[i]>0&&c.l[i]<=c.k);if(keys[type].insert(c.key()).second)cases[type].push_back(c);};
 for(int M=0;M<(1<<18);M++){
  int r=pc(M);if(r>3)continue;
  array<int,7>a{},miss{};
  for(int e=0;e<18;e++){auto [i,j]=E[e];if(M>>e&1){miss[i]++;miss[j]++;}else{a[i]|=1<<j;a[j]|=1<<i;}}
  Case ore;ore.n=4;ore.k=6;for(int i=0;i<4;i++){ore.a[i]=a[i]&15;ore.l[i]=4-miss[i];}keep(0,ore);
  if(r<=2)for(int H=0;H<128;H++)if(pc(H)==3-r || (r<=1 && (H&16) && pc(H&15)==3-r && !(H&96))){
   Case j42;j42.n=5;j42.k=6;
   for(int i=0;i<4;i++){j42.a[i]=(a[i]&15)|16;j42.l[i]=5-(H>>i&1)-miss[i];}
   j42.a[4]=15;j42.l[4]=4-(H>>4&1)-miss[4];keep(1,j42);
  }
  if(r<=1)for(int H=0;H<128;H++)if(pc(H)==2-r || ((H&112)==112&&pc(H&15)==(r?0:2))){
   Case c;c.n=7;c.k=7;c.a=a;
   for(int i=0;i<7;i++)c.l[i]=pc(a[i])-(H>>i&1);
   keep(2,c);
  }
 }
 for(int type=0;type<3;type++){
  long long checked=0,bad=0;
  for(auto c:cases[type]){Checker x(c);x.rec(0,{(1<<c.k)-1});checked+=x.checked;bad+=x.bad;}
  cout<<"type="<<type<<" unlabeled_cases="<<cases[type].size()<<" representative_list_assignments="<<checked<<" failures="<<bad<<"\n";
 }
}
