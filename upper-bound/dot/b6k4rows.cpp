#include<bits/stdc++.h>
using namespace std;int n=6,cols[4],row[6],deg[6],A[6],sz,ss,avail[6],fix[6],idx[6];vector<pair<int,int>> comp;vector<int>opts;
int fd[11],cap[11],used[11];vector<int>types,path;long long profiles=0,typecases=0,fail[15],profilesS[15];
bool feasible(){
 for(auto [start,c]:comp){int m=abs(c),end=start+m-1;bool good=false;
 int first=avail[start];if(fix[start]>=0)first&=1<<fix[start];int F=first;
 for(int a=0;a<4;a++)if(F>>a&1){int poss=1<<a;for(int v=start+1;v<=end&&poss;v++){int L=avail[v];if(fix[v]>=0)L&=1<<fix[v];if(__builtin_popcount((unsigned)poss)==1)L&=~poss;poss=L;}if(c>0)poss&=~(1<<a);if(poss){good=true;break;}}
 if(!good)return false;}return true;}
bool degreepossible(int cB){
 int extra=cB-ss,cQ=0,minsum=0,maxsum=0;
 if(extra<0||extra>6)return false;
 for(int j=6;j<10;j++)cQ+=used[j];if(cQ>14-cB)return false;
 int maxwithout5=0,maxgain=0;
 for(int x=0;x<6;x++){
 int s=__builtin_popcount((unsigned)row[x]);
 int lo=max(0,8-deg[x]-s-used[x]-6),hi=min({3,5-s,8-deg[x]-s-used[x]});
 if(lo>hi)return false;minsum+=lo;maxsum+=hi;
 int hi4=min(hi,4-s);maxwithout5+=hi4;maxgain=max(maxgain,hi-hi4);}
 if(minsum>extra||extra>maxsum||extra>maxwithout5+maxgain)return false;
 int mandatory5=0;for(int x=0;x<6;x++){int s=__builtin_popcount((unsigned)row[x]),lo=max(0,8-deg[x]-s-used[x]-6);mandatory5+=s+lo==5;}return mandatory5<=1;
}
bool found[15];
void pack(int first,int k){
 if(!k){for(int cb=0;cb<=14;cb++)if(cb+sz>=2&&degreepossible(cb))found[cb]=true;return;}
 for(int i=first;i<(int)types.size();i++){int m=types[i];bool ok=true;for(int j=0;j<10;j++)if((m>>j&1)&&used[j]>=cap[j])ok=false;if(!ok)continue;for(int j=0;j<10;j++)used[j]+=m>>j&1;path.push_back(i);pack(i,k-1);path.pop_back();for(int j=0;j<10;j++)used[j]-=m>>j&1;}}
void check(int s){
 ss=s;profiles++;profilesS[s]++;
 for(int x=0;x<6;x++){row[x]=0;for(int p=0;p<4;p++)if(cols[p]>>x&1)row[x]|=1<<p;avail[x]=15^row[x];cap[x]=min(4,8-deg[x]-__builtin_popcount((unsigned)row[x]));}
 for(int p=0;p<4;p++)cap[6+p]=2-__builtin_popcount((unsigned)cols[p]);
 fill(fd,fd+11,0);fill(fix,fix+6,-1);
 int possible[6]={};
 for(int x=0;x<6;x++)for(int p=0;p<4;p++)if(avail[x]>>p&1){fix[x]=p;if(feasible())possible[x]|=1<<p;fix[x]=-1;}
 for(int x=0;x<10;x++)for(int y=x+1;y<10;y++){bool diff=true;
 if(x<6&&y<6&&!(A[x]>>y&1)){int c=possible[x]&possible[y];for(int p=0;p<4;p++)if(c>>p&1){fix[x]=fix[y]=p;bool same=feasible();fix[x]=fix[y]=-1;if(same){diff=false;break;}}}
 if(x<6&&y>=6)diff=!(possible[x]>>(y-6)&1);
 if(diff){fd[x]|=1<<y;fd[y]|=1<<x;}}
 types.clear();for(int a=0;a<10;a++)if(cap[a])for(int b=a+1;b<10;b++)if(cap[b]&&(fd[a]>>b&1))for(int c=b+1;c<10;c++)if(cap[c]&&(fd[a]>>c&1)&&(fd[b]>>c&1))for(int d=c+1;d<10;d++)if(cap[d]&&(fd[a]>>d&1)&&(fd[b]>>d&1)&&(fd[c]>>d&1))types.push_back((1<<a)|(1<<b)|(1<<c)|(1<<d));
 if(types.empty())return;typecases++;
 fill(used,used+11,0);fill(found,found+15,false);path.clear();pack(0,4);
 for(int cb=0;cb<=14;cb++)if(found[cb]){if(s<8)cout<<"UNSATURATED FAIL "<<s<<" "<<cb<<endl;fail[cb]++;if(fail[cb]<=2){cout<<"FAIL "<<sz<<" cb "<<cb<<" cols";for(int c:cols)cout<<" "<<c;cout<<" types";for(int x:types)cout<<" "<<x;cout<<endl;}}
}
int weights[6];
void gen(int p,int lo,int s){if(p==4){check(s);return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i];bool ok=true;for(int x=0;x<6;x++)if((m>>x&1)&&weights[x]==2)ok=false;if(!ok)continue;for(int x=0;x<6;x++)weights[x]+=m>>x&1;cols[p]=m;gen(p+1,i,s+__builtin_popcount((unsigned)m));for(int x=0;x<6;x++)weights[x]-=m>>x&1;}}
void run(vector<int>shape){comp.clear();fill(A,A+6,0);int v=0;sz=0;auto e=[](int a,int b){A[a]|=1<<b;A[b]|=1<<a;};
 for(int c:shape){int m=abs(c);comp.emplace_back(v,c);for(int j=0;j<m-1;j++)e(v+j,v+j+1);if(c>0)e(v,v+m-1);sz+=m-1+(c>0);v+=m;}
 for(int a=0;a<6;a++)deg[a]=__builtin_popcount((unsigned)A[a]);profiles=typecases=0;fill(fail,fail+15,0);gen(0,0,0);cout<<"SHAPE";for(int c:shape)cout<<" "<<c;cout<<" edges "<<sz<<" profiles "<<profiles<<" types "<<typecases<<" fail";for(int cb=0;cb<=14;cb++)cout<<" "<<fail[cb];cout<<endl;}
vector<int>sh;vector<int>possShape;
void parts(int left,int j){if(!left){run(sh);return;}for(int i=j;i<(int)possShape.size();i++)if(abs(possShape[i])<=left){sh.push_back(possShape[i]);parts(left-abs(possShape[i]),i);sh.pop_back();}}
int main(int argc,char**argv){for(int x=0;x<64;x++)if(__builtin_popcount((unsigned)x)<=2)opts.push_back(x);if(argc>1){vector<int>sh;for(int j=1;j<argc;j++)sh.push_back(atoi(argv[j]));run(sh);return 0;}for(int i=1;i<=6;i++)possShape.push_back(-i);for(int i=3;i<=6;i++)possShape.push_back(i);parts(6,0);}
