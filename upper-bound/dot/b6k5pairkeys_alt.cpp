#include<bits/stdc++.h>
using namespace std;int cols[4],w[6],A[6],d[6],L[6],c[6],rem[11],cap[11],cnt[11],mult[165],ec[11][11],sz,sP;
vector<array<int,3>>types;vector<vector<int>>groups;long long prof,raw,fail[15];bool found[15];bool edge[11][11];
bool extraPossible(int target){
 bool dp[7][2]={};dp[0][0]=true;
 for(int a=0;a<6;a++){bool nxt[7][2]={};for(int i=0;i<=target;i++)for(int f=0;f<2;f++)if(dp[i][f])for(int x=0;x<=3&&i+x<=target;x++){int z=w[a]+x,D=8-d[a]-z;if(z>5||f+(z==5)>1||D<cnt[a]||D>cnt[a]+5)continue;nxt[i+x][f+(z==5)]=true;}memcpy(dp,nxt,sizeof(dp));}
 return dp[target][0]||dp[target][1];
}
bool pack(const vector<int>&v,int pos,int k,bool full){
 if(!k){if(!full)return true;int cq=0;for(int j=6;j<10;j++)cq+=cnt[j];bool ok=false;for(int cb=0;cb<=14;cb++)if(cb+sz>=6&&cb>=sP&&cb-sP<=6&&cq<=14-cb&&extraPossible(cb-sP)){found[cb]=true;ok=true;}return ok;}
 bool res=false;for(int i=pos;i<(int)v.size();i++){int id=v[i];auto [a,b,z]=types[id];if(cnt[a]>=cap[a]||cnt[b]>=cap[b]||cnt[z]>=cap[z])continue;
 if((edge[a][b]&&ec[a][b]>=4)||(edge[a][z]&&ec[a][z]>=4)||(edge[b][z]&&ec[b][z]>=4)||(edge[a][b]&&edge[a][z]&&edge[b][z]&&mult[id]>=3))continue;
 cnt[a]++;cnt[b]++;cnt[z]++;ec[a][b]++;ec[a][z]++;ec[b][z]++;mult[id]++;bool x=pack(v,i,k-1,full);cnt[a]--;cnt[b]--;cnt[z]--;ec[a][b]--;ec[a][z]--;ec[b][z]--;mult[id]--;res|=x;if(res&&!full)return true;}return res;}

bool packable(const vector<int>&v,bool full){fill(cnt,cnt+11,0);fill(mult,mult+165,0);return pack(v,0,5,full);}
int color(int x){return x<6?c[x]:x-6;}
void sample(){vector<vector<int>>out;for(auto &v:groups){map<int,vector<int>>g;for(int id:v){auto [a,b,z]=types[id];int x=color(a),y=color(b),q=color(z),m=(1<<x)|(1<<y)|(1<<q);if(__builtin_popcount((unsigned)m)==3)g[m].push_back(id);}for(auto &[m,t]:g)if(packable(t,false))out.push_back(move(t));}groups=move(out);}
void enumerate(int a){if(groups.empty())return;if(a<0){sample();return;}for(int p=0;p<4;p++)if(L[a]>>p&1){bool ok=true;for(int x=a+1;x<6;x++)if((A[a]>>x&1)&&c[x]==p)ok=false;if(ok){c[a]=p;enumerate(a-1);if(groups.empty())return;}}}
void check(int s){
 prof++;sP=s;
 for(int a=0;a<6;a++){L[a]=15;for(int p=0;p<4;p++)if(cols[p]>>a&1)L[a]&=~(1<<p);cap[a]=min(5,8-d[a]-w[a]);}for(int p=0;p<4;p++)cap[6+p]=2-__builtin_popcount((unsigned)cols[p]);
 for(int a=0;a<10;a++)for(int b=a+1;b<10;b++){if(a<6&&b<6)edge[a][b]=(A[a]>>b&1);else if(a<6)edge[a][b]=!(L[a]>>(b-6)&1);else edge[a][b]=true;}
 vector<int>all;types.clear();for(int a=0;a<10;a++)for(int b=a+1;b<10;b++)for(int z=b+1;z<10;z++)if(cap[a]&&cap[b]&&cap[z]){all.push_back(types.size());types.push_back({a,b,z});}
 groups={all};enumerate(5);if(groups.empty())return;raw++;fill(found,found+15,false);int masks[15]={};for(auto&v:groups){fill(found,found+15,false);packable(v,true);int pm=0;vector<int>pure;for(int id:v){auto [a,b,z]=types[id];if(a>=6)cout<<"TRIPLE "<<a<<","<<b<<","<<z<<endl;if(b>=6){int m=(1<<(b-6))|(1<<(z-6));pm|=1<<m;if(a>=6){m=(1<<(a-6))|(1<<(b-6));pm|=1<<m;m=(1<<(a-6))|(1<<(z-6));pm|=1<<m;}}else pure.push_back(id);}for(int cb=0;cb<=14;cb++)if(found[cb])masks[cb]|=pm;fill(found,found+15,false);packable(pure,true);for(int cb=0;cb<=14;cb++)if(found[cb]){cout<<"NOPAIR "<<cb<<endl;fail[cb]++;}}for(int cb=0;cb<=14;cb++)if(masks[cb]){cout<<"KEY "<<cb<<" cols";for(int x:cols)cout<<" "<<x;cout<<" pm "<<masks[cb]<<endl;}
}
void row(int a,int s){
 if(a==6){check(s);return;}int old[4];copy(cols,cols+4,old);
 for(int m=0;m<16;m++){int z=__builtin_popcount((unsigned)m);if(z>2)continue;bool ok=true;for(int i=0;i<4;i++)if(m>>i&1){if(__builtin_popcount((unsigned)old[i])==2)ok=false;if(i<3&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}if(!ok)continue;
 for(int i=0;i<4;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+4);w[a]=z;row(a+1,s+z);}
 copy(old,old+4,cols);
}
void run(vector<int>shape){fill(A,A+6,0);int v=0;sz=0;auto e=[](int a,int b){A[a]|=1<<b;A[b]|=1<<a;};for(int c:shape){int m=abs(c);for(int j=0;j<m-1;j++)e(v+j,v+j+1);if(c>0)e(v,v+m-1);sz+=m-1+(c>0);v+=m;}for(int a=0;a<6;a++)d[a]=__builtin_popcount((unsigned)A[a]);prof=raw=0;fill(fail,fail+15,0);row(0,0);cout<<"SHAPE";for(int z:shape)cout<<" "<<z;cout<<" edges "<<sz<<" profiles "<<prof<<" raw "<<raw<<" fail";for(int cb=0;cb<=14;cb++)cout<<" "<<fail[cb];cout<<endl;}
vector<int>sh,S;
void part(int left,int i){if(!left){run(sh);return;}for(int j=i;j<(int)S.size();j++)if(abs(S[j])<=left){sh.push_back(S[j]);part(left-abs(S[j]),j);sh.pop_back();}}
int main(){for(int i=1;i<=6;i++)S.push_back(-i);for(int i=3;i<=6;i++)S.push_back(i);part(6,0);}
