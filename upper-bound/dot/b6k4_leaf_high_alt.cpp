#include<bits/stdc++.h>
using namespace std;using U=uint64_t;int cols[7],w[7],pc[128],s;vector<int>P;long long prof[11],tests[11],fail[11];int mn[11];
void test(int s){
 if(s<0)return;prof[s]++;
 U good=0,may[7][7]={};
 for(int i=0;i<35;i++){int mask=P[i],L[7],nSat[7]={};bool ok=true;for(int x=0;x<6;x++){L[x]=mask;for(int p=0;p<7;p++)if(cols[p]>>x&1)L[x]&=~(1<<p);if(pc[L[x]]<2)ok=false;if(pc[L[x]]==2)for(int p=0;p<7;p++)if(L[x]>>p&1)nSat[p]++;}if(!ok)continue;good|=1ull<<i;
 for(int x=0;x<6;x++)for(int p=0;p<7;p++)if((L[x]>>p&1)&&nSat[p]-(pc[L[x]]==2)<2)may[x][p]|=1ull<<i;}
 int avail=0,n5=0;for(int p=0;p<7;p++)if(pc[cols[p]]<2)avail|=1<<p;for(int x=0;x<6;x++)n5+=w[x]==5;
 for(int F=0;F<128;F++)if((F&avail)==F&&(pc[F]==4||pc[F]==5)&&pc[F]<=14-s&&!(n5&&pc[F]==5)){
 int k=pc[F],left=14-s-k;int f=1-n5-(k==5);U can[7]={},slack=0;
 for(int x=0;x<6;x++)for(int p=0;p<7;p++)if(F>>p&1)can[x]|=may[x][p];for(int i=0;i<35;i++)if((good>>i&1)&&pc[P[i]&F]>=k-1)slack|=1ull<<i;
 for(int a=0;a<6;a++)for(int b=a;b<6;b++)if((k==4)==(a<b)){int n=__builtin_popcountll(slack|can[a]|can[b]);int upper=left<3?0:left==3?1:left==4?5:left==5?(f?10:5):left==6?13:22;tests[s]++;mn[s]=min(mn[s],n);if(n<=upper){fail[s]++;if(fail[s]<=3){cout<<"FAIL "<<s<<" F "<<F<<" pair "<<a<<","<<b<<" n "<<n<<" upper "<<upper<<" cols";for(int m:cols)cout<<" "<<m;cout<<endl;}}}
 }
}
void row(int a,int s,int five){if(s>10)return;if(a==6){test(s);return;}int old[7];copy(cols,cols+7,old);for(int m=0;m<128;m++){int z=pc[m];if(z>5||(z==5&&five)||s+z>10)continue;bool ok=true;for(int i=0;i<7;i++)if(m>>i&1){if(pc[old[i]]==2)ok=false;if(i<6&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}if(!ok)continue;for(int i=0;i<7;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+7);w[a]=z;row(a+1,s+z,five+(z==5));}copy(old,old+7,cols);}
int main(){for(int i=0;i<128;i++){pc[i]=__builtin_popcount((unsigned)i);if(pc[i]==4)P.push_back(i);}fill(mn,mn+11,999);row(0,0,0);for(int s=0;s<=10;s++)cout<<"cb "<<s<<" profiles "<<prof[s]<<" tests "<<tests[s]<<" min "<<mn[s]<<" fail "<<fail[s]<<endl;}
