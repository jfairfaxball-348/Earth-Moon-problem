#include<bits/stdc++.h>
using namespace std;
int k,s,cols[7],w[6],row[6],mate[6],d[6],cnt[7];vector<int>opts;
long long total=0,fail=0,no3=0;int ncolour;
bool dfs(int x,int P){
 if(x==6){ncolour++;for(int p=0;p<7;p++)if((P>>p&1)&&cnt[p]+2-__builtin_popcount((unsigned)cols[p])<=4)return true;return false;}
 for(int p=0;p<7;p++)if((P>>p&1)&&!(row[x]>>p&1)&&(mate[x]<0||mate[x]>x||d[mate[x]]!=p)){d[x]=p;cnt[p]+=8-w[x]-(mate[x]>=0);if(dfs(x+1,P)){cnt[p]-=8-w[x]-(mate[x]>=0);return true;}cnt[p]-=8-w[x]-(mate[x]>=0);}return false;
}
void test(){int n5=0;for(int x=0;x<6;x++)n5+=w[x]==5;if(n5>1)return;total++;
 for(int x=0;x<6;x++){row[x]=0;for(int p=0;p<7;p++)if(cols[p]>>x&1)row[x]|=1<<p;}
 ncolour=0;for(int P=0;P<128;P++)if(__builtin_popcount((unsigned)P)==3&&dfs(0,P))return;
 fail++;no3+=ncolour==0;if(fail<=10){cout<<"FAIL "<<k<<" "<<s<<" cols";for(int x:cols)cout<<" "<<x;cout<<" assignments "<<ncolour<<endl;}
}
void gen(int p,int lo,int sum){if(sum+2*(7-p)<s||sum>s)return;if(p==7){if(sum==s)test();return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i];bool ok=true;for(int x=0;x<6;x++)if((m>>x&1)&&w[x]==5)ok=false;if(!ok)continue;for(int x=0;x<6;x++)w[x]+=m>>x&1;cols[p]=m;gen(p+1,i,sum+__builtin_popcount((unsigned)m));for(int x=0;x<6;x++)w[x]-=m>>x&1;}}
int main(int argc,char**argv){k=atoi(argv[1]);s=16-k;for(int a=0;a<6;a++)mate[a]=a<2*k?a^1:-1;for(int x=0;x<64;x++)if(__builtin_popcount((unsigned)x)<=2)opts.push_back(x);gen(0,0,0);cout<<k<<" "<<s<<" profiles "<<total<<" fail "<<fail<<" no3 "<<no3<<endl;}
