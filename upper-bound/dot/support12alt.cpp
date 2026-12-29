// Independent support mask check via possible fourth color classes.
// A 4/5-set is supporting iff it hits every independent I whose complement is 3-colorable.
// 3-color test removes the color class containing one specified vertex and checks bipartite remainder.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
int pc(int x){return __builtin_popcount((unsigned)x);}
int bit(int x){return __builtin_ctz((unsigned)x);}
struct Check{
 int n,all,e=0;vector<int>a,s4,s5;vector<signed char> bi,three,ind;
 Check(string g){n=g[0]-63;all=(1<<n)-1;a.assign(n,0);for(int j=1,k=0;j<n;j++)for(int i=0;i<j;i++,k++)if((g[1+k/6]-63)>>(5-k%6)&1){a[i]|=1<<j;a[j]|=1<<i;e++;}bi.assign(all+1,-1);three.assign(all+1,-1);ind.assign(all+1,-1);bi[0]=three[0]=ind[0]=1;}
 bool independent(int U){if(ind[U]>=0)return ind[U];int v=bit(U),R=U^(1<<v);return ind[U]=!(a[v]&R)&&independent(R);}
 bool bip(int U){
  if(bi[U]>=0)return bi[U];int c[2]={0,0},R=U;
  while(R){int fr=R&-R,p=0;while(fr){if(fr&c[1-p])return bi[U]=0;c[p]|=fr;R&=~fr;int next=0;for(int z=fr;z;z&=z-1)next|=a[bit(z)]&U;if(next&c[p])return bi[U]=0;fr=next&R;p^=1;}}
  return bi[U]=1;
 }
 bool tri(int U){
  if(three[U]>=0)return three[U];if(bip(U))return three[U]=1;
  // Choose a high-degree vertex of U, try all possible independent classes containing it.
  int v=-1,d=-1;for(int z=U;z;z&=z-1){int i=bit(z),k=pc(a[i]&U);if(k>d){d=k;v=i;}}
  int A=U&~(a[v]|(1<<v));
  for(int S=A;;S=(S-1)&A){if(independent(S)&&bip(U^(S|(1<<v))))return three[U]=1;if(!S)break;}
  return three[U]=0;
 }
 vector<pair<int,int>> solve(int lo){
  if(tri(all))return {};for(int S=0;S<=all;S++){int k=pc(S);if(k==4)s4.push_back(S);if(k==5)s5.push_back(S);}
  bool four=false;
  // Iterate I in numeric order; stop as soon as no four-mask can support.
  for(int I=1;I<=all&&!s4.empty();I++)if(independent(I)&&tri(all^I)){
   four=true;auto fail=[&](int S){return !(S&I);};s4.erase(remove_if(s4.begin(),s4.end(),fail),s4.end());s5.erase(remove_if(s5.begin(),s5.end(),fail),s5.end());
  }
  if(!four||s4.empty())return {};
  vector<pair<int,int>> out;int q=6*n-e;
  for(int v=lo;13*v<=7*q-71;v++)for(int d=1;d<=v;d++){
   if((7*v+d)%2)continue;int ef=(7*v+d)/2;if(7*ef<27*v-13)continue;bool ok=true;
   for(int U=0;U<=all&&ok;U++){
    int l8=4,l7=5,eu=0;for(int S:s4)l8=min(l8,pc(S&U));l7=l8;for(int S:s5)l7=min(l7,pc(S&U));
    for(int i=0;i<n;i++)if(U>>i&1)eu+=pc(a[i]&U);
    if(ef+eu/2+l8*d+l7*(v-d)>6*(v+pc(U))-12)ok=false;
   }
   if(ok)out.push_back({v,d});
  }
  return out;
 }
};
int main(int argc,char**argv){int lo=argc>1?stoi(argv[1]):21;string g;long long tested=0,surv=0,prof=0;while(cin>>g){tested++;Check c(g);auto p=c.solve(lo);if(!p.empty()){surv++;prof+=p.size();cout<<g<<" profiles=";for(auto [n,d]:p)cout<<n<<":"<<d<<",";cout<<"\n";}}cerr<<"tested="<<tested<<" survivors="<<surv<<" profiles="<<prof<<"\n";}
