// Boolean Left--Right planarity test with a deletion-minimal obstruction.
// Based on Brandes's LR algorithm; conventions cross-checked against
// the NetworkX BSD-licensed implementation (see em-networkx-LICENSE).
#include <algorithm>
#include <climits>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
struct Interval { int lo=-1,hi=-1; bool empty() const { return lo<0 && hi<0; } };
struct Pair { Interval l,r; int uid=0; };
struct E { int a,b,src=-1,dst=-1,low=0,low2=0,depth=0,bottom=0,first=-1,ref=-1; };
class LR {
    int count,token=0;
    std::vector<E> e;
    std::vector<int> par,ht,roots;
    std::vector<std::vector<int>> nb,out;
    std::vector<Pair> st;
    int top() const { return st.empty()?0:st.back().uid; }
    int lp(int a) const { return a>=0?e[a].low:INT_MAX; }
    void orient(int u) {
        const int p=par[u];
        for(int z:nb[u]) {
            auto &g=e[z];
            if(g.src>=0) continue;
            const int v=(g.a==u)?g.b:g.a;
            g.src=u;g.dst=v;g.low=g.low2=ht[u];out[u].push_back(z);
            if(ht[v]<0) {par[v]=z;ht[v]=ht[u]+1;orient(v);}
            else g.low=ht[v];
            g.depth=2*g.low+(g.low2<ht[u]);
            if(p<0) continue;
            auto &a=e[p];
            if(g.low<a.low) { a.low2=std::min(a.low,g.low2);a.low=g.low; }
            else if(g.low>a.low) a.low2=std::min(a.low2,g.low);
            else a.low2=std::min(a.low2,g.low2);
        }
    }
    bool conflict(const Interval &a,int z) const {return a.hi>=0 && e[a.hi].low>e[z].low;}
    bool glue(int z,int p) {
        Pair a;
        do {
            if(st.empty()) throw 1;
            auto b=st.back();st.pop_back();
            if(!b.l.empty()) std::swap(b.l,b.r);
            if(!b.l.empty()) return false;
            if(b.r.lo<0) throw 2;
            if(lp(b.r.lo)>lp(p)) {
                if(a.r.empty()) a.r=b.r;
                else if(a.r.lo>=0) e[a.r.lo].ref=b.r.hi;
                a.r.lo=b.r.lo;
            } else e[b.r.lo].ref=e[p].first;
        } while(top()!=e[z].bottom);
        while(!st.empty() && (conflict(st.back().l,z)||conflict(st.back().r,z))) {
            auto b=st.back();st.pop_back();
            if(conflict(b.r,z)) std::swap(b.l,b.r);
            if(conflict(b.r,z)) return false;
            if(a.r.lo>=0) e[a.r.lo].ref=b.r.hi;
            if(b.r.lo>=0) a.r.lo=b.r.lo;
            if(a.l.empty()) a.l=b.l;
            else if(a.l.lo>=0) e[a.l.lo].ref=b.l.hi;
            a.l.lo=b.l.lo;
        }
        if(!a.l.empty() || !a.r.empty()) {a.uid=++token;st.push_back(a);}
        return true;
    }
    void retire(int z) {
        const int u=e[z].src;
        while(!st.empty() && std::min(lp(st.back().l.lo),lp(st.back().r.lo))==ht[u]) st.pop_back();
        if(!st.empty()) {
            auto &p=st.back();int guard=0;
            while(p.l.hi>=0 && e[p.l.hi].dst==u) {p.l.hi=e[p.l.hi].ref;if(++guard>(int)e.size()) throw 3;}
            if(p.l.hi<0 && p.l.lo>=0) {e[p.l.lo].ref=p.r.lo;p.l.lo=-1;}
            guard=0;
            while(p.r.hi>=0 && e[p.r.hi].dst==u) {p.r.hi=e[p.r.hi].ref;if(++guard>(int)e.size()) throw 4;}
            if(p.r.hi<0 && p.r.lo>=0) {e[p.r.lo].ref=p.l.lo;p.r.lo=-1;}
        }
        if(e[z].low<ht[u]) {
            if(st.empty()) throw 5;
            const int l=st.back().l.hi,r=st.back().r.hi;
            e[z].ref=(l>=0 && (r<0 || lp(l)>lp(r)))?l:r;
        }
    }
    bool test(int u) {
        const int p=par[u];
        for(int z:out[u]) {
            auto &q=e[z];const int v=q.dst;
            q.bottom=top();
            if(z==par[v]) { if(!test(v)) return false; }
            else {q.first=z;Pair a;a.r={z,z};a.uid=++token;st.push_back(a);}
            if(q.low<ht[u]) {
                if(p<0) throw 6;
                if(z==out[u].front()) e[p].first=q.first;
                else if(!glue(z,p)) return false;
            }
        }
        if(p>=0) retire(p);
        return true;
    }
public:
    LR(int n,const int* uv,const std::vector<int> &live):
        count(n),par(n,-1),ht(n,-1),nb(n),out(n) {
        e.reserve(live.size());st.reserve(live.size());
        for(int x:live) {
            int u=uv[2*x],v=uv[2*x+1];
            if(u<0||v<0||u>=n||v>=n||u==v) throw 7;
            const int j=e.size();e.push_back({u,v});nb[u].push_back(j);nb[v].push_back(j);
        }
    }
    bool planar() {
        if(count>2 && (int)e.size()>3*count-6) return false;
        for(int u=0;u<count;++u) if(ht[u]<0) {ht[u]=0;roots.push_back(u);orient(u);}
        for(auto &q:out) std::stable_sort(q.begin(),q.end(),[&](int a,int b){return e[a].depth<e[b].depth;});
        for(int u:roots) if(!test(u)) return false;
        return true;
    }
};
bool pl(int n,const int *uv,const std::vector<int> &live) {return LR(n,uv,live).planar();}
}
extern "C" int em_planar_bool(int n,int m,const int *uv,int witness,int *out) {
    try {
        if(n<0 || n>240 || m<0) return -1;
        std::vector<int> live(m);
        for(int i=0;i<m;++i)live[i]=i;
        if(pl(n,uv,live)) return 1;
        if(!witness) return 0;
        // Coarse monotone shrinking followed by exact one-edge deletion.
        int batch=m/4;
        while(batch>=4 && live.size()>36) {
            for(int j=0;j<(int)live.size();) {
                const int k=std::min((int)live.size(),j+batch);
                std::vector<int> t(live);t.erase(t.begin()+j,t.begin()+k);
                if(!pl(n,uv,t))live.swap(t);
                else j=k;
            }
            batch/=2;
        }
        for(int j=0;j<(int)live.size();) {
            std::vector<int> t(live);t.erase(t.begin()+j);
            if(!pl(n,uv,t))live.swap(t);
            else ++j;
        }
        out[0]=live.size();
        for(int i=0;i<(int)live.size();++i)out[i+1]=live[i];
        return 0;
    } catch(...) {return -1;}
}
