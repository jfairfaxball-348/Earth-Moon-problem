#include <algorithm>
#include <array>
#include <iostream>
#include <queue>
#include <set>
#include <utility>
#include <vector>

struct Dinic {
    struct Edge { int endpoint, residual, reverse; };
    std::vector<std::vector<Edge>> graph;
    std::vector<int> level, next;
    explicit Dinic(int n):graph(n),level(n),next(n){}
    void append(int u, int v, int cap) {
        graph[u].push_back({v,cap,(int)graph[v].size()});
        graph[v].push_back({u,0,(int)graph[u].size()-1});
    }
    bool levels(int s,int t) {
        std::fill(level.begin(),level.end(),-1);
        std::queue<int> q; level[s]=0; q.push(s);
        while(!q.empty()){
            int u=q.front();q.pop();
            for(const auto &a:graph[u]) if(a.residual>0 && level[a.endpoint]<0) {
                level[a.endpoint]=level[u]+1;q.push(a.endpoint);
            }
        }
        return level[t]>=0;
    }
    int route(int u,int t,int budget) {
        if(u==t) return budget;
        for(int &i=next[u];i<(int)graph[u].size();++i) {
            auto &a=graph[u][i];if(a.residual<=0||level[a.endpoint]!=level[u]+1)continue;
            int f=route(a.endpoint,t,std::min(a.residual,budget));
            if(f){a.residual-=f;graph[a.endpoint][a.reverse].residual+=f;return f;}
        }
        return 0;
    }
    int flow(int s,int t) {
        int f=0;
        while(levels(s,t)) {
            std::fill(next.begin(),next.end(),0);
            while(int x=route(s,t,1000000))f+=x;
        }
        return f;
    }
};

int main(){
    int n,m;if(!(std::cin>>n>>m)||n<3||m<0)return 2;
    constexpr int INF=1000000;
    int s=n+m,t=s+1;
    Dinic base(t+1);std::vector<std::pair<int,int>>es;std::vector<std::vector<int>> adj(n);
    for(int i=0;i<m;++i){
        int u,v;if(!(std::cin>>u>>v)||u<0||v<0||u>=n||v>=n||u==v)return 2;
        base.append(s,n+i,1);base.append(n+i,u,INF);base.append(n+i,v,INF);
        adj[u].push_back(v);adj[v].push_back(u);es.push_back({u,v});
    }
    for(int u=0;u<n;++u)base.append(u,t,6);
    std::set<std::array<int,3>> triples;
    for(int v=0;v<n;++v)for(int i=0;i<(int)adj[v].size();++i)for(int j=i+1;j<(int)adj[v].size();++j){
        std::array<int,3>A{v,adj[v][i],adj[v][j]};std::sort(A.begin(),A.end());triples.insert(A);
    }
    int checked=0;
    for(auto A:triples){
        Dinic net=base;
        for(int u:A)net.append(s,u,INF);
        int f=net.flow(s,t);++checked;
        if(m-f>-12){
            int vertices=0,edges=0;
            for(int u=0;u<n;++u)vertices+=net.level[u]>=0;
            for(auto e:es)edges+=(net.level[e.first]>=0 && net.level[e.second]>=0);
            if(edges-6*vertices!=m-f||edges<=6*vertices-12)return 3;
            std::cout<<"VIOLATION "<<vertices<<" "<<edges<<" "<<checked<<"\n";
            for(int u=0;u<n;++u)if(net.level[u]>=0)std::cout<<u<<" ";
            std::cout<<"\n";return 0;
        }
    }
    std::cout<<"NO_DENSITY_VIOLATION "<<checked<<"\n";
}
