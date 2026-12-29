#include<bits/stdc++.h>
using namespace std;const int N=7,TN=14,K=96;using Bits=bitset<K>;int A[N],d[N],cols[7],w[N],L[N],cap[TN],cnt[TN],uc1[16384],uc2[16384],kind,cb,F,sz,k1,k2;bool edge[TN][TN];int pc[16384];vector<int>T;vector<vector<int>>cliq;vector<array<int,N>>assignAll;vector<array<int,N>>sampleA;vector<vector<unsigned char>>sig;vector<Bits>nonrain;vector<int>active;vector<int>alltypes;mt19937 rng;long long nodes;
bool findcol(array<int,N>&c){int a=-1,m=0;for(int x=N-1;x>=0;x--)if(c[x]<0){a=x;break;}if(a<0)return true;m=L[a];for(int y=0;y<N;y++)if((A[a]>>y&1)&&c[y]>=0)m&=~(1<<c[y]);if(!m)return false;vector<int>v;for(int z=m;z;z&=z-1)v.push_back(__builtin_ctz((unsigned)z));shuffle(v.begin(),v.end(),rng);for(int p:v){c[a]=p;if(findcol(c))return true;c[a]=-1;}return false;}
void chooseSample(unsigned seed){rng.seed(seed^0xa1c2d3e4u);sampleA.clear();bool eq[N][N]={},may[N][7]={};set<array<int,N>> seen;auto take=[&](array<int,N>&c){if((int)sampleA.size()>=K)return; if(findcol(c)&&seen.insert(c).second){sampleA.push_back(c);for(int a=0;a<N;a++){may[a][c[a]]=true;for(int b=a+1;b<N;b++)if(c[a]==c[b])eq[a][b]=true;}}};
vector<pair<int,int>>pairs;for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)if(!(A[a]>>b&1)&&(L[a]&L[b]))pairs.emplace_back(a,b);shuffle(pairs.begin(),pairs.end(),rng);
 for(auto[a,b]:pairs)if(!eq[a][b]&&(int)sampleA.size()<K){vector<int>ps;for(int z=L[a]&L[b];z;z&=z-1)ps.push_back(__builtin_ctz((unsigned)z));shuffle(ps.begin(),ps.end(),rng);for(int p:ps){array<int,N>c;c.fill(-1);c[a]=c[b]=p;take(c);if(eq[a][b])break;}}
