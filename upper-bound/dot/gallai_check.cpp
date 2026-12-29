#include<bits/stdc++.h>
using namespace std;int pc(int x){return __builtin_popcount((unsigned)x);}
int main(){string s;long long total=0,ok=0;while(cin>>s){int n=s[0]-63;int a[10]{};for(int j=1,k=0;j<n;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1){a[i]|=1<<j;a[j]|=1<<i;}total++;
 int disc[10]{},low[10]{},clk=0;vector<pair<int,int>>st;bool valid=true;
 function<void(int,int)>dfs=[&](int u,int p){disc[u]=low[u]=++clk;for(int v=0;v<n&&valid;v++)if(v!=p&&(a[u]>>v&1)){if(!disc[v]){st.push_back({u,v});dfs(v,u);if(!valid)return;low[u]=min(low[u],low[v]);if(low[v]>=disc[u]){
  int M=0,e=0,deg[10]{};while(true){auto[x,y]=st.back();st.pop_back();M|=(1<<x)|(1<<y);e++;deg[x]++;deg[y]++;if(x==u&&y==v)break;}int k=pc(M);bool clique=2*e==k*(k-1)&&k<=6,odd=k%2;for(int i=0;i<n;i++)if(M>>i&1)odd&=deg[i]==2;valid&=clique||odd;
 }}else if(disc[v]<disc[u]){st.push_back({u,v});low[u]=min(low[u],disc[v]);}}};
 for(int i=0;i<n&&valid;i++)if(!disc[i])dfs(i,-1);if(valid){cout<<s<<'\n';ok++;}
 }cerr<<"total "<<total<<" gallai "<<ok<<"\n";}
