// exact test: every S,|S|>=3, has e(S)<=6|S|-12. stdin: n m, edges.
#include <bits/stdc++.h>
using namespace std; int n,m; vector<int>a,b,o; vector<vector<int>>in; vector<int>od;
vector<int> P,E,Q;
bool freeone(int src,int u,int v,int skip){ // move one out-edge away from src to a vertex !=u,v with outdeg<6
  fill(P.begin(),P.end(),-1);Q.clear();Q.push_back(src);P[src]=src;
  for(size_t q=0;q<Q.size();q++){int x=Q[q];
    for(int e:in[x]) if(e!=skip&&o[e]==x){int y=a[e]^b[e]^x; if(P[y]>=0)continue;P[y]=x;E[y]=e;
      if(y!=u&&y!=v&&od[y]<6){int c=y;while(c!=src){o[E[c]]=c;c=P[c];}od[src]--;od[y]++;return true;}
      if(y!=u&&y!=v)Q.push_back(y); else P[y]=-1;}}
  return false;}
int main(){cin>>n>>m;a.resize(m);b=a;o=a;in.resize(n);od.assign(n,0);P.resize(n);E.resize(n);
 for(int i=0;i<m;i++){cin>>a[i]>>b[i];in[a[i]].push_back(i);in[b[i]].push_back(i);}
 for(int i=0;i<m;i++){o[i]=-1; int x=od[a[i]]<od[b[i]]?a[i]:b[i]; 
   if(od[x]>=6){ if(!freeone(x,-1,-1,-1)){puts("VIOLATION e(S)>6|S|");return 1;}} o[i]=x;od[x]++;}
 int bad=0;
 for(int i=0;i<m;i++){int u=a[i],v=b[i];int ow=o[i];od[ow]--;o[i]=-1; bool ok=true;
   while(ok&&od[u])ok=freeone(u,u,v,i)||false; while(ok&&od[v])ok=freeone(v,u,v,i)||false;
   if(ok){ // strictness: every other w reaches spare
     vector<char>g(n,0);vector<int>q;for(int w=0;w<n;w++)if(w!=u&&w!=v&&od[w]<6){g[w]=1;q.push_back(w);}
     for(size_t h=0;h<q.size();h++){int y=q[h];for(int e:in[y])if(o[e]>=0&&o[e]!=y){int w=o[e];if(w!=u&&w!=v&&!g[w]){g[w]=1;q.push_back(w);}}}
     for(int w=0;w<n;w++)if(w!=u&&w!=v&&!g[w])ok=false;}
   if(!ok)bad++;
   int x=od[u]<6?u:v; o[i]=x;od[x]++; if(od[x]>6)abort();}
 printf("%s bad_edges=%d\n",bad?"VIOLATION":"OK",bad);return bad?1:0;}