vector<pair<int,int>>rows;for(int a=0;a<N;a++)for(int p=0;p<7;p++)if(L[a]>>p&1)rows.emplace_back(a,p);shuffle(rows.begin(),rows.end(),rng);for(auto[a,p]:rows)if(!may[a][p]&&(int)sampleA.size()<K){array<int,N>c;c.fill(-1);c[a]=p;take(c);}
for(int i=0;i<3*K&&(int)sampleA.size()<K;i++){array<int,N>c;c.fill(-1);take(c);} }
bool addable(int id,int *u){int m=T[id];for(int a=0;a<TN;a++)if((m>>a&1)&&cnt[a]>=cap[a])return false;for(int c:cliq[id])if(u[c]>=6-pc[c])return false;return true;}
void change(int id,int *u,int z){int m=T[id];for(int a=0;a<TN;a++)if(m>>a&1)cnt[a]+=z;for(int c:cliq[id])u[c]+=z;}
bool exact(){for(int a=0;a<N;a++){int D=8-d[a]-w[a];if(D<cnt[a]||D>cnt[a]+9-k1-k2)return false;}return true;}
int hiCopies(int id,int *u,int k){int h=k,m=T[id];for(int a=0;a<TN;a++)if(m>>a&1)h=min(h,cap[a]-cnt[a]);for(int t:cliq[id])h=min(h,6-pc[t]-u[t]);return h;}
bool pack2(const vector<int>&v,int lo,int k,bool full){if(!k)return !full||exact();int mask=0;for(int i=lo;i<(int)v.size();i++)mask|=T[v[i]];int budget=0;for(int a=0;a<TN;a++)if(mask>>a&1)budget+=cap[a]-cnt[a];if(budget<4*k)return false;for(int i=lo;i<(int)v.size();i++){int id=v[i],h=hiCopies(id,uc2,k);for(int z=1;z<=h;z++){change(id,uc2,z);bool ok=pack2(v,i+1,k-z,full);change(id,uc2,-z);if(ok)return true;}}return false;}
bool any2(const vector<vector<int>>&G,bool full){for(auto &v:G)if(pack2(v,0,k2,full))return true;return false;}
vector<vector<int>> refine(const vector<vector<int>>&G,int j){vector<vector<int>>out;for(auto &v:G){map<int,vector<int>>by;for(int id:v)if(sig[j][id])by[sig[j][id]].push_back(id);for(auto &[x,v]:by)if(pack2(v,0,k2,false))out.push_back(move(v));}return out;}
Bits diff(int a,int b){Bits z=nonrain[a]|nonrain[b];for(int j=0;j<(int)sampleA.size();j++)if(sig[j][a]!=sig[j][b])z.set(j);return z;}
bool pack1(int pos,int k,int first,Bits good,const vector<vector<int>>&G){nodes++;if(!k)return any2(G,true);for(int i=pos;i<(int)active.size();i++){int id=active[i],hi=hiCopies(id,uc1,k);for(int z=1;z<=hi;z++){change(id,uc1,z);Bits more=(first<0?nonrain[id]:diff(first,id))&~good;auto R=G;for(int j=0;j<(int)sampleA.size()&&!R.empty();j++)if(more[j])R=refine(R,j);bool ok=!R.empty()&&any2(R,false)&&pack1(i+1,k-z,first<0?id:first,good|more,R);change(id,uc1,-z);if(ok)return true;}}return false;}
bool solve(int omit,unsigned seed){for(int a=0;a<N;a++){L[a]=127;for(int j=0;j<7;j++)if(cols[j]>>a&1)L[a]&=~(1<<j);if(omit>=0)L[a]&=~(1<<omit);}chooseSample(seed);if(sampleA.empty())return false;
sig.assign(sampleA.size(),vector<unsigned char>(T.size()));nonrain.assign(T.size(),Bits());for(int j=0;j<(int)sampleA.size();j++){int C[TN];for(int a=0;a<N;a++)C[a]=1<<sampleA[j][a];for(int a=N;a<TN;a++)C[a]=1<<(a-N);for(int i=0;i<(int)T.size();i++){int m=0,t=T[i];for(int a=0;a<TN;a++)if(t>>a&1)m|=C[a];if(pc[m]<4)nonrain[i].set(j);else sig[j][i]=m;}}
active.clear();vector<vector<int>>all={alltypes};for(int id:alltypes){change(id,uc1,1);auto G=all;for(int j=0;j<(int)sampleA.size()&&!G.empty();j++)if(nonrain[id][j])G=refine(G,j);if(!G.empty()&&any2(G,false))active.push_back(id);change(id,uc1,-1);}if(active.empty())return true;
 // Order high-repair types first to constrain group2 early; all multisets still represented.
 sort(active.begin(),active.end(),[](int a,int b){return nonrain[a].count()>nonrain[b].count();});
 return !pack1(0,k1,-1,Bits(),all);
}
bool job(unsigned m){fill(A,A+N,0);int b=0;sz=__builtin_popcount(m);for(int a=0;a<N;a++)for(int j=a+1;j<N;j++,b++)if(m>>b&1){A[a]|=1<<j;A[j]|=1<<a;}for(int a=0;a<N;a++){d[a]=pc[A[a]];w[a]=0;for(int j=0;j<7;j++)w[a]+=cols[j]>>a&1;cap[a]=8-d[a]-w[a];if(cap[a]<0)return true;}for(int j=0;j<7;j++){cap[N+j]=2-pc[cols[j]]-(F>=0?(F>>j&1):0);if(cap[N+j]<0)return true;}
 for(int a=0;a<TN;a++)for(int b=a+1;b<TN;b++)edge[a][b]=b<N?(A[a]>>b&1):a<N?(cols[b-N]>>a&1):1;
 T.clear();cliq.clear();for(int m=0;m<(1<<TN);m++)if(pc[m]==4){bool ok=true;for(int a=0;a<TN;a++)if((m>>a&1)&&!cap[a])ok=false;if(!ok)continue;T.push_back(m);vector<int>q;for(int s=m;s;s=(s-1)&m)if(pc[s]>=3){bool yes=true;for(int a=0;a<TN;a++)if(s>>a&1)for(int b=a+1;b<TN;b++)if((s>>b&1)&&!edge[a][b])yes=false;if(yes)q.push_back(s);}cliq.push_back(q);}
 alltypes.resize(T.size());iota(alltypes.begin(),alltypes.end(),0);k1=kind==0?4:3;k2=4;nodes=0;
 if(F<0)return solve(-1,m*7+cb*31+kind);
 for(int r=0;r<7;r++)if(!(F>>r&1))if(solve(r,m*7+cb*31+r*37+F))return true;return false;}
int main(){for(int i=0;i<16384;i++)pc[i]=__builtin_popcount((unsigned)i);unsigned m;long long n=0,bad=0;while(cin>>m>>kind>>cb>>F){for(int &x:cols)cin>>x;n++;bool ok=job(m);if(!ok){bad++;cout<<"FAIL "<<m<<" "<<kind<<" "<<cb<<" "<<F;for(int x:cols)cout<<" "<<x;cout<<" nodes "<<nodes<<endl;}if(n%100==0)cout<<"PROGRESS "<<n<<" bad "<<bad<<endl;}cout<<"TOTAL "<<n<<" bad "<<bad<<endl;}

