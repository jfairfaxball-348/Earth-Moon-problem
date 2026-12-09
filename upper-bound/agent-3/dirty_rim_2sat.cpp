// Standalone finite audit of clique-support omission constraints.
// g++ -O3 -std=c++17 dirty_rim_2sat.cpp -o dirty_rim_2sat
// ./dirty_rim_2sat 8
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
using Graph = vector<unsigned>;
struct Formula {
    int n, vars=0;
    int id[11][11];
    vector<pair<int,int>> clauses;
    // Literal 2*i = omit arc i; 2*i+1 = retain arc i.
    Formula(const Graph& g): n(g.size()) {
        for (int a=0;a<n;++a) for(int b=0;b<n;++b) id[a][b]=-1;
        for(int a=0;a<n;++a) for(int b=0;b<n;++b)
            if((g[a]>>b)&1U) id[a][b]=vars++;
        for(int z=0;z<n;++z) for(int x=0;x<n;++x) if(id[z][x]>=0)
            for(int y=x+1;y<n;++y) if(id[z][y]>=0) {
                // A site can omit at most one outgoing arc.
                clauses.emplace_back(2*id[z][x]+1,2*id[z][y]+1);
                // Nonadjacent recipients cannot retain arcs to the same site.
                if(!((g[x]>>y)&1U)) clauses.emplace_back(2*id[x][z],2*id[y][z]);
            }
    }
    bool sat(int extra=-1, int low=-1) const {
        vector<vector<int>> out(2*vars), rev(2*vars);
        auto arc=[&](int a,int b){out[a].push_back(b);rev[b].push_back(a);};
        for(auto [a,b]:clauses){arc(a^1,b);arc(b^1,a);}
        if(extra>=0) arc(extra^1,extra);
        if(low>=0) for(int b=0;b<n;++b) if(id[low][b]>=0)
            arc(2*id[low][b],2*id[low][b]+1);
        vector<int> seen(2*vars,0),order,comp(2*vars,-1);
        auto dfs=[&](auto&& self,int a)->void{seen[a]=1;for(int b:out[a])if(!seen[b])self(self,b);order.push_back(a);};
        auto rdfs=[&](auto&& self,int a,int c)->void{comp[a]=c;for(int b:rev[a])if(comp[b]<0)self(self,b,c);};
        for(int a=0;a<2*vars;++a)if(!seen[a])dfs(dfs,a);
        int c=0;for(auto it=order.rbegin();it!=order.rend();++it)if(comp[*it]<0)rdfs(rdfs,*it,c++);
        for(int a=0;a<vars;++a)if(comp[2*a]==comp[2*a+1])return false;
        return true;
    }
};
void edge(Graph& g,int a,int b){g[a]|=1U<<b;g[b]|=1U<<a;}
bool codegree_ok(const Graph& g){
    for(int a=0;a<(int)g.size();++a)for(int b=a+1;b<(int)g.size();++b)
        if(!((g[a]>>b)&1U)&&__builtin_popcount(g[a]&g[b])>=3)return false;
    return true;
}
bool coverage(const Graph& g,const Formula& f){
    // A triangle edge is supported even if both its endpoint arcs are omitted:
    // both endpoints then retain arcs to every common neighbour.
    for(int a=0;a<(int)g.size();++a)for(int b=a+1;b<(int)g.size();++b)
        if(f.id[a][b]>=0 && !(g[a]&g[b]))
            if(!f.sat(2*f.id[a][b]+1)&&!f.sat(2*f.id[b][a]+1))return false;
    return true;
}
int main(int argc,char**argv){
    int maxn=argc>1?atoi(argv[1]):8;assert(maxn>=4&&maxn<=8);
    Graph prism(6);for(int i=0;i<3;++i){edge(prism,i,(i+1)%3);edge(prism,i+3,(i+1)%3+3);edge(prism,i,i+3);}
    Formula p(prism);assert(p.sat());assert(!coverage(prism,p));
    for(int i=0;i<3;++i){assert(!p.sat(2*p.id[i][i+3]+1));assert(!p.sat(2*p.id[i+3][i]+1));}
    cout<<"Prism controls PASS\n";
    cout<<"n chords labelled_graphs sat_locks full_edge_coverage possible_low\n";
    for(int n=4;n<=maxn;++n){
        Graph base(n);for(int i=0;i<n;++i)edge(base,i,(i+1)%n);
        vector<pair<int,int>> chords;for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)if(!((base[i]>>j)&1U))chords.emplace_back(i,j);
        vector<array<int64_t,4>> counts(chords.size()+1);
        for(uint32_t mask=0;mask<(1U<<chords.size());++mask){
            Graph g=base;int d=__builtin_popcount(mask);++counts[d][0];
            for(unsigned k=0;k<chords.size();++k)if((mask>>k)&1U)edge(g,chords[k].first,chords[k].second);
            if(!codegree_ok(g))continue;
            Formula f(g);if(!f.sat())continue;++counts[d][1];
            if(!coverage(g,f))continue;++counts[d][2];
            for(int l=0;l<n;++l)if(f.sat(-1,l)){++counts[d][3];break;}
        }
        for(int d=0;d<(int)counts.size();++d){cout<<n<<' '<<d;for(auto v:counts[d])cout<<' '<<v;cout<<'\n';}
    }
}
