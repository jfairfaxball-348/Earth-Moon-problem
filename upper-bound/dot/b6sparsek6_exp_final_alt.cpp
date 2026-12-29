#include<bits/stdc++.h>
using namespace std;int A[6],d[6],cols[7],w[6],L[6],target,pc[128],chooseN[8][8];vector<int>Ts;long long prof,t4,t5,f4,f5;vector<vector<int>>partitions;vector<int>p;vector<array<int,6>>clof;vector<int>tieMask;
void genpart(int a){if(a==6){if(p.size()<=5)partitions.push_back(p);return;}for(int i=0;i<(int)p.size();i++)if(!(p[i]&A[a])){p[i]|=1<<a;genpart(a+1);p[i]^=1<<a;}p.push_back(1<<a);genpart(a+1);p.pop_back();}
bool hall(int *ls,int k){int u[64]={};for(int s=1;s<(1<<k);s++){int a=__builtin_ctz((unsigned)s);u[s]=u[s^(1<<a)]|ls[a];if(pc[u[s]]<pc[s])return false;}return true;}
void test(int f){prof++;int avail=0;for(int j=0;j<7;j++)if(pc[cols[j]]<2)avail|=1<<j;int n4=target<=10?chooseN[pc[avail]][4]:0,n5=target<=9&&!f?chooseN[pc[avail]][5]:0;if(!n4&&!n5)return;
for(int a=0;a<6;a++){L[a]=127;for(int j=0;j<7;j++)if(cols[j]>>a&1)L[a]&=~(1<<j);}
int can[6][6]={},fullT=0;
for(int t=0;t<(int)partitions.size();t++){
 int useful=tieMask[t]&~fullT;if(!useful)continue;auto&v=partitions[t];int k=v.size(),ls[6],may[6]={};for(int i=0;i<k;i++){ls[i]=127;for(int a=0;a<6;a++)if(v[i]>>a&1)ls[i]&=L[a];}
 if(!hall(ls,k))continue;
 for(int i=0;i<k;i++){int need=0;for(int j=0;j<(int)Ts.size();j++)if(useful>>j&1)for(int a=0;a<6;a++)if(v[i]>>a&1)need|=ls[i]&~can[j][a];if(!need)continue;int old=ls[i];for(int r=need;r;r&=r-1){ls[i]=r&-r;if(hall(ls,k))may[i]|=ls[i];}ls[i]=old;}
 for(int j=0;j<(int)Ts.size();j++)if(useful>>j&1){bool done=true;for(int a=0;a<6;a++){can[j][a]|=may[clof[t][a]];if(can[j][a]!=L[a])done=false;}if(done)fullT|=1<<j;}if(fullT==(1<<(int)Ts.size())-1)break;
}
for(int j=0;j<(int)Ts.size();j++){int T=Ts[j];for(int a=0;a<6;a++){if(T!=63&&(T>>a&1)&&w[a]+d[a]>6)continue;if(n5){t5+=n5;f5+=chooseN[pc[avail&~can[j][a]]][5];}if(n4)for(int b=a+1;b<6;b++){if(T!=63&&(T>>b&1)&&w[b]+d[b]>6)continue;t4+=n4;f4+=chooseN[pc[avail&~(can[j][a]|can[j][b])]][4];}}}}
void row(int a,int s,int f){if(s>target)return;if(a==6){if(s==target)test(f);return;}int old[7];copy(cols,cols+7,old);for(int m=0;m<128;m++){int z=pc[m];if(z>5||s+z>target||(z==5&&f))continue;bool ok=true;for(int j=0;j<7;j++)if(m>>j&1){if(pc[old[j]]==2)ok=false;if(j<6&&old[j]==old[j+1]&&!(m>>(j+1)&1))ok=false;}if(!ok)continue;for(int j=0;j<7;j++)cols[j]=old[j]|(((m>>j)&1)<<a);sort(cols,cols+7);int cap=0;for(int j=0;j<7;j++)cap+=min(5-a,2-pc[cols[j]]);if(s+z+cap<target)continue;w[a]=z;row(a+1,s+z,f+(z==5));}copy(old,old+7,cols);}
void run(unsigned m,int cb){fill(A,A+6,0);int e=pc[m&127]+__builtin_popcount(m>>7),k=0;for(int a=0;a<6;a++)for(int b=a+1;b<6;b++,k++)if(m>>k&1){A[a]|=1<<b;A[b]|=1<<a;}target=cb;if(target<9||target>10||cb+e<12||cb+e>17)return;for(int a=0;a<6;a++)d[a]=pc[A[a]];if(*max_element(d,d+6)<=2)return;Ts.clear();if(target+e==15){for(int k=0;k<6;k++)Ts.push_back(63^(1<<k));}else Ts={63};
 partitions.clear();p.clear();genpart(0);sort(partitions.begin(),partitions.end(),[](auto&a,auto&b){return a.size()<b.size();});clof.clear();tieMask.clear();for(auto&v:partitions){array<int,6>cl;int mask=0;for(int i=0;i<(int)v.size();i++){for(int a=0;a<6;a++)if(v[i]>>a&1)cl[a]=i;for(int j=0;j<(int)Ts.size();j++)if(pc[v[i]&Ts[j]]>=2)mask|=1<<j;}clof.push_back(cl);tieMask.push_back(mask);}
 prof=t4=t5=f4=f5=0;fill(cols,cols+7,0);row(0,0,0);cout<<"GRAPH "<<m<<" edges "<<e<<" cb "<<target<<" profiles "<<prof<<" tests4 "<<t4<<" tests5 "<<t5<<" fail4 "<<f4<<" fail5 "<<f5<<endl;}
int main(){for(int m=0;m<128;m++){pc[m]=__builtin_popcount((unsigned)m);if(m<64&&pc[m]==5)Ts.push_back(m);}for(int k=0;k<=7;k++)for(int z=0;z<(1<<k);z++)chooseN[k][pc[z]]++;unsigned m;int cb;while(cin>>m>>cb)run(m,cb);}
