#include<bits/stdc++.h>
using namespace std;
int k,cols[7],w[6],f[6],mate[6],cap[13],c[6],rem[13],Pcur,possible[6];vector<array<int,3>> types;vector<int> alive;
long long countS[15]={},checks[15]={},bad4[15]={},bad5[15]={},no3[15]={},joint[15]={};
bool place(int at,int n){if(!n)return true;for(int i=at;i<(int)alive.size();i++){auto [a,b,z]=types[alive[i]];if(rem[a]&&rem[b]&&rem[z]){rem[a]--;rem[b]--;rem[z]--;if(place(i,n-1)){rem[a]++;rem[b]++;rem[z]++;return true;}rem[a]++;rem[b]++;rem[z]++;}}return false;}
bool pack(int n){copy(cap,cap+13,rem);return place(0,n);}
int colour(int z){return z<6?c[z]:z-6;}
int ns=0;
void dfs(int a){if(alive.empty())return;if(a==6){ns++;vector<int> next;for(int i:alive){auto [x,y,z]=types[i];int m=(1<<colour(x))|(1<<colour(y))|(1<<colour(z));if(m==Pcur)next.push_back(i);}alive=move(next);return;}for(int p=0;p<7;p++)if((Pcur>>p&1)&&!(f[a]>>p&1)&&(mate[a]<0||mate[a]>a||c[mate[a]]!=p)){c[a]=p;dfs(a+1);if(alive.empty())return;}}
bool jointok(){
 int used[6]={};
 for(int P=0;P<128;P++)if(__builtin_popcount((unsigned)P)==3){int p[6]={};bool ok=true;
 for(int x=0;x<6;x++){int y=mate[x];if(y>=0&&y<x)continue;if(y<0)p[x]=P&~f[x];else for(int a=0;a<7;a++)if((P>>a&1)&&!(f[x]>>a&1))for(int b=0;b<7;b++)if(a!=b&&(P>>b&1)&&!(f[y]>>b&1)){p[x]|=1<<a;p[y]|=1<<b;}}
 for(int x=0;x<6;x++)if(!p[x])ok=false;if(ok)for(int x=0;x<6;x++)used[x]|=p[x];}
 for(int x=0;x<6;x++)for(int p=0;p<7;p++)if(cap[6+p]&&!(f[x]>>p&1)&&!(used[x]>>p&1))return false;
 return true;
}
void check(int s){
 if(s!=14)return;countS[s]++;
 for(int x=0;x<6;x++){f[x]=0;for(int p=0;p<7;p++)if(cols[p]>>x&1)f[x]|=1<<p;cap[x]=min(5,8-w[x]-(mate[x]>=0));}for(int p=0;p<7;p++)cap[p+6]=2-__builtin_popcount((unsigned)cols[p]);
 types.clear();vector<int> all;for(int x=0;x<13;x++)for(int y=x+1;y<13;y++)for(int z=y+1;z<13;z++)if(cap[x]&&cap[y]&&cap[z]){all.push_back(types.size());types.push_back({x,y,z});}
 vector<int> avoid={0};if(s<=10){int mask=0;for(int p=0;p<7;p++)if(cap[p+6])mask|=1<<p;for(int A=0;A<128;A++)if((__builtin_popcount((unsigned)A)==2||__builtin_popcount((unsigned)A)==3)&&((127^A)&mask)==(127^A))avoid.push_back(A);}
 for(int ban:avoid){checks[s]++;alive=all;ns=0;for(int P=0;P<128&&!alive.empty();P++)if(__builtin_popcount((unsigned)P)==3&&(!ban||(P&ban)!=ban)){Pcur=P;dfs(0);}
 if(!ns)no3[s]++;
 if(pack(4)){cout<<"PROFILE";for(int i:cols)cout<<" "<<i;cout<<endl;bad4[s]++;bad5[s]+=pack(5);if(!ban&&s<=11&&!jointok())joint[s]++;}}
}
void row(int a,int s,int five){if(s+5*(6-a)<14||s>14)return;if(a==6){check(s);return;}int old[7];copy(cols,cols+7,old);for(int m=0;m<128;m++){int d=__builtin_popcount((unsigned)m);if(d>5||(d==5&&five)||s+d>14)continue;bool ok=true;for(int i=0;i<7;i++)if(m>>i&1){if(__builtin_popcount((unsigned)old[i])==2)ok=false;if(i<6&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}if(!ok)continue;for(int i=0;i<7;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+7);w[a]=d;row(a+1,s+d,five+(d==5));}copy(old,old+7,cols);}
int main(int argc,char**argv){k=atoi(argv[1]);for(int a=0;a<6;a++)mate[a]=a<2*k?a^1:-1;row(0,0,0);for(int s=9;s<=14;s++)cout<<k<<" "<<s<<" profiles "<<countS[s]<<" checks "<<checks[s]<<" bad4 "<<bad4[s]<<" bad5 "<<bad5[s]<<" no3 "<<no3[s]<<" jointfail "<<joint[s]<<endl;}
