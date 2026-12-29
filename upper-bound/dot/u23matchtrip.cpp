#include <bits/stdc++.h>
using namespace std;
int b=7,k,cols[7],w[8],rows[8],pairto[8],MINC,MAXC; vector<int> opts; long long total[15],zer[15],needbad[15],mand[15],strongbad[15],specbad[15]; 
void test(int s){
 if(s<MINC||s>MAXC)return;int n5=0;for(int a=0;a<b;a++)n5+=w[a]==5;if(n5>1)return;
 total[s]++;
 for(int a=0;a<b;a++){rows[a]=0;for(int p=0;p<7;p++)if(cols[p]>>a&1)rows[a]|=1<<p;}
 int must=127,np=0;int good[8]={};int rgood[8]={}; // rgood[x] bitmask of colours x can take in a feasible triple
 int allow[8],poss[8];
 for(int P=0;P<128;P++)if(__builtin_popcount((unsigned)P)==3){
  bool safe=true;for(int a=0;a<b;a++){allow[a]=P&~rows[a];if(!allow[a]){safe=false;break;}}
  if(!safe)continue;
  for(int a=0;a<2*k;a+=2)if(__builtin_popcount((unsigned)(allow[a]|allow[a+1]))<2)safe=false;
  if(!safe)continue;
  np++;must&=P;
  for(int a=0;a<b;a++){poss[a]=allow[a];int y=pairto[a];if(y>=0&&__builtin_popcount((unsigned)allow[y])==1)poss[a]&=~allow[y];rgood[a]|=poss[a];}
  for(int a=0;a<b;a++)for(int y=a+1;y<b;y++)if(pairto[a]!=y&&(poss[a]&poss[y])){good[a]|=1<<y;good[y]|=1<<a;}
 }
 if(!np){zer[s]++;return;}
 // Universal good row forcing at least one K5 neighbour.
 bool ok=false,strong=false;int cl=13-s,mandatory=0;
 for(int p=0;p<7;p++)if((must>>p&1)&&__builtin_popcount((unsigned)cols[p])<2)mandatory|=1<<p;
 for(int a=0;a<b;a++){int all=(1<<b)-1;all&=~(1<<a);if(pairto[a]>=0)all&=~(1<<pairto[a]);
 if(good[a]==all && w[a]+(pairto[a]>=0)<=3){ok=true;if(4-w[a]-(pairto[a]>=0)>cl)strong=true;}}
 if(!ok){needbad[s]++;if(needbad[s]<4){cout<<"BAD GOOD "<<k<<" "<<s<<" cols";for(int p:cols)cout<<" "<<p;cout<<" weights";for(int a=0;a<b;a++)cout<<" "<<w[a];cout<<endl;}}
 if(mandatory){mand[s]++;if(!strong)strongbad[s]++;
 // For each mandatory colour r, if some row with universal-good and sees >=1 K5 vertex
 // can itself take r, helps when c_v=1, but not automatically when c_v=2.
 bool spec=true;for(int p=0;p<7;p++)if(mandatory>>p&1){bool pr=false;for(int a=0;a<b;a++){int all=((1<<b)-1)&~(1<<a);if(pairto[a]>=0)all&=~(1<<pairto[a]);if(good[a]==all&&w[a]+(pairto[a]>=0)<=3&&((4-w[a]-(pairto[a]>=0)>cl)||((rgood[a]>>p&1)&&cl==1)))pr=true;}if(!pr)spec=false;}if(!spec)specbad[s]++;}
}
void gen(int p,int lo,int s){
 if(s+2*(7-p)<MINC||s>MAXC)return;if(p==7){test(s);return;}
 for(int i=lo;i<(int)opts.size();i++){int m=opts[i];bool ok=true;for(int a=0;a<b;a++)if((m>>a&1)&&w[a]==5)ok=false;if(!ok)continue;for(int a=0;a<b;a++)w[a]+=m>>a&1;cols[p]=m;gen(p+1,i,s+__builtin_popcount((unsigned)m));for(int a=0;a<b;a++)w[a]-=m>>a&1;}
}
int main(int argc,char**argv){k=atoi(argv[1]);MINC=13-k;MAXC=13;for(int a=0;a<b;a++)pairto[a]=a<2*k?a^1:-1;for(int i=0;i<1<<b;i++)if(__builtin_popcount((unsigned)i)<=2)opts.push_back(i);gen(0,0,0);for(int s=MINC;s<=MAXC;s++)cout<<k<<" "<<s<<" "<<total[s]<<" zero "<<zer[s]<<" badrow "<<needbad[s]<<" mandatory "<<mand[s]<<" strongbad "<<strongbad[s]<<" specialbad "<<specbad[s]<<endl;}
