#include<bits/stdc++.h>
using namespace std;int cols[4],w[8],A[8],d[8],L[8],c[8],rem[12],cap[12],cnt[12],mult[220],ec[12][12],sz,sP;
vector<array<int,3>>types;vector<vector<int>>groups;long long prof,raw,fail[15],samples;bool found[15];bool edge[12][12];
bool extraPossible(int target){
 bool dp[8][2]={};dp[0][0]=true;
 for(int a=0;a<8;a++){bool nxt[8][2]={};for(int i=0;i<=target;i++)for(int f=0;f<2;f++)if(dp[i][f])for(int x=0;x<=3&&i+x<=target;x++){int z=w[a]+x,D=8-d[a]-z;if(z>5||f+(z==5)>1||D<cnt[a]||D>cnt[a]+3)continue;nxt[i+x][f+(z==5)]=true;}memcpy(dp,nxt,sizeof(dp));}
 return dp[target][0]||dp[target][1];
}
bool pack(const vector<int>&v,int pos,int k,bool full){
 if(!k){if(!full)return true;int cq=0;for(int j=8;j<12;j++)cq+=cnt[j];bool ok=false;for(int cb=24-sz;cb<=24-sz;cb++)if(cb>=sP&&cb-sP<=6&&cq<=14-cb&&extraPossible(cb-sP)){found[cb]=true;ok=true;}return ok;}
 bool res=false;for(int i=pos;i<(int)v.size();i++){int id=v[i];auto [a,b,z]=types[id];if(cnt[a]>=cap[a]||cnt[b]>=cap[b]||cnt[z]>=cap[z])continue;
 if((edge[a][b]&&ec[a][b]>=4)||(edge[a][z]&&ec[a][z]>=4)||(edge[b][z]&&ec[b][z]>=4)||(edge[a][b]&&edge[a][z]&&edge[b][z]&&mult[id]>=3))continue;
 cnt[a]++;cnt[b]++;cnt[z]++;ec[a][b]++;ec[a][z]++;ec[b][z]++;mult[id]++;bool x=pack(v,i,k-1,full);cnt[a]--;cnt[b]--;cnt[z]--;ec[a][b]--;ec[a][z]--;ec[b][z]--;mult[id]--;res|=x;if(res&&!full)return true;}return res;}

bool packable(const vector<int>&v,bool full){fill(cnt,cnt+12,0);fill(mult,mult+220,0);return pack(v,0,5,full);}
int color(int x){return x<8?c[x]:x-8;}
void sample(){samples++;vector<vector<int>>out;for(auto &v:groups){map<int,vector<int>>g;for(int id:v){auto [a,b,z]=types[id];int x=color(a),y=color(b),q=color(z),m=(1<<x)|(1<<y)|(1<<q);if(__builtin_popcount((unsigned)m)==3)g[m].push_back(id);}for(auto &[m,t]:g)if(packable(t,false))out.push_back(move(t));}groups=move(out);}
void enumerate(int a){if(groups.empty())return;if(a<0){sample();return;}for(int p=0;p<4;p++)if(L[a]>>p&1){bool ok=true;for(int x=a+1;x<8;x++)if((A[a]>>x&1)&&c[x]==p)ok=false;if(ok){c[a]=p;enumerate(a-1);if(groups.empty())return;}}}
void check(int s){
 if(s<24-sz-6||s>8)return;prof++;sP=s;
 for(int a=0;a<8;a++){L[a]=15;for(int p=0;p<4;p++)if(cols[p]>>a&1)L[a]&=~(1<<p);cap[a]=min(5,8-d[a]-w[a]);}for(int p=0;p<4;p++)cap[8+p]=2-__builtin_popcount((unsigned)cols[p]);
 for(int a=0;a<12;a++)for(int b=a+1;b<12;b++){if(a<8&&b<8)edge[a][b]=(A[a]>>b&1);else if(a<8)edge[a][b]=!(L[a]>>(b-8)&1);else edge[a][b]=true;}
 vector<int>all;types.clear();for(int a=0;a<12;a++)for(int b=a+1;b<12;b++)for(int z=b+1;z<12;z++)if(cap[a]&&cap[b]&&cap[z]){all.push_back(types.size());types.push_back({a,b,z});}
 groups={all};long long before=samples;enumerate(7);if(samples==before){cout<<"NO4 cols";for(int x:cols)cout<<" "<<x;cout<<endl;return;}if(groups.empty())return;raw++;fill(found,found+15,false);for(auto&v:groups)packable(v,true);for(int cb=4;cb<=14;cb++)if(found[cb]){fail[cb]++;cout<<"RES "<<cb<<" cols";for(int x:cols)cout<<" "<<x;cout<<endl;}
}
void row(int a,int s){
 if(a==8){check(s);return;}int old[4];copy(cols,cols+4,old);
 for(int m=0;m<16;m++){int z=__builtin_popcount((unsigned)m);if(z>2)continue;bool ok=true;for(int i=0;i<4;i++)if(m>>i&1){if(__builtin_popcount((unsigned)old[i])==2)ok=false;if(i<3&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}if(!ok)continue;
 for(int i=0;i<4;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+4);w[a]=z;row(a+1,s+z);}
 copy(old,old+4,cols);
}
void run(unsigned mask){fill(A,A+8,0);int bit=0;sz=__builtin_popcount(mask);for(int a=0;a<8;a++)for(int b=a+1;b<8;b++,bit++)if(mask>>bit&1){A[a]|=1<<b;A[b]|=1<<a;}for(int a=0;a<8;a++)d[a]=__builtin_popcount((unsigned)A[a]);if(sz<10||sz>12)return;prof=raw=0;fill(fail,fail+15,0);row(0,0);cout<<"GRAPH "<<mask<<" edges "<<sz<<" profiles "<<prof<<" raw "<<raw<<" fail5";for(int cb=4;cb<=14;cb++)cout<<" "<<fail[cb];cout<<endl;}
int main(){unsigned mask;while(cin>>mask)run(mask);}

