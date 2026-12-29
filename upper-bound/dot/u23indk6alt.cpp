#include <bits/stdc++.h>
using namespace std;
long long total[15]={},bad[15]={},noPair=0;
int cols[7],w[6]; long long mandatory[15]={},specialfail=0;
void test(int s){
 for(auto x:cols)if(x==0)return;
 if(s<11)return;
 total[s]++;
 bool pairOk[7][7]={}; for(int i=0;i<7;i++)for(int j=0;j<i;j++)pairOk[i][j]=pairOk[j][i]=(cols[i]&cols[j])==0;
 bool good[6][6]={};bool any=false;int must=127;
 for(int i=0;i<7;i++)for(int j=0;j<7;j++)if(pairOk[i][j]){
  any=true;must&=(1<<i)|(1<<j);
  for(int a=0;a<6;a++)for(int b=a+1;b<6;b++)if((cols[i]&((1<<a)|(1<<b)))==0)good[a][b]=good[b][a]=true;
 }
 if(!any)noPair++;for(int p=0;p<7;p++)if((must>>p&1)&&__builtin_popcount((unsigned)cols[p])<2){mandatory[s]++; if(s==13){bool ok=false;for(int a=0;a<6;a++){bool all=true;for(int b=0;b<6;b++)if(b!=a&&!good[a][b])all=false;if(all&&(w[a]<=2||(w[a]<=3&&!(cols[p]>>a&1))))ok=true;}if(!ok)specialfail++;}break;}
 // Each row of weight <=3 must meet at least one of the six low vertices.
 // If all its possible partners are good, a monochromatic pair is attainable.
 for(int a=0;a<6;a++)if(w[a]<=3){bool all=true;for(int b=0;b<6;b++)if(b!=a&&!good[a][b])all=false;if(all)return;}
 bad[s]++;
}
void rec(int a,int s,int five){
 if(a==6){test(s);return;}
 if(s+5*(6-a)<11)return;
 int old[7];copy(cols,cols+7,old);
 // Row subsets; take a suffix of each group of equal columns. This is
 // exactly the unique sorted column extension of a fixed prefix.
 for(int m=0;m<128;m++){
  int z=__builtin_popcount((unsigned)m);if(z>5||(z==5&&five)||s+z>14)continue;
  bool ok=true;
  for(int i=0;i<7;i++)if(m>>i&1){
   if(__builtin_popcount((unsigned)old[i])==2)ok=false;
   if(i<6 && old[i]==old[i+1] && !(m>>(i+1)&1))ok=false;
  }
  if(!ok)continue;
  for(int i=0;i<7;i++)cols[i]=old[i]|(((m>>i)&1)<<a);
  sort(cols,cols+7);w[a]=z;rec(a+1,s+z,five+(z==5));
 }
 copy(old,old+7,cols);
}
int main(){rec(0,0,0);long long n=0,b=0;for(int s=11;s<=14;s++){cout<<s<<" "<<total[s]<<" bad "<<bad[s]<<" mandatory "<<mandatory[s]<<endl;n+=total[s];b+=bad[s];}cout<<"total "<<n<<" bad "<<b<<" noPair "<<noPair<<" specialfail "<<specialfail<<endl;}
