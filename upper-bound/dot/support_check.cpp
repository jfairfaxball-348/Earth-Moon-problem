// Independent checker: independent colour classes and bipartite remainder.
// Run with graph6 input and min order, compare surviving graph6/profile sets.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
int pop(int a){return __builtin_popcount((unsigned)a);}
int main(int argc,char**argv){
 int lo=argc>1?stoi(argv[1]):17;string g;int tested=0,survive=0,profiles=0;
 while(cin>>g){int h=g[0]-63, all=(1<<h)-1,e=0;vector<int>a(h);
  int k=0;for(int j=1;j<h;j++)for(int i=0;i<j;i++,k++)if(((g[1+k/6]-63)>>(5-k%6))&1){a[i]|=1<<j;a[j]|=1<<i;e++;}
  tested++;
  vector<int> independent,eU(all+1);vector<char>bip(all+1);
  for(int u=0;u<=all;u++){
   int cnt=0;for(int i=0;i<h;i++)if(u>>i&1)cnt+=pop(a[i]&u);eU[u]=cnt/2;
   if(!cnt)independent.push_back(u);
   // Flood each component using alternating parity; a parity conflict -> not bipartite.
   int remaining=u, color[2]={0,0};bool ok=true;
   while(remaining&&ok){
    int front=remaining&-remaining,par=0;
    while(front){
     if(front&color[1-par]){ok=false;break;}
     color[par]|=front;remaining&=~front;
     int next=0;for(int i=0;i<h;i++)if(front>>i&1)next|=a[i]&u;
     if(next&color[par]){ok=false;break;}
     front=next&remaining;par^=1;
    }
   }
   bip[u]=ok;
  }
  vector<int> fourth;
  for(int i:independent)for(int j:independent)if(!(i&j)&&bip[all^(i|j)]){fourth.push_back(i);break;}
  if(fourth.empty())continue; // not 4-colourable
  vector<int>s4,s5;
  for(int u=0;u<=all;u++)if(pop(u)==4||pop(u)==5){
   bool ok=true;for(int z:fourth)if(!(u&z)){ok=false;break;}
   if(ok)(pop(u)==4?s4:s5).push_back(u);
  }
  if(s4.empty())continue;
  vector<pair<int,int>>p;
  for(int n=lo;n<=40;n++)for(int d=1;d<=n;d++){
   if((7*n+d)%2)continue;int ef=(7*n+d)/2;
   if(7*ef<27*n-13)continue;
   bool ok=true;
   for(int u=0;u<=all&&ok;u++){
    int x=4,y=5;
    for(int s:s4)x=min(x,pop(u&s));
    y=x;for(int s:s5)y=min(y,pop(u&s));
    if(ef+eU[u]+x*d+y*(n-d)>6*(n+pop(u))-12)ok=false;
   }
   if(ok)p.emplace_back(n,d);
  }
  if(!p.empty()){survive++;profiles+=p.size();cout<<g<<" profiles=";for(auto [n,d]:p)cout<<n<<":"<<d<<",";cout<<"\n";}
 }
 cerr<<"independent checker tested="<<tested<<" survivors="<<survive<<" profiles="<<profiles<<"\n";
}
