#include<bits/stdc++.h>
using namespace std;int cols[4],w[7],A[7],d[7],L[7],c[7],rem[11],cap[11],cnt[11],mult[55],sz,sP;
vector<pair<int,int>>types;vector<vector<int>>groups;long long prof,raw,fail[14];bool found[14];
bool extraPossible(int target){
 bool dp[7][2]={};dp[0][0]=true;
 for(int a=0;a<7;a++){bool nxt[7][2]={};for(int i=0;i<=target;i++)for(int f=0;f<2;f++)if(dp[i][f])for(int x=0;x<=3&&i+x<=target;x++){int z=w[a]+x,D=8-d[a]-z;if(z>5||f+(z==5)>1||D<cnt[a]||D>cnt[a]+4)continue;nxt[i+x][f+(z==5)]=true;}memcpy(dp,nxt,sizeof(dp));}
 return dp[target][0]||dp[target][1];
}
bool pack(const vector<int>&v,int pos,int k,bool full){
 if(!k){if(!full)return true;int cq=0;for(int j=7;j<11;j++)cq+=cnt[j];bool ok=false;for(int cb=11;cb<=13;cb++)if(cb+sz>=18&&cb>=sP&&cb-sP<=6&&cq<=13-cb&&extraPossible(cb-sP)){found[cb]=true;ok=true;}return ok;}
 bool res=false;for(int i=pos;i<(int)v.size();i++){int id=v[i];auto [a,b]=types[id];if(cnt[a]>=cap[a]||cnt[b]>=cap[b]||(a<7&&b<7&&(A[a]>>b&1)&&mult[id]>=4))continue;cnt[a]++;cnt[b]++;mult[id]++;bool x=pack(v,i,k-1,full);cnt[a]--;cnt[b]--;mult[id]--;res|=x;if(res&&!full)return true;}return res;
}
bool packable(const vector<int>&v,bool full){fill(cnt,cnt+11,0);fill(mult,mult+55,0);return pack(v,0,5,full);}
int color(int x){return x<7?c[x]:x-7;}
void sample(){vector<vector<int>>out;for(auto &v:groups){map<int,vector<int>>g;for(int id:v){auto [a,b]=types[id];int x=color(a),y=color(b);if(x!=y)g[(1<<x)|(1<<y)].push_back(id);}for(auto &[m,t]:g)if(packable(t,false))out.push_back(move(t));}groups=move(out);}
void enumerate(int a){if(groups.empty())return;if(a<0){sample();return;}for(int p=0;p<4;p++)if(L[a]>>p&1){bool ok=true;for(int x=a+1;x<7;x++)if((A[a]>>x&1)&&c[x]==p)ok=false;if(ok){c[a]=p;enumerate(a-1);if(groups.empty())return;}}}
void check(int s){
 if(s<5)return;prof++;sP=s;
 for(int a=0;a<7;a++){L[a]=15;for(int p=0;p<4;p++)if(cols[p]>>a&1)L[a]&=~(1<<p);cap[a]=min(5,8-d[a]-w[a]);}for(int p=0;p<4;p++)cap[7+p]=2-__builtin_popcount((unsigned)cols[p]);
 vector<int>all;types.clear();for(int a=0;a<11;a++)for(int b=a+1;b<11;b++)if(cap[a]&&cap[b]){all.push_back(types.size());types.emplace_back(a,b);}
 groups={all};enumerate(6);if(groups.empty())return;raw++;fill(found,found+14,false);for(auto&v:groups)packable(v,true);for(int cb=11;cb<=13;cb++)fail[cb]+=found[cb];
}
void row(int a,int s){
 if(a==7){check(s);return;}int old[4];copy(cols,cols+4,old);
 for(int m=0;m<16;m++){int z=__builtin_popcount((unsigned)m);if(z>2)continue;bool ok=true;for(int i=0;i<4;i++)if(m>>i&1){if(__builtin_popcount((unsigned)old[i])==2)ok=false;if(i<3&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}if(!ok)continue;
 for(int i=0;i<4;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+4);w[a]=z;row(a+1,s+z);}
 copy(old,old+4,cols);
}
void run(vector<int>shape){fill(A,A+7,0);int v=0;sz=0;auto e=[](int a,int b){A[a]|=1<<b;A[b]|=1<<a;};for(int c:shape){int m=abs(c);for(int j=0;j<m-1;j++)e(v+j,v+j+1);if(c>0)e(v,v+m-1);sz+=m-1+(c>0);v+=m;}if(sz<5)return;for(int a=0;a<7;a++)d[a]=__builtin_popcount((unsigned)A[a]);prof=raw=0;fill(fail,fail+14,0);row(0,0);cout<<"SHAPE";for(int z:shape)cout<<" "<<z;cout<<" edges "<<sz<<" profiles "<<prof<<" raw "<<raw<<" fail";for(int cb=11;cb<=13;cb++)cout<<" "<<fail[cb];cout<<endl;}
vector<int>sh,S;
void part(int left,int i){if(!left){run(sh);return;}for(int j=i;j<(int)S.size();j++)if(abs(S[j])<=left){sh.push_back(S[j]);part(left-abs(S[j]),j);sh.pop_back();}}
int main(){for(int i=1;i<=7;i++)S.push_back(-i);for(int i=3;i<=7;i++)S.push_back(i);part(7,0);}
