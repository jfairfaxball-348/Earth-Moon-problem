// K6-free 7-critical J14 e47: L is a 6-Ore graph on11 and exterior independent triple degree6.
#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
int pc(int x){return __builtin_popcount((unsigned)x);}
using G=vector<int>;void add(G&a,int i,int j){a[i]|=1<<j;a[j]|=1<<i;}
vector<int> comps(G&a,int S){vector<int>v;while(S){int C=S&-S;for(int last=0;last!=C;){last=C;for(int u=0;u<(int)a.size();u++)if(C>>u&1)C|=a[u]&S;}v.push_back(C);S^=C;}return v;}
bool gallai(G&a,int S){if(pc(S)<=2)return true;auto V=comps(a,S);if(V.size()>1){for(int C:V)if(!gallai(a,C))return false;return true;}
 for(int u=0;u<(int)a.size();u++)if(S>>u&1){V=comps(a,S^(1<<u));if(V.size()>1){for(int C:V)if(!gallai(a,C|(1<<u)))return false;return true;}}
 bool cl=true,cy=pc(S)%2;for(int u=0;u<(int)a.size();u++)if(S>>u&1){int d=pc(a[u]&S);cl&=d==pc(S)-1;cy&=d==2;}return cl||cy;}
bool cl(G&a,int S){for(int u=0;u<(int)a.size();u++)if(S>>u&1)if(pc(a[u]&S)!=pc(S)-1)return false;return true;}
string g6(G&a){string s(1,char(a.size()+63));int b=0,k=0;for(int j=1;j<(int)a.size();j++)for(int i=0;i<j;i++){b=b*2+(a[i]>>j&1);if(++k==6){s+=char(b+63);b=k=0;}}if(k)s+=char((b<<(6-k))+63);return s;}
int main(){
 for(int split=1;split<=2;split++){
  // 0..3 K4; endpoints4,5; B clique 6..10 split 1+4 or2+3.
  G L(11);for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)add(L,i,j);
  for(int i=0;i<4;i++){add(L,i,4);add(L,i,5);}
  for(int i=6;i<11;i++)for(int j=i+1;j<11;j++)add(L,i,j);
  for(int i=6;i<11;i++)add(L,i,i<6+split?4:5);
  vector<array<int,6>> parts;array<int,6> C{};vector<int>order(11);iota(order.begin(),order.end(),0);sort(order.begin(),order.end(),[&](int a,int b){return pc(L[a])>pc(L[b]);});
  function<void(int,int)>dfs=[&](int k,int used){if(k==11){if(used==6)parts.push_back(C);return;}int v=order[k];for(int j=0;j<min(6,used+1);j++)if(!(C[j]&L[v])){C[j]|=1<<v;dfs(k+1,max(used,j+1));C[j]^=1<<v;}};
  dfs(0,0);int blocks=(parts.size()+63)/64;vector<int>rows;vector<vector<U>>mask;
  vector<int>c5;for(int S=0;S<2048;S++)if(pc(S)==5&&cl(L,S))c5.push_back(S);
  int cap[11];for(int u=0;u<11;u++)cap[u]=8-pc(L[u]);
  for(int S=0;S<2048;S++)if(pc(S)==6){
   bool ok=true;for(int u=0;u<11;u++)if((S>>u&1)&&cap[u]==0)ok=false;for(int q:c5)if((S&q)==q)ok=false;if(!ok)continue;
   rows.push_back(S);vector<U>Q(blocks);
   for(int i=0;i<(int)parts.size();i++){bool b=true;for(int x:parts[i])if(!(x&S))b=false;if(b)Q[i>>6]|=1ull<<(i&63);}
   mask.push_back(Q);
  }
  long long valid=0,no6=0,gbad=0,pass=0;
  for(int i=0;i<(int)rows.size();i++)for(int j=i;j<(int)rows.size();j++){
   bool ok=true;for(int u=0;u<11;u++)if(((rows[i]>>u&1)+(rows[j]>>u&1))>cap[u])ok=false;if(!ok)continue;
   for(int k=j;k<(int)rows.size();k++){
    ok=true;for(int u=0;u<11;u++)if(((rows[i]>>u&1)+(rows[j]>>u&1)+(rows[k]>>u&1))>cap[u])ok=false;if(!ok)continue;valid++;
    for(int z=0;z<blocks;z++){U want=(z==blocks-1&&parts.size()%64)?(1ull<<(parts.size()%64))-1:~0ull;if((mask[i][z]|mask[j][z]|mask[k][z])!=want){ok=false;break;}}
    if(!ok)continue;no6++;
    G J=L;J.resize(14);int rs[3]={rows[i],rows[j],rows[k]};for(int t=0;t<3;t++)for(int u=0;u<11;u++)if(rs[t]>>u&1)add(J,u,11+t);
    int low=0;for(int u=0;u<14;u++)if(pc(J[u])==6)low|=1<<u;
    if(!gallai(J,low)){gbad++;continue;}pass++;cout<<g6(J)<<"\n";
   }
  }
  cerr<<"split "<<split<<" Lparts "<<parts.size()<<" rows "<<rows.size()<<" triples "<<valid<<" no6 "<<no6<<" gallai_bad "<<gbad<<" pass "<<pass<<"\n";
 }
}
