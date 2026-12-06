#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using U=uint32_t;
static int bits(U x){return __builtin_popcount(x);}
struct Side {
    vector<int> v,ord;
    vector<U> N;
    int seamA,seamB;
    vector<array<unsigned char,8>> best;
    int pal[2]={0,0};
    Side(U sub,vector<U>& adj,int a,int b){
        for(int i=0;i<(int)adj.size();++i)if((sub>>i)&1){if(i==a)seamA=v.size();if(i==b)seamB=v.size();v.push_back(i);}
        N.resize(v.size());ord.resize(v.size());iota(ord.begin(),ord.end(),0);
        for(int i=0;i<(int)v.size();++i)for(int j=0;j<(int)v.size();++j)if((adj[v[i]]>>v[j])&1)N[i]|=1u<<j;
        // Fixed vertex order makes each unlabeled partition occur once.
        stable_sort(ord.begin(),ord.end(),[&](int i,int j){return bits(N[i])>bits(N[j]);});
        best.resize(1u<<v.size());for(auto& p:best)p.fill(99);
        vector<U> C; walk(0,C);
    }
    void ingest(const vector<U>& C){
        int A=0,B=0;
        while(!((C[A]>>seamA)&1))++A;
        while(!((C[B]>>seamB)&1))++B;
        int t=(A!=B);++pal[t];
        array<unsigned,32> bitClass{};
        for(int i=0;i<(int)C.size();i++)for(int j=0;j<(int)v.size();j++)if((C[i]>>j)&1)bitClass[j]=1u<<i;
        const int k=best.size(); vector<unsigned> collect(k);
        for(int M=0;M<k;M++){
            if(M){int q=__builtin_ctz((unsigned)M);collect[M]=collect[M^(1u<<q)]|bitClass[q];}
            unsigned mask=collect[M];int f=(bool(mask&(1u<<A))?1:0)|(t&&bool(mask&(1u<<B))?2:0);
            unsigned char r=bits(mask&~((1u<<A)|(1u<<B)));
            auto& x=best[M][4*t+f];x=min(x,r);
        }
    }
    void walk(int d,vector<U>& C){
        if(d==(int)ord.size()){ingest(C);return;}
        int vtx=ord[d];U z=1u<<vtx;
        int k=C.size();for(int i=0;i<k;i++)if(!(N[vtx]&C[i])){
            C[i]|=z;walk(d+1,C);C[i]^=z;
        }
        if(k<9){C.push_back(z);walk(d+1,C);C.pop_back();}
    }
    vector<U> global_lookup(int n) const {
        vector<U> powers(n);for(int t=0;t<(int)v.size();t++)powers[v[t]]=1u<<t;
        vector<U> z(1u<<n);
        for(U mask=1;mask<z.size();mask++){int i=__builtin_ctz(mask);z[mask]=z[mask^(1u<<i)]|powers[i];}
        return z;
    }
};
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    int count;cin>>count;
    while(count--){
        int n,m,a,b,hi;U X,Y;cin>>n>>m>>a>>b>>hi>>X>>Y;
        auto S=(1u<<a)|(1u<<b);
        if(n>23||((X&Y)!=S)||((X|Y)!=((1u<<n)-1)))return 2;
        vector<U> e(n);for(int i=0;i<m;i++){int u,v;cin>>u>>v;e[u]|=1u<<v;e[v]|=1u<<u;}
        for(int i=0;i<n;i++)if(((X&~Y)>>i&1)&&(e[i]&(Y&~X)))return 3;
        Side L(X,e,a,b),R(Y,e,a,b);
        auto left=L.global_lookup(n),right=R.global_lookup(n);
        vector<unsigned char> omega(1u<<n);
        for(U Q=1;Q<omega.size();Q++){
           int v=__builtin_ctz(Q);U B=Q&(Q-1);
           omega[Q]=max(omega[B],static_cast<unsigned char>(1+omega[B&e[v]]));
        }
        array<int,9> low{},upper{};
        array<long long,9> tested{},need{},clique{},small_cut{};
        array<vector<U>,9> remain,claimed_clique;
        for(int k=2;k<=8;k++){
           low[k]=10-k;
           upper[k]=(15+6*k-k*(k-1)/2)/k;
           if(k==2)upper[k]=hi;
        }
        for(U W=0;W<(1u<<n);W++){
           int o=bits(W);if(o<2||o>hi)continue;
           const auto &l=L.best[left[W]],&r=R.best[right[W]];
           int mincol=99;
           for(int t=0;t<2;t++)for(int i=0;i<(t?4:2);i++)if(l[4*t+i]<99)
              for(int j=0;j<(t?4:2);j++)if(r[4*t+j]<99)
                mincol=min(mincol,bits(i|j)+max(l[4*t+i],r[4*t+j]));
           if(mincol==99)return 4;
           for(int k=2;k<=8;k++){
              if(o<low[k]||o>upper[k])continue;
              tested[k]++;if(mincol<low[k])continue;
              need[k]++;if(omega[W]+k>=9){clique[k]++;claimed_clique[k].push_back(W);continue;}
              if(k==3 && m+o*k+k*(k-1)/2==6*(n+k)-12 && (W&S)!=S){small_cut[k]++;continue;}
              remain[k].push_back(W);
           }
        }
        cout<<"[";
        for(int k=2;k<=8;k++){
           if(k!=2)cout<<",";
           cout<<"{\"k\":"<<k<<",\"lo\":"<<low[k]<<",\"hi\":"<<upper[k]
               <<",\"tested\":"<<tested[k]<<",\"pressure\":"<<need[k]
               <<",\"clique\":"<<clique[k]<<",\"cut\":"<<small_cut[k]<<",\"masks\":[";
           for(int j=0;j<(int)remain[k].size();j++){if(j)cout<<",";cout<<remain[k][j];}
           cout<<"],\"clique_masks\":[";
           for(int j=0;j<(int)claimed_clique[k].size();j++){if(j)cout<<",";cout<<claimed_clique[k][j];}
           cout<<"]}";
        }
        cout<<"]\n"<<flush;
    }
}
