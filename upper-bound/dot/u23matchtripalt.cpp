#include <bits/stdc++.h>
using namespace std;
int cols[7],w[7],k,start;
long long countS[14]={},zeroS[14]={},rowS[14]={},mandS[14]={},strongS[14]={};
void check(int s){
 if(s<start||s>13)return;
 countS[s]++;
 int usable[7][7]={},must=127,nt=0,mask[7]={};
 for(int a=0;a<7;a++)for(int j=0;j<7;j++)if(cols[j]>>a&1)mask[a]|=1<<j;
 for(int p=0;p<7;p++)for(int q=p+1;q<7;q++)for(int r=q+1;r<7;r++){
 int P=(1<<p)|(1<<q)|(1<<r),allowed[7],rowColours[7]={};
 for(int a=0;a<7;a++)allowed[a]=P&~mask[a];
 bool ok=true;for(int a=2*k;a<7;a++){rowColours[a]=allowed[a];ok&=allowed[a]!=0;}
 for(int a=0;a<2*k;a+=2){for(int i=0;i<7;i++)if(allowed[a]>>i&1)for(int j=0;j<7;j++)if(i!=j&&(allowed[a+1]>>j&1)){rowColours[a]|=1<<i;rowColours[a+1]|=1<<j;}if(!rowColours[a])ok=false;}
 if(!ok)continue;
 nt++;must&=P;
 for(int a=0;a<7;a++)for(int b=0;b<a;b++)if(!(a<2*k&&b==(a^1))&&(rowColours[a]&rowColours[b]))usable[a][b]=usable[b][a]=1;
 }
 if(!nt)zeroS[s]++;
 bool good=false,strong=false;
 for(int a=0;a<7;a++){
 int outside=4-w[a]-(a<2*k);if(outside<=0)continue;
 bool row=true;for(int b=0;b<7;b++)if(b!=a&&!(a<2*k&&b==(a^1)))row&=usable[a][b];
 if(row){good=true;strong|=outside>13-s;}
 }
 if(!good)rowS[s]++;
 bool m=false;for(int j=0;j<7;j++)if((must>>j&1)&&__builtin_popcount((unsigned)cols[j])<2)m=true;
 if(m){mandS[s]++;strongS[s]+=!strong;}
}
void row(int a,int s,int five){
 if(a==7){check(s);return;}
 if(s+5*(7-a)<start)return;
 int old[7];copy(cols,cols+7,old);
 for(int m=0;m<128;m++){
 int d=__builtin_popcount((unsigned)m);if(d>5||(d==5&&five)||s+d>13)continue;
 bool ok=true;for(int i=0;i<7;i++)if(m>>i&1){if(__builtin_popcount((unsigned)old[i])==2)ok=false;if(i<6&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}
 if(!ok)continue;
 for(int i=0;i<7;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+7);w[a]=d;row(a+1,s+d,five+(d==5));
 }
 copy(old,old+7,cols);
}
int main(int argc,char**argv){k=atoi(argv[1]);start=13-k;row(0,0,0);for(int s=start;s<=13;s++)cout<<k<<" "<<s<<" "<<countS[s]<<" zero "<<zeroS[s]<<" badrow "<<rowS[s]<<" mandatory "<<mandS[s]<<" strongbad "<<strongS[s]<<endl;}
