#include<bits/stdc++.h>
using namespace std;const int n=6;int cols[4],w[6],row[6],degree[6],A[6],sz,sP,L[6],color[6],cap[11],cnt[11];vector<int>opts;vector<array<int,3>>types;vector<vector<int>>classes;long long prof,fail[15],fail5[15],raw,nsamples;int NPACK=4;bool found[15];int ec[11][11];int tc[165];bool edge[11][11];
bool extra(int a,int remain,int five){
 if(a==n)return remain==0;if(remain<0)return false;
 for(int x=0;x<=3&&x<=remain;x++){int z=w[a]+x;if(z>5||(z==5&&five))continue;int d=8-degree[a]-z;if(d<cnt[a]||d>cnt[a]+10-NPACK)continue;if(extra(a+1,remain-x,five+(z==5)))return true;}return false;
}
bool pack(const vector<int>&v,int i,int k,bool full){
 if(!k){if(!full)return true;int cq=0;for(int p=n;p<n+4;p++)cq+=cnt[p];bool ok=false;for(int cb=0;cb<=14;cb++)if(cb+sz>=6&&cb>=sP&&cb-sP<=6&&cq<=14-cb&&extra(0,cb-sP,0)){found[cb]=true;ok=true;}return ok;}
 if(i==(int)v.size())return false;
 auto [a,b,c]=types[v[i]];int hi=min({k,cap[a]-cnt[a],cap[b]-cnt[b],cap[c]-cnt[c]});if(edge[a][b])hi=min(hi,4-ec[a][b]);if(edge[a][c])hi=min(hi,4-ec[a][c]);if(edge[b][c])hi=min(hi,4-ec[b][c]);if(edge[a][b]&&edge[a][c]&&edge[b][c])hi=min(hi,3-tc[v[i]]);bool ok=false;
 for(int j=hi;j>=0;j--){cnt[a]+=j;cnt[b]+=j;cnt[c]+=j;ec[a][b]+=j;ec[a][c]+=j;ec[b][c]+=j;tc[v[i]]+=j;bool z=pack(v,i+1,k-j,full);cnt[a]-=j;cnt[b]-=j;cnt[c]-=j;ec[a][b]-=j;ec[a][c]-=j;ec[b][c]-=j;tc[v[i]]-=j;ok|=z;if(ok&&!full)return true;}return ok;
}
bool live(const vector<int>&v){if(v.empty())return false;fill(cnt,cnt+11,0);return pack(v,0,NPACK,false);}
int col(int a){return a<n?color[a]:a-n;}
void sample(){
 nsamples++;vector<vector<int>>next;
 for(auto &v:classes){vector<int>by[16];for(int id:v){auto [a,b,c]=types[id];int x=col(a),y=col(b),z=col(c),m=(1<<x)|(1<<y)|(1<<z);if(__builtin_popcount((unsigned)m)==3)by[m].push_back(id);}for(auto &q:by)if(live(q))next.push_back(move(q));}
 classes=move(next);
}
void colour(int a){
 if(classes.empty())return;if(a==n){sample();return;}
 for(int p=0;p<4;p++)if(L[a]>>p&1){bool ok=true;for(int b=0;b<a;b++)if((A[a]>>b&1)&&color[b]==p)ok=false;if(ok){color[a]=p;colour(a+1);if(classes.empty())return;}}
}
void check(int sum){
 sP=sum;prof++;
 for(int a=0;a<n;a++){row[a]=0;for(int p=0;p<4;p++)if(cols[p]>>a&1)row[a]|=1<<p;L[a]=15^row[a];w[a]=__builtin_popcount((unsigned)row[a]);cap[a]=min(5,8-degree[a]-w[a]);}for(int p=0;p<4;p++)cap[n+p]=2-__builtin_popcount((unsigned)cols[p]);
 for(int a=0;a<10;a++)for(int b=a+1;b<10;b++){if(a<6&&b<6)edge[a][b]=(A[a]>>b&1);else if(a<6)edge[a][b]=(row[a]>>(b-6)&1);else edge[a][b]=true;}
 vector<int>all;types.clear();for(int a=0;a<n+4;a++)for(int b=a+1;b<n+4;b++)for(int c=b+1;c<n+4;c++)if(cap[a]&&cap[b]&&cap[c]){all.push_back(types.size());types.push_back({a,b,c});}
 NPACK=4;classes={all};colour(0);if(classes.empty())return;raw++;fill(found,found+15,false);for(auto &v:classes){fill(cnt,cnt+11,0);pack(v,0,4,true);}for(int cb=0;cb<=14;cb++)if(found[cb]){fail[cb]++;if(fail[cb]<=1){cout<<"FAIL "<<cb<<" cols";for(int x:cols)cout<<" "<<x;cout<<" classes";for(auto &v:classes){cout<<"[";for(int id:v){auto [a,b,c]=types[id];cout<<a<<","<<b<<","<<c<<" ";}cout<<"]";}cout<<endl;}}
 NPACK=5;fill(found,found+15,false);int masks[15]={};for(auto &v:classes){fill(cnt,cnt+11,0);fill(found,found+15,false);pack(v,0,5,true);int pm=0;vector<int>remain;for(int id:v){auto [a,b,c]=types[id];if(a>=n)cout<<"TRIPLE "<<a<<","<<b<<","<<c<<endl;if(a<n&&b>=n&&c>=n&&cols[b-n]==cols[c-n]&&__builtin_popcount((unsigned)cols[b-n])<=1)pm|=1<<((1<<(b-n))|(1<<(c-n)));else remain.push_back(id);}for(int cb=0;cb<=14;cb++)if(found[cb])masks[cb]|=pm;fill(cnt,cnt+11,0);fill(found,found+15,false);pack(remain,0,5,true);for(int cb=0;cb<=14;cb++)if(found[cb]){cout<<"NOPAIR "<<cb<<endl;fail5[cb]++;}}for(int cb=0;cb<=14;cb++)if(masks[cb]){cout<<"KEY "<<cb<<" cols";for(int x:cols)cout<<" "<<x;cout<<" pm "<<masks[cb]<<endl;}
}
int wt[6];
void gen(int p,int lo,int sum){if(p==4){check(sum);return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i];bool ok=true;for(int a=0;a<n;a++)if((m>>a&1)&&wt[a]==2)ok=false;if(!ok)continue;for(int a=0;a<n;a++)wt[a]+=m>>a&1;cols[p]=m;gen(p+1,i,sum+__builtin_popcount((unsigned)m));for(int a=0;a<n;a++)wt[a]-=m>>a&1;}}
void run(vector<int>shape){fill(A,A+n,0);int v=0;sz=0;auto e=[](int a,int b){A[a]|=1<<b;A[b]|=1<<a;};for(int c:shape){int m=abs(c);for(int j=0;j<m-1;j++)e(v+j,v+j+1);if(c>0)e(v,v+m-1);sz+=m-1+(c>0);v+=m;}
 for(int a=0;a<n;a++)degree[a]=__builtin_popcount((unsigned)A[a]);prof=raw=nsamples=0;fill(fail,fail+15,0);fill(fail5,fail5+15,0);gen(0,0,0);cout<<"SHAPE";for(int z:shape)cout<<" "<<z;cout<<" edges "<<sz<<" profiles "<<prof<<" raw "<<raw<<" samples "<<nsamples<<" fail";for(int cb=0;cb<=14;cb++)cout<<" "<<fail[cb];cout<<" fail5";for(int cb=0;cb<=14;cb++)cout<<" "<<fail5[cb];cout<<endl;}
vector<int>sh,S;
void parts(int left,int i){if(!left){run(sh);return;}for(int j=i;j<(int)S.size();j++)if(abs(S[j])<=left){sh.push_back(S[j]);parts(left-abs(S[j]),j);sh.pop_back();}}
int main(){for(int x=0;x<(1<<n);x++)if(__builtin_popcount((unsigned)x)<=2)opts.push_back(x);for(int i=1;i<=n;i++)S.push_back(-i);for(int i=3;i<=n;i++)S.push_back(i);parts(n,0);}
