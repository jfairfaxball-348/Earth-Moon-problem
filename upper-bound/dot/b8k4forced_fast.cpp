#include<bits/stdc++.h>
using namespace std;
const int N=8,M=12;int A[N],d[N],col[4],w[N],L[N],c[N],pc[4096],cap[M],cnt[M],use[2][4096],eq[M],potential[M],E,sp;bool Adj[M][M];vector<int>opt,types,cl[4096],targets[3];long long seen,formed,noc,flags[3][15],pcount[3];bool live[3];
void record(){seen++;int groups[4]={};for(int a=0;a<N;a++)groups[c[a]]|=1<<a;for(int j=0;j<4;j++){int U=groups[j]|1<<(N+j);for(int z=U;z;z&=z-1){int a=__builtin_ctz((unsigned)z);eq[a]|=U^(1<<a);}}}
bool allEq(){for(int a=0;a<M;a++)if((eq[a]&potential[a])!=potential[a])return false;return true;}
void enumcol(int a){if(a==N){record();return;}int mask=L[a];for(int b=0;b<a;b++)if(A[a]>>b&1)mask&=~(1<<c[b]);for(int m=mask;m;m&=m-1){c[a]=__builtin_ctz((unsigned)m);enumcol(a+1);if(seen&&allEq())return;}}
bool degreeCompletion(int cb,int n){int rem=cb-sp;if(rem<0||rem>6)return false;int usedC=0;for(int a=N;a<M;a++)usedC+=cnt[a];if(usedC>14-cb)return false;bool dp[7][2]={};dp[0][0]=true;for(int a=0;a<N;a++){bool nx[7][2]={};for(int i=0;i<=rem;i++)for(int f=0;f<2;f++)if(dp[i][f])for(int z=0;z<=3&&i+z<=rem;z++){int W=w[a]+z,D=8-d[a]-W;if(W>5||f+(W==5)>1||D<cnt[a]||D>cnt[a]+8-n)continue;nx[i+z][f+(W==5)]=true;}memcpy(dp,nx,sizeof(dp));}return dp[rem][0]||dp[rem][1];}
bool addable(int t,int k){for(int z=t;z;z&=z-1)if(cnt[__builtin_ctz((unsigned)z)]>=cap[__builtin_ctz((unsigned)z)])return false;for(int q:cl[t])if(use[k][q]>=6-pc[q])return false;return true;}
void change(int t,int k,int dx){for(int z=t;z;z&=z-1)cnt[__builtin_ctz((unsigned)z)]+=dx;for(int q:cl[t])use[k][q]+=dx;}
bool pack(int pos,int count,int block,int mode,int cb){if(!count){if(mode==2&&block==0)return pack(0,3,1,mode,cb);return degreeCompletion(cb,mode==2?6:4);}int U=0;for(int j=pos;j<(int)types.size();j++)U|=types[j];int sum=0;for(int a=0;a<M;a++)if(U>>a&1)sum+=cap[a]-cnt[a];if(sum<4*count)return false;
 for(int j=pos;j<(int)types.size();j++)if(addable(types[j],block)){change(types[j],block,1);bool z=pack(j,count-1,block,mode,cb);change(types[j],block,-1);if(z)return true;}return false;}
