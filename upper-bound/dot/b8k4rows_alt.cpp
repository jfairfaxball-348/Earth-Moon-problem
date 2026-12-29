#include<bits/stdc++.h>
using namespace std;int n=8,cols[4],w[8],A[8],degree[8],L[8],color[8],cap[12],countT[12],sz,sP;vector<int>types;long long nprof,ntype,fail[15];bool bad[15];
bool colour(){
 int x=-1,poss=0,bc=5;for(int a=0;a<8;a++)if(color[a]<0){int m=L[a];for(int b=0;b<8;b++)if((A[a]>>b&1)&&color[b]>=0)m&=~(1<<color[b]);int z=__builtin_popcount((unsigned)m);if(!z)return false;if(z<bc){bc=z;x=a;poss=m;}}
 if(x<0)return true;for(int p=0;p<4;p++)if(poss>>p&1){color[x]=p;if(colour()){color[x]=-1;return true;}color[x]=-1;}return false;
}
bool can(int a,int b,int p){fill(color,color+8,-1);if(a>=0){if(!(L[a]>>p&1))return false;color[a]=p;}if(b>=0){if(!(L[b]>>p&1)||(A[a]>>b&1))return false;color[b]=p;}return colour();}
bool extra(int a,int remain,int five){
 if(a==8)return remain==0;
 if(remain<0)return false;
 for(int x=0;x<=3&&x<=remain;x++){
 int z=w[a]+x;if(z>5||(z==5&&five))continue;int d=8-degree[a]-z;if(d<countT[a]||d>countT[a]+4)continue;
 if(extra(a+1,remain-x,five+(z==5)))return true;
 }
 return false;
}
void pack(int pos,int left){
 if(!left){int cq=0;for(int a=8;a<12;a++)cq+=countT[a];for(int cb=9;cb<=14;cb++)if(cb+sz>=17&&cb>=sP&&cb-sP<=6&&cq<=14-cb&&extra(0,cb-sP,0))bad[cb]=true;return;}
 for(int i=pos;i<(int)types.size();i++){int m=types[i];bool ok=true;for(int a=0;a<12;a++)if((m>>a&1)&&countT[a]>=cap[a])ok=false;if(!ok)continue;for(int a=0;a<12;a++)countT[a]+=m>>a&1;pack(i,left-1);for(int a=0;a<12;a++)countT[a]-=m>>a&1;}
}
void check(int sum){
 if(sum<3)return;sP=sum;nprof++;for(int a=0;a<8;a++){L[a]=15;for(int p=0;p<4;p++)if(cols[p]>>a&1)L[a]&=~(1<<p);cap[a]=min(4,8-degree[a]-w[a]);}for(int p=0;p<4;p++)cap[p+8]=2-__builtin_popcount((unsigned)cols[p]);
 bool equal[12][12]={};int may[8]={};
 for(int a=0;a<8;a++)for(int p=0;p<4;p++)if(can(a,-1,p)){may[a]|=1<<p;equal[a][8+p]=equal[8+p][a]=true;}
 for(int a=0;a<8;a++)for(int b=0;b<a;b++){int m=may[a]&may[b];for(int p=0;p<4;p++)if((m>>p&1)&&can(a,b,p)){equal[a][b]=equal[b][a]=true;break;}}
 types.clear();
 for(int m=0;m<4096;m++)if(__builtin_popcount((unsigned)m)==4){bool ok=true;for(int a=0;a<12;a++)if(m>>a&1){if(!cap[a])ok=false;for(int b=0;b<a;b++)if((m>>b&1)&&equal[a][b])ok=false;}if(ok)types.push_back(m);}
 if(types.empty())return;ntype++;fill(countT,countT+12,0);fill(bad,bad+15,false);pack(0,4);for(int cb=9;cb<=14;cb++)fail[cb]+=bad[cb];
}
void rowgen(int a,int sum){
 if(a==8){check(sum);return;}
 int old[4];copy(cols,cols+4,old);
 for(int m=0;m<16;m++){int d=__builtin_popcount((unsigned)m);if(d>2)continue;bool ok=true;for(int i=0;i<4;i++)if(m>>i&1){if(__builtin_popcount((unsigned)old[i])==2)ok=false;if(i<3&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}if(!ok)continue;for(int i=0;i<4;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+4);w[a]=d;rowgen(a+1,sum+d);}
 copy(old,old+4,cols);
}
void run(vector<int>shape){fill(A,A+8,0);int v=0;sz=0;auto e=[](int a,int b){A[a]|=1<<b;A[b]|=1<<a;};
 for(int c:shape){int m=abs(c);for(int j=0;j<m-1;j++)e(v+j,v+j+1);if(c>0)e(v,v+m-1);sz+=m-1+(c>0);v+=m;}if(sz<3)return;
 for(int a=0;a<8;a++)degree[a]=__builtin_popcount((unsigned)A[a]);nprof=ntype=0;fill(fail,fail+15,0);rowgen(0,0);cout<<"SHAPE";for(int c:shape)cout<<" "<<c;cout<<" edges "<<sz<<" profiles "<<nprof<<" types "<<ntype<<" fail";for(int cb=9;cb<=14;cb++)cout<<" "<<fail[cb];cout<<endl;}
vector<int>p;vector<int>opts;
void shapes(int left,int start){if(left==0){run(p);return;}for(int i=start;i<(int)opts.size();i++)if(abs(opts[i])<=left){p.push_back(opts[i]);shapes(left-abs(opts[i]),i);p.pop_back();}}
int main(){for(int i=1;i<=8;i++)opts.push_back(-i);for(int i=3;i<=8;i++)opts.push_back(i);shapes(8,0);}
