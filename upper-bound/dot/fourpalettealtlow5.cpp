#include <bits/stdc++.h>
using namespace std;int k,cols[7],w[4],mn[15],lowmin=999; vector<int> opts;long long countS[15],badS[15],badshape=0,lowcount=0,lowbad=0;
void check(int s){
 int n5=0;for(int a=0;a<k;a++){if(w[a]<3)return;n5+=w[a]==5;}if(n5>1)return;
 int good[35],n=0;
 for(int p=0;p<7;p++)for(int q=p+1;q<7;q++)for(int r=q+1;r<7;r++)for(int t=r+1;t<7;t++){
 bool ok=true;for(int a=0;a<k;a++)if((cols[p]>>a&1)+(cols[q]>>a&1)+(cols[r]>>a&1)+(cols[t]>>a&1)>2)ok=false;
 if(ok)good[n++]=(1<<p)|(1<<q)|(1<<r)|(1<<t);}
 countS[s]++;mn[s]=min(mn[s],n);
 if(!n){badS[s]++;vector<int>d(w,w+k);sort(d.begin(),d.end());badshape+=d!=vector<int>{4,4,5};}
 if(s<=9&&n5==0){int cap=0;for(int j=0;j<7;j++)if(__builtin_popcount((unsigned)cols[j])<=1)cap|=1<<j;
 for(int L=0;L<128;L++)if(__builtin_popcount((unsigned)L)==5&&(L&cap)==L){int z=0,A=127^L;for(int i=0;i<n;i++)z+=(good[i]&A)!=A;lowcount++;lowmin=min(lowmin,z);lowbad+=z==0;}}
}
void gen(int p,int lo,int s){if(s>14)return;if(p==7){check(s);return;}for(int i=lo;i<(int)opts.size();i++){int x=opts[i];bool ok=true;for(int a=0;a<k;a++)if((x>>a&1)&&w[a]==5)ok=false;if(!ok)continue;for(int a=0;a<k;a++)w[a]+=x>>a&1;cols[p]=x;gen(p+1,i,s+__builtin_popcount((unsigned)x));for(int a=0;a<k;a++)w[a]-=x>>a&1;}}
int main(){fill(mn,mn+15,999);for(k=0;k<=4;k++){opts.clear();for(int x=0;x<(1<<k);x++)if(__builtin_popcount((unsigned)x)<=2)opts.push_back(x);gen(0,0,0);}for(int s=0;s<=14;s++)if(countS[s])cout<<s<<" "<<countS[s]<<" min "<<mn[s]<<" bad "<<badS[s]<<endl;cout<<"low4 "<<lowcount<<" min "<<lowmin<<" bad "<<lowbad<<" badshape "<<badshape<<endl;}

