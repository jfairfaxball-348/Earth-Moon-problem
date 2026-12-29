// Independent canonical 7-colour partition check: every admissible S misses a colour.
#include <bits/stdc++.h>
using namespace std;int pc(int x){return __builtin_popcount((unsigned)x);}
using G=array<int,14>;
bool clique(G &a,int S){for(int v=0;v<14;v++)if((S>>v&1)&&pc(a[v]&S)!=pc(S)-1)return false;return true;}
G parse(string s){G a{};int i=0;for(int v=1;v<14;v++)for(int u=0;u<v;u++,i++)if((s[1+i/6]-63)>>(5-i%6)&1){a[v]|=1<<u;a[u]|=1<<v;}return a;}
int main(){set<G>gs;string s;while(cin>>s){G a=parse(s);gs.insert(a);int e=0;for(int m:a)e+=pc(m);if(e!=92)continue;
 for(int u=0;u<14;u++)for(int v=u+1;v<14;v++)if(!(a[u]>>v&1)&&pc(a[u])<8&&pc(a[v])<8){G b=a;b[u]|=1<<v;b[v]|=1<<u;bool ok=true;for(int S=0;S<(1<<14);S++)if(pc(S)==7&&clique(b,S)){ok=false;break;}if(ok)gs.insert(b);}}
 long long count[9]{},parts=0,fail=0;for(G a:gs){vector<int> K6;int V=0;for(int i=0;i<14;i++)if(pc(a[i])<8)V|=1<<i;
 for(int S=0;S<(1<<14);S++)if(pc(S)==6&&clique(a,S))K6.push_back(S);
 // compute downward closure from complements of all seven colour classes.
 static bool good[1<<14];fill(good,good+(1<<14),false);array<int,7>C{};vector<int>order(14);iota(order.begin(),order.end(),0);sort(order.begin(),order.end(),[&](int u,int v){return pc(a[u])>pc(a[v]);});
 function<void(int,int)>dfs=[&](int k,int used){if(k==14){assert(used==7);parts++;for(int x:C)good[((1<<14)-1)^x]=true;return;}int v=order[k];for(int j=0;j<min(7,used+1);j++)if(!(a[v]&C[j])){C[j]|=1<<v;dfs(k+1,max(used,j+1));C[j]^=1<<v;}};
 dfs(0,0);for(int u=0;u<14;u++)for(int S=0;S<(1<<14);S++)if(!(S>>u&1))good[S]|=good[S|(1<<u)];
 for(int S=V;S;S=(S-1)&V){int k=pc(S);if(k!=7&&k!=8)continue;bool ok=true;for(int C:K6)if((C&S)==C)ok=false;if(!ok)continue;count[k]++;if(!good[S])fail++;}
 }
 cerr<<"graphs "<<gs.size()<<" partitions "<<parts<<" k7 "<<count[7]<<" k8 "<<count[8]<<" fail "<<fail<<"\n";
}