void test(int s){if(s>7)return;sp=s;for(int m=0;m<3;m++)targets[m].clear();
 for(int cb=5;cb<=10;cb++)if(cb+s>=0&&cb>=s&&cb-s<=6&&cb+E>=17&&cb+E<=21)targets[0].push_back(cb);
 int cb=20-E;if(cb>=11&&cb<=13&&cb>=s&&cb-s<=6)targets[1].push_back(cb);
 for(int sum:{23,24}){int cb=sum-E;if(cb>=11&&cb<=13&&(sum!=24||cb>=12)&&cb>=s&&cb-s<=6)targets[2].push_back(cb);}
 if(targets[0].empty()&&targets[1].empty()&&targets[2].empty())return;for(int i=0;i<3;i++)if(!targets[i].empty())pcount[i]++;
 for(int a=0;a<N;a++){L[a]=15;for(int j=0;j<4;j++)if(col[j]>>a&1)L[a]&=~(1<<j);w[a]=4-pc[L[a]];cap[a]=8-d[a]-w[a];if(cap[a]<0)return;}for(int j=0;j<4;j++)cap[N+j]=2-pc[col[j]];
 // compute potential equality pairs and actual equality exactly across all proper colourings
 fill(eq,eq+M,0);fill(potential,potential+M,0);
 for(int a=0;a<N;a++)for(int j=0;j<4;j++)if(L[a]>>j&1){potential[a]|=1<<(N+j);potential[N+j]|=1<<a;}
 for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)if(!(A[a]>>b&1)&&(L[a]&L[b])){potential[a]|=1<<b;potential[b]|=1<<a;}
 seen=0;enumcol(0);if(!seen){noc++;cout<<"NO4 cols";for(int x:col)cout<<" "<<x;cout<<endl;return;}
 types.clear();for(int a=0;a<M;a++)if(cap[a]>0)for(int b=a+1;b<M;b++)if(cap[b]>0&&!(eq[a]>>b&1))for(int z=b+1;z<M;z++)if(cap[z]>0&&!((eq[a]|eq[b])>>z&1))for(int t=z+1;t<M;t++)if(cap[t]>0&&!((eq[a]|eq[b]|eq[z])>>t&1))types.push_back((1<<a)|(1<<b)|(1<<z)|(1<<t));
 if(types.empty())return;formed++;
 for(int a=0;a<M;a++)for(int b=a+1;b<M;b++)Adj[a][b]=b<N?(A[a]>>b&1):a<N?(col[b-N]>>a&1):1;
 for(int t:types){cl[t].clear();for(int q=t;q;q=(q-1)&t)if(pc[q]>=3){bool yes=true;for(int a=0;a<M;a++)if(q>>a&1)for(int b=a+1;b<M;b++)if((q>>b&1)&&!Adj[a][b])yes=false;if(yes)cl[t].push_back(q);}}
 for(int mode=0;mode<3;mode++)for(int cb:targets[mode])if(pack(0,mode==2?3:4,0,mode,cb)){flags[mode][cb]++;cout<<"RES "<<mode<<" cb "<<cb<<" cols";for(int x:col)cout<<" "<<x;cout<<" types";for(int t:types)cout<<" "<<t;cout<<endl;}
}
void gen(int p,int lo,int s){if(p==4){test(s);return;}for(int i=lo;i<(int)opt.size();i++){int t=opt[i];bool ok=true;for(int a=0;a<N;a++)if((t>>a&1)&&w[a]==2)ok=false;if(!ok)continue;for(int a=0;a<N;a++)w[a]+=t>>a&1;col[p]=t;gen(p+1,i,s+pc[t]);for(int a=0;a<N;a++)w[a]-=t>>a&1;}}
void run(unsigned g){fill(A,A+N,0);E=__builtin_popcount(g);int k=0;for(int a=0;a<N;a++)for(int b=a+1;b<N;b++,k++)if(g>>k&1){A[a]|=1<<b;A[b]|=1<<a;}for(int a=0;a<N;a++)d[a]=pc[A[a]];fill(w,w+N,0);formed=noc=0;memset(flags,0,sizeof(flags));fill(pcount,pcount+3,0);gen(0,0,0);
 cout<<"GRAPH "<<g<<" e "<<E<<" profiles ";for(int m=0;m<3;m++)cout<<pcount[m]<<" ";cout<<" formed "<<formed<<" noc "<<noc<<" risk";for(int m=0;m<3;m++){long long a=0;for(int cb=0;cb<=14;cb++)a+=flags[m][cb];cout<<" "<<a;}cout<<endl;}
int main(){for(int i=0;i<4096;i++){pc[i]=__builtin_popcount((unsigned)i);if(i<256&&pc[i]<=2)opt.push_back(i);}unsigned g;while(cin>>g)run(g);}
