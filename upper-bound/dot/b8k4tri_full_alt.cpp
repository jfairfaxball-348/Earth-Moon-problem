#include<bits/stdc++.h>
using namespace std;const int N=8,K=96;using Bits=bitset<K>;
int A[N],d[N],L[N],cap[N],cnt[N],pc[256],cols[7],u1[256],u2[256];vector<int>T1,T2,cl1[256],cl2[256];vector<array<int,N>>sampleA;vector<array<unsigned char,256>>sig1,sig2;Bits repair[256],diff[256][256];mt19937 rng;long long nodes;
bool findcol(array<int,N>&c,int P){
 int a=-1,Lx=0,sz=8;for(int x=N-1;x>=0;x--)if(c[x]<0){int v=L[x]&P;for(int y=0;y<N;y++)if((A[x]>>y&1)&&c[y]>=0)v&=~(1<<c[y]);if(pc[v]<sz){sz=pc[v];Lx=v;a=x;}}
 if(a<0)return true;if(!Lx)return false;vector<int>v;for(int z=Lx;z;z&=z-1)v.push_back(__builtin_ctz((unsigned)z));shuffle(v.begin(),v.end(),rng);for(int p:v){c[a]=p;if(findcol(c,P))return true;c[a]=-1;}return false;
}
void samples(unsigned seed){rng.seed(seed);sampleA.clear();set<array<int,N>>seen;bool tied[N][N]={},may[N][7]={};
 auto take=[&](array<int,N> c,int P){if((int)sampleA.size()>=K)return;bool ok=false;if(P!=127)ok=findcol(c,P);else{for(int r=0;r<7&&!ok;r++){bool good=true;for(int a=0;a<N;a++)if(c[a]==r)good=false;if(good){auto q=c;if(findcol(q,127^(1<<r))){c=q;ok=true;}}}}if(ok&&seen.insert(c).second){sampleA.push_back(c);for(int a=0;a<N;a++){may[a][c[a]]=true;for(int b=a+1;b<N;b++)if(c[a]==c[b])tied[a][b]=true;}}};
 for(int P=127;P>=0;P--)if(pc[P]==4){array<int,N>c;c.fill(-1);take(c,P);}
 vector<pair<int,int>>pairs;for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)if(!(A[a]>>b&1)&&(L[a]&L[b]))pairs.emplace_back(a,b);shuffle(pairs.begin(),pairs.end(),rng);
 for(auto[a,b]:pairs)if(!tied[a][b]){vector<int>ps;for(int z=L[a]&L[b];z;z&=z-1)ps.push_back(__builtin_ctz((unsigned)z));shuffle(ps.begin(),ps.end(),rng);for(int p:ps){array<int,N>c;c.fill(-1);c[a]=c[b]=p;take(c,127);if(tied[a][b])break;}}
 vector<pair<int,int>>pr;for(int a=0;a<N;a++)for(int p=0;p<7;p++)if(L[a]>>p&1)pr.emplace_back(a,p);shuffle(pr.begin(),pr.end(),rng);for(auto[a,p]:pr)if(!may[a][p]){array<int,N>c;c.fill(-1);c[a]=p;take(c,127);}
 for(int i=0;i<3*K&&(int)sampleA.size()<K;i++){array<int,N>c;c.fill(-1);take(c,127);}
}
bool allowed(int t,int k){for(int a=0;a<N;a++)if((t>>a&1)&&cnt[a]>=cap[a])return false;for(int q:k==1?cl2[t]:cl1[t])if((k==1?u1[q]:u2[q])>=6-pc[q])return false;return true;}
void change(int t,int k,int delta){for(int a=0;a<N;a++)if(t>>a&1)cnt[a]+=delta;for(int q:k==1?cl2[t]:cl1[t])(k==1?u1[q]:u2[q])+=delta;}
bool pack2(const vector<int>&v,int pos,int n,bool full){if(!n){if(full)for(int i=0;i<N;i++)if(cap[i]-cnt[i]>1)return false;return true;}if(pos==(int)v.size())return false;int U=0;for(int i=pos;i<(int)v.size();i++)U|=v[i];int c=0;for(int a=0;a<N;a++){if(U>>a&1)c+=cap[a]-cnt[a];else if(full&&cap[a]-cnt[a]>1)return false;}if(c<4*n)return false;
 int t=v[pos],hi=0;while(hi<n&&allowed(t,2)){change(t,2,1);hi++;}
 for(int j=hi;j>=0;j--){bool ok=pack2(v,pos+1,n-j,full);if(ok){change(t,2,-j);return true;}if(j)change(t,2,-1);}return false;
}
bool any2(const vector<vector<int>>&G,bool full){for(const auto&g:G)if(pack2(g,0,4,full))return true;return false;}
vector<vector<int>> refine(const vector<vector<int>>&G,int j){vector<vector<int>>R;for(const auto&g:G){vector<int>by[128];for(int t:g)if(sig2[j][t])by[sig2[j][t]].push_back(t);for(auto&v:by)if(!v.empty()&&pack2(v,0,4,false))R.push_back(move(v));}return R;}
bool pack1(int pos,int left,int first,Bits done,const vector<vector<int>>&G){nodes++;if(!left)return any2(G,true);int U=0;for(int i=pos;i<(int)T1.size();i++)U|=T1[i];int sum=0,need=0;for(int a=0;a<N;a++){if(U>>a&1)sum+=cap[a]-cnt[a];else if(cap[a]-cnt[a]>5)return false;need+=max(0,cap[a]-cnt[a]-5);}if(sum<left*5||need>left*5)return false;
 for(int i=pos;i<(int)T1.size();i++){int t=T1[i];if(!allowed(t,1))continue;change(t,1,1);Bits more=(first<0?repair[t]:diff[first][t])&~done;auto R=G;for(int j=0;j<(int)sampleA.size()&&!R.empty();j++)if(more[j])R=refine(R,j);
 if(!R.empty()&&any2(R,false)&&pack1(i,left-1,first<0?t:first,done|more,R)){change(t,1,-1);return true;}change(t,1,-1);
 }return false;
}
bool solve(unsigned g){
 fill(A,A+N,0);int z=0;for(int a=0;a<N;a++)for(int b=a+1;b<N;b++,z++)if(g>>z&1){A[a]|=1<<b;A[b]|=1<<a;}
 int sum=0;for(int a=0;a<N;a++){d[a]=pc[A[a]];L[a]=127;for(int j=0;j<7;j++)if(cols[j]>>a&1)L[a]&=~(1<<j);cap[a]=1+pc[L[a]]-d[a];if(cap[a]<0)return true;sum+=cap[a];}if(sum!=38){cerr<<"COUNT "<<sum<<endl;exit(2);}
 T1.clear();T2.clear();for(int t=0;t<256;t++)if(pc[t]==4||pc[t]==5){bool ok=true;for(int a=0;a<N;a++)if((t>>a&1)&&!cap[a])ok=false;if(!ok)continue;(pc[t]==4?T1:T2).push_back(t);auto &cl=pc[t]==4?cl1[t]:cl2[t];cl.clear();for(int q=t;q;q=(q-1)&t)if(pc[q]>=(pc[t]==4?3:4)){bool yes=true;for(int a=0;a<N;a++)if(q>>a&1)for(int b=a+1;b<N;b++)if((q>>b&1)&&!(A[a]>>b&1))yes=false;if(yes)cl.push_back(q);}}
 swap(T1,T2);samples(g*47+cols[6]*13+cols[0]);if(sampleA.empty())return false;sig1.assign(sampleA.size(),{});sig2.assign(sampleA.size(),{});for(int t:T1)repair[t].reset();
 for(int j=0;j<(int)sampleA.size();j++){for(int t:T1){int s=0;for(int a=0;a<N;a++)if(t>>a&1)s|=1<<sampleA[j][a];if(pc[s]==5)sig1[j][t]=s;else repair[t].set(j);}
 for(int t:T2){int s=0;for(int a=0;a<N;a++)if(t>>a&1)s|=1<<sampleA[j][a];if(pc[s]==4)sig2[j][t]=s;}}
 for(int a:T1)for(int b:T1){diff[a][b]=repair[a]|repair[b];for(int j=0;j<(int)sampleA.size();j++)if(sig1[j][a]!=sig1[j][b])diff[a][b].set(j);}
 vector<int>active;vector<vector<int>>G={T2};for(int t:T1){change(t,1,1);auto R=G;for(int j=0;j<(int)sampleA.size()&&!R.empty();j++)if(repair[t][j])R=refine(R,j);if(!R.empty()&&any2(R,false))active.push_back(t);change(t,1,-1);}T1=move(active);sort(T1.begin(),T1.end(),[](int a,int b){return repair[a].count()>repair[b].count();});
 nodes=0;return !pack1(0,3,-1,Bits(),G);
}
int main(){for(int i=0;i<256;i++)pc[i]=__builtin_popcount((unsigned)i);unsigned g;int cb;long long n=0,bad=0;while(cin>>g>>cb){for(int &x:cols)cin>>x;if(cb!=14)return 2;n++;if(!solve(g)){bad++;cout<<"FAIL "<<g<<" "<<cb;for(int x:cols)cout<<" "<<x;cout<<" nodes "<<nodes<<endl;}if(n%100==0)cout<<"PROGRESS "<<n<<" bad "<<bad<<endl;}cout<<"TOTAL "<<n<<" bad "<<bad<<endl;}
