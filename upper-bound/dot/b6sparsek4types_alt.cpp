#include<bits/stdc++.h>
using namespace std;int n=6,cols[4],w[6],A[6],degree[6],L[6],color[6],cap[11],countT[11],sz,sP;vector<int>types;long long nprof,ntype,fail[2][15];bool bad[15];int need,tri[1024];vector<int>cliques[1024];bool edge[10][10];
bool colour(){
 int x=-1,poss=0,bc=5;for(int a=0;a<6;a++)if(color[a]<0){int m=L[a];for(int b=0;b<6;b++)if((A[a]>>b&1)&&color[b]>=0)m&=~(1<<color[b]);int z=__builtin_popcount((unsigned)m);if(!z)return false;if(z<bc){bc=z;x=a;poss=m;}}
 if(x<0)return true;for(int p=0;p<4;p++)if(poss>>p&1){color[x]=p;if(colour()){color[x]=-1;return true;}color[x]=-1;}return false;
}
bool can(int a,int b,int p){fill(color,color+6,-1);if(a>=0){if(!(L[a]>>p&1))return false;color[a]=p;}if(b>=0){if(!(L[b]>>p&1)||(A[a]>>b&1))return false;color[b]=p;}return colour();}
bool extra(int a,int remain,int five){
 if(a==6)return remain==0;
 if(remain<0)return false;
 for(int x=0;x<=3&&x<=remain;x++){
 int z=w[a]+x;if(z>5||(z==5&&five))continue;int d=8-degree[a]-z;if(d<countT[a]||d>countT[a]+10-need)continue;
 if(extra(a+1,remain-x,five+(z==5)))return true;
 }
 return false;
}
void pack(int pos,int left){
 if(!left){int cq=0;for(int a=6;a<10;a++)cq+=countT[a];for(int cb=0;cb<=14;cb++)if(cb+sz>=0&&cb>=sP&&cb-sP<=6&&cq<=14-cb&&extra(0,cb-sP,0))bad[cb]=true;return;}
 if(pos==(int)types.size())return;int m=types[pos],hi=left;for(int a=0;a<10;a++)if(m>>a&1)hi=min(hi,cap[a]-countT[a]);for(int t:cliques[m])hi=min(hi,6-__builtin_popcount((unsigned)t)-tri[t]);for(int k=hi;k>=0;k--){for(int a=0;a<10;a++)if(m>>a&1)countT[a]+=k;for(int t:cliques[m])tri[t]+=k;pack(pos+1,left-k);for(int a=0;a<10;a++)if(m>>a&1)countT[a]-=k;for(int t:cliques[m])tri[t]-=k;}
}
void check(int sum){
 if(sum>7)return;sP=sum;nprof++;for(int a=0;a<6;a++){L[a]=15;for(int p=0;p<4;p++)if(cols[p]>>a&1)L[a]&=~(1<<p);cap[a]=min(4,8-degree[a]-w[a]);}for(int p=0;p<4;p++)cap[p+6]=2-__builtin_popcount((unsigned)cols[p]);
 for(int a=0;a<10;a++)for(int b=a+1;b<10;b++)edge[a][b]=b<6?(A[a]>>b&1):a<6?(cols[b-6]>>a&1):1;bool equal[11][11]={};int may[6]={};
 for(int a=0;a<6;a++)for(int p=0;p<4;p++)if(can(a,-1,p)){may[a]|=1<<p;equal[a][6+p]=equal[6+p][a]=true;}
 for(int a=0;a<6;a++)for(int b=0;b<a;b++){int m=may[a]&may[b];for(int p=0;p<4;p++)if((m>>p&1)&&can(a,b,p)){equal[a][b]=equal[b][a]=true;break;}}
 types.clear();
 for(int m=0;m<1024;m++)if(__builtin_popcount((unsigned)m)==4){bool ok=true;for(int a=0;a<10;a++)if(m>>a&1){if(!cap[a])ok=false;for(int b=0;b<a;b++)if((m>>b&1)&&equal[a][b])ok=false;}if(ok){types.push_back(m);cliques[m].clear();for(int t=m;t;t=(t-1)&m)if(__builtin_popcount((unsigned)t)>=3){bool yes=true;for(int a=0;a<10;a++)if(t>>a&1)for(int b=a+1;b<10;b++)if((t>>b&1)&&!edge[a][b])yes=false;if(yes)cliques[m].push_back(t);}}}
 if(types.empty())return;ntype++;fill(countT,countT+11,0);for(need=3;need<=4;need++){fill(bad,bad+15,false);pack(0,need);for(int cb=0;cb<=14;cb++)if(bad[cb])fail[need-3][cb]++;}
}
void rowgen(int a,int sum){
 if(a==6){check(sum);return;}
 int old[4];copy(cols,cols+4,old);
 for(int m=0;m<16;m++){int d=__builtin_popcount((unsigned)m);if(d>2)continue;bool ok=true;for(int i=0;i<4;i++)if(m>>i&1){if(__builtin_popcount((unsigned)old[i])==2)ok=false;if(i<3&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}if(!ok)continue;for(int i=0;i<4;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+4);w[a]=d;rowgen(a+1,sum+d);}
 copy(old,old+4,cols);
}
void run(unsigned m){fill(A,A+6,0);int bit=0;sz=__builtin_popcount(m);for(int a=0;a<6;a++)for(int b=a+1;b<6;b++,bit++)if(m>>bit&1){A[a]|=1<<b;A[b]|=1<<a;}for(int a=0;a<6;a++)degree[a]=__builtin_popcount((unsigned)A[a]);if(*max_element(degree,degree+6)<=2)return;nprof=ntype=0;memset(fail,0,sizeof(fail));rowgen(0,0);cout<<"GRAPH "<<m<<" edges "<<sz<<" profiles "<<nprof<<" raw "<<ntype<<" fail3";for(int cb=0;cb<=14;cb++)cout<<" "<<fail[0][cb];cout<<" fail4";for(int cb=0;cb<=14;cb++)cout<<" "<<fail[1][cb];cout<<endl;}
int main(){unsigned m;while(cin>>m)run(m);}
