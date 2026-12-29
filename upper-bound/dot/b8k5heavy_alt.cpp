#include<bits/stdc++.h>
using namespace std;
const int N=8,M=9; int A[N],d[N],w[N],ban[N],cap[M],cnt[M],paircnt[M][M],mult[84],c[N],pc[512],cb,ccol;bool edge[M][M];
vector<array<int,3>>types;vector<vector<int>> groups;long long profiles,impossible,no4,bad,samples,ns;
bool pack(const vector<int>&g,int start,int left){
 if(!left){for(int a=0;a<N;a++)if(cap[a]-cnt[a]>3)return false;return true;}
 if(start==(int)g.size())return false;
 int U=0;for(int i=start;i<(int)g.size();i++)for(int a:types[g[i]])U|=1<<a;
 int sum=0,need=0;for(int a=0;a<M;a++){if(U>>a&1)sum+=cap[a]-cnt[a];else if(a<N&&cap[a]-cnt[a]>3)return false;if(a<N)need+=max(0,cap[a]-cnt[a]-3);}if(sum<3*left||need>3*left)return false;
 int t=g[start];auto [a,b,z]=types[t];int hi=min({left,cap[a]-cnt[a],cap[b]-cnt[b],cap[z]-cnt[z]});
 if(edge[a][b])hi=min(hi,4-paircnt[a][b]);if(edge[a][z])hi=min(hi,4-paircnt[a][z]);if(edge[b][z])hi=min(hi,4-paircnt[b][z]);if(edge[a][b]&&edge[a][z]&&edge[b][z])hi=min(hi,3-mult[t]);
 for(int k=hi;k>=0;k--){cnt[a]+=k;cnt[b]+=k;cnt[z]+=k;paircnt[a][b]+=k;paircnt[a][z]+=k;paircnt[b][z]+=k;mult[t]+=k;bool yes=pack(g,start+1,left-k);cnt[a]-=k;cnt[b]-=k;cnt[z]-=k;paircnt[a][b]-=k;paircnt[a][z]-=k;paircnt[b][z]-=k;mult[t]-=k;if(yes)return true;}return false;
}
void record(){
 samples++;ns++;
 vector<vector<int>>out;for(auto&g:groups){vector<int>bucket[128];for(int i:g){int z=0;for(int a:types[i])z|=1<<(a==N?ccol:c[a]);if(pc[z]==3)bucket[z].push_back(i);}for(auto &v:bucket) if(!v.empty()&&pack(v,0,5))out.push_back(move(v));}groups=move(out);
}
void colour(int P,int remaining){if(groups.empty())return;if(!remaining){record();return;}int a=31-__builtin_clz((unsigned)remaining),L=P&~ban[a];for(int j=a+1;j<N;j++)if(c[j]>=0&&(A[a]>>j&1))L&=~(1<<c[j]);for(int q=L;q;q&=q-1){c[a]=__builtin_ctz((unsigned)q);colour(P,remaining^(1<<a));c[a]=-1;if(groups.empty())return;}}
void check(const vector<int>&cols){
 profiles++;fill(w,w+N,0);fill(ban,ban+N,0);ccol=-1;for(int j=0;j<7;j++){if(pc[cols[j]]==1)ccol=j;for(int a=0;a<N;a++)if(cols[j]>>a&1){w[a]++;ban[a]|=1<<j;}}for(int a=0;a<N;a++){cap[a]=8-d[a]-w[a];if(cap[a]<0){impossible++;return;}}cap[N]=cb==13?1:0;
 for(int a=0;a<M;a++)for(int b=a+1;b<M;b++)edge[a][b]=b<N?(A[a]>>b&1):ccol>=0&&(ban[a]>>ccol&1);
 types.clear();for(int a=0;a<M;a++)for(int b=a+1;b<M;b++)for(int z=b+1;z<M;z++)if(cap[a]>0&&cap[b]>0&&cap[z]>0)types.push_back({a,b,z});
 vector<int>all(types.size());iota(all.begin(),all.end(),0);groups={all};ns=0;fill(c,c+N,-1);
 for(int P=127;P>=0&&!groups.empty();P--)if(pc[P]==4){bool ok=true;for(int a=0;a<N;a++)if(!(P&~ban[a])){ok=false;break;}if(ok)colour(P,255);}
 if(!ns){no4++;cout<<"NO4 "<<cb<<" cols";for(int x:cols)cout<<" "<<x;cout<<endl;return;}
 bool yes=false;for(auto&g:groups)if(pack(g,0,5)){yes=true;break;}if(yes){bad++;cout<<"RES "<<cb<<" cols";for(int x:cols)cout<<" "<<x;cout<<endl;}
}
void run(unsigned g){fill(A,A+N,0);int k=0,e=pc[0]+__builtin_popcount(g);for(int a=0;a<N;a++)for(int b=a+1;b<N;b++,k++)if(g>>k&1){A[a]|=1<<b;A[b]|=1<<a;}for(int a=0;a<N;a++)d[a]=pc[A[a]];
 for(cb=13;cb<=14;cb++){if(e+cb<21||e+cb>24)continue;profiles=impossible=no4=bad=samples=0;
 for(int h=0;h<N;h++)for(int a=0;a<N;a++)if(a!=h)for(int b=a+1;b<N;b++)if(b!=h){
 vector<int>opts;vector<int>cols;int W[N]={},tar[N]={};tar[a]=4;tar[b]=4;tar[h]=5;
 for(int y=-1;y<N;y++){if(cb==13&&y!=-1)continue;if(cb==14&&(y<0||y==a||y==b||y==h))continue;if(y>=0)tar[y]=1;
 opts.clear();for(int m=1;m<256;m++)if(pc[m]<=2&&(cb==13||pc[m]==2)){bool ok=true;for(int x=0;x<N;x++)if((m>>x&1)&&!tar[x])ok=false;if(ok)opts.push_back(m);}
 function<void(int,int,int)> rec=[&](int pos,int lo,int sum){if(pos==7){if(sum!=cb)return;for(int x=0;x<N;x++)if(W[x]!=tar[x])return;check(cols);return;}if(sum+2*(7-pos)<cb)return;for(int x=0;x<N;x++)if(tar[x]-W[x]>7-pos)return;for(int i=lo;i<(int)opts.size();i++){int m=opts[i];bool ok=true;for(int x=0;x<N;x++)if((m>>x&1)&&W[x]==tar[x])ok=false;if(!ok)continue;for(int x=0;x<N;x++)W[x]+=m>>x&1;cols.push_back(m);rec(pos+1,i,sum+pc[m]);cols.pop_back();for(int x=0;x<N;x++)W[x]-=m>>x&1;}};rec(0,0,0);if(y>=0)tar[y]=0;
 }
}
 cout<<"GRAPH "<<g<<" e "<<e<<" cb "<<cb<<" profiles "<<profiles<<" impossible "<<impossible<<" no4 "<<no4<<" bad "<<bad<<" samples "<<samples<<endl;}
}
int main(){for(int i=0;i<512;i++)pc[i]=__builtin_popcount((unsigned)i);unsigned g;while(cin>>g)run(g);}
