#include <algorithm>
#include <iostream>
#include <queue>
#include <tuple>
#include <vector>
using namespace std;
struct Arc{int v, rev, c;};
struct Flow{
 vector<vector<Arc>> G; vector<int> l,it;
 Flow(int n):G(n),l(n),it(n){}
 void add(int u,int v,int c){G[u].push_back({v,(int)G[v].size(),c});G[v].push_back({u,(int)G[u].size()-1,0});}
 bool bfs(int s,int t){fill(l.begin(),l.end(),-1);queue<int> q;q.push(s);l[s]=0;while(!q.empty()){int u=q.front();q.pop();for(auto e:G[u])if(e.c&&l[e.v]<0){l[e.v]=l[u]+1;q.push(e.v);}}return l[t]>=0;}
 int dfs(int u,int t,int c){if(u==t)return c;for(int&i=it[u];i<(int)G[u].size();++i){Arc&e=G[u][i];if(e.c&&l[e.v]==l[u]+1){int r=dfs(e.v,t,min(c,e.c));if(r){e.c-=r;G[e.v][e.rev].c+=r;return r;}}}return 0;}
 int maxf(int s,int t){int r=0;while(bfs(s,t)){fill(it.begin(),it.end(),0);int r0;while((r0=dfs(s,t,100000)))r+=r0;}return r;}
};
int main(){
 int n,m,u,v;if(!(cin>>n>>m))return 2;vector<pair<int,int>> F;for(int i=0;i<m;i++){cin>>u>>v;F.emplace_back(u,v);}
 int s=n+m,t=s+1, best=-999999;vector<int> out;
 for(int i=0;i<n-2;i++)for(int j=i+1;j<n-1;j++)for(int k=j+1;k<n;k++){
  Flow a(t+1);for(int u=0;u<n;u++)a.add(u,t,6);
  for(int l=0;l<m;l++){a.add(s,n+l,1);a.add(n+l,F[l].first,10000);a.add(n+l,F[l].second,10000);}
  for(int z:{i,j,k})a.add(s,z,10000);
  int val=m-a.maxf(s,t);if(val>best){best=val;out.clear();for(int u=0;u<n;u++)if(a.l[u]>=0)out.push_back(u);}
 }
 cout<<best;for(int u:out)cout<<" "<<u;cout<<endl;
}
