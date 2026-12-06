#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#include <cassert>
using namespace std;
struct Edge {int u,v;};
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    int n,m,np; if(!(cin>>n>>m>>np))return 2;
    if(n<2||n>64||m<0||np<1)return 2;
    vector<Edge>E; vector<vector<int>>adj(n,vector<int>(n));
    for(int i=0;i<m;i++){int u,v;cin>>u>>v;if(!(0<=u&&u<v&&v<n)||adj[u][v])return 2;
        adj[u][v]=adj[v][u]=1;E.push_back({u,v});}
    vector<Edge>L;
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(!adj[i][j])L.push_back({i,j});
    int w=(np+63)/64, s=L.size();
    vector<vector<uint64_t>>A(s,vector<uint64_t>(w));
    for(int i=0;i<np;i++){
        vector<int>p(n);for(int& c:p){cin>>c;if(c<0||c>=9)return 2;}
        for(auto e:E)if(p[e.u]==p[e.v])return 3;
        for(int j=0;j<s;j++)if(p[L[j].u]==p[L[j].v]) A[j][i/64]|=1ULL<<(i%64);
    }
    auto loop=[&](int i,int j,int k){
        int p[64];iota(p,p+n,0);
        auto root=[&](int x){while(p[x]!=x)x=p[x];return x;};
        for(int a:{i,j,k})if(a>=0)p[root(L[a].u)]=root(L[a].v);
        for(auto e:E)if(root(e.u)==root(e.v))return true;
        return false;
    };
    uint64_t am[4]={},bc[4]={},uc[4]={};
    auto miss=[&](int q,int i,int j,int k){
        if(loop(i,j,k))bc[q]++;
        else {uc[q]++;if(uc[q]<=5)cout<<"uncovered "<<q<<" "<<i<<" "<<j<<" "<<k<<"\n";}
    };
    for(int i=0;i<s;i++){
        bool ok=any_of(A[i].begin(),A[i].end(),[](uint64_t a){return a!=0;});
        if(ok)am[1]++;else miss(1,i,-1,-1);
    }
    vector<uint64_t>B(w);
    for(int i=0;i<s;i++)for(int j=i+1;j<s;j++){
        int cut=0;
        for(int k=0;k<w;k++){uint64_t t=A[i][k]&A[j][k];B[k]=t;cut|=(t!=0);}
        if(cut)am[2]++;else miss(2,i,j,-1);
        for(int k=j+1;k<s;k++){
            bool ok=false;
            if(cut)for(int q=0;q<w;q++)if(B[q]&A[k][q]){ok=true;break;}
            if(ok)am[3]++;else miss(3,i,j,k);
        }
    }
    for(int q=1;q<=3;q++)cout<<q<<" palette "<<am[q]<<" forbidden-identification "<<bc[q]<<" uncovered "<<uc[q]<<"\n";
    return uc[1]||uc[2]||uc[3]?4:0;
}
