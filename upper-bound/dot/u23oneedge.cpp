#include <bits/stdc++.h>
using namespace std;
int b, cols[7], w[9]; vector<int> opts; long long total[15],zero[15],one[15],noCommon[15];int MINC,MAXC;
void test(int s){
 if(s<MINC||s>MAXC)return;
 int five=0; for(int a=0;a<b;a++)five+=w[a]==5;if(five>1)return;
 // At least one pair admissible on all B; edge ends must get opposite colours.
 int np=0;
 for(int p=0;p<7;p++)for(int q=p+1;q<7;q++)
 if(!(cols[p]&cols[q])&&(cols[p]&3)!=3&&(cols[q]&3)!=3)np++;
 total[s]++;zero[s]+=np==0;one[s]+=np==1;
 bool common=false;for(auto m:cols)if(m==0)common=true;
 noCommon[s]+=!common;
}
void gen(int p,int lo,int s){
 if(s+2*(7-p)<MINC||s>MAXC)return;
 if(p==7){test(s);return;}
 for(int i=lo;i<(int)opts.size();i++){
  int m=opts[i];bool ok=true;for(int a=0;a<b;a++)if((m>>a&1)&&w[a]==5)ok=false;if(!ok)continue;
  for(int a=0;a<b;a++)w[a]+=m>>a&1;cols[p]=m;gen(p+1,i,s+__builtin_popcount((unsigned)m));for(int a=0;a<b;a++)w[a]-=m>>a&1;
 }
}
int main(int argc,char**argv){b=atoi(argv[1]);MINC=atoi(argv[2]);MAXC=atoi(argv[3]);for(int i=0;i<1<<b;i++)if(__builtin_popcount((unsigned)i)<=2)opts.push_back(i);gen(0,0,0);for(int s=MINC;s<=MAXC;s++)cout<<b<<" "<<s<<" "<<total[s]<<" zero "<<zero[s]<<" one "<<one[s]<<" nocommon "<<noCommon[s]<<endl;}
