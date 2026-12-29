#include<bits/stdc++.h>
using namespace std;
int cols[4],w[7],A[7],d[7],L[7],c[7],cap[11],rem[11],edges;vector<int>T;vector<bitset<330>>opp;bitset<330>live;int NT,samples;long long profiles,fail;
bool pack4(const bitset<330>&allow,int lo,int need){
 if(!need)return true;
 for(int i=lo;i<NT;i++)if(allow[i]){int m=T[i];bool ok=true;for(int a=0;a<11;a++)if((m>>a&1)&&!rem[a])ok=false;if(!ok)continue;for(int a=0;a<11;a++)rem[a]-=m>>a&1;if(pack4(allow,i,need-1)){for(int a=0;a<11;a++)rem[a]+=m>>a&1;return true;}for(int a=0;a<11;a++)rem[a]+=m>>a&1;}
 return false;}
void eliminate(){bool changed=true;while(changed){changed=false;bitset<330>next=live;for(int i=0;i<NT;i++)if(live[i]){
 copy(cap,cap+11,rem);for(int a=0;a<11;a++)rem[a]-=T[i]>>a&1;
 if(!pack4(live&opp[i],0,3)){next.reset(i);changed=true;}}
 live=next;}}
void sample(){samples++;bitset<330>fix;for(int i=0;i<NT;i++)if(live[i]){int m=0;for(int a=0;a<11;a++)if(T[i]>>a&1)m|=1<<(a<7?c[a]:a-7);if(__builtin_popcount((unsigned)m)<4)fix.set(i);}
 // retain opposite relation only if no witness simultaneous duplicates
 for(int a=0;a<NT;a++)if(fix[a])opp[a]&=~fix;
 if(samples%12==0)eliminate();}
void colour(int a){if(live.none())return;if(a<0){sample();return;}for(int p=0;p<4;p++)if(L[a]>>p&1){bool ok=true;for(int b=a+1;b<7;b++)if((A[a]>>b&1)&&c[b]==p)ok=false;if(ok){c[a]=p;colour(a-1);if(live.none())return;}}}
void check(int s){if(s<2||s>7)return;profiles++;for(int a=0;a<7;a++){L[a]=15;for(int p=0;p<4;p++)if(cols[p]>>a&1)L[a]&=~(1<<p);cap[a]=8-w[a]-d[a];}for(int p=0;p<4;p++)cap[p+7]=2-__builtin_popcount((unsigned)cols[p]);
 T.clear();for(int m=0;m<2048;m++)if(__builtin_popcount((unsigned)m)==4){bool ok=true;for(int a=0;a<11;a++)if((m>>a&1)&&!cap[a])ok=false;if(ok)T.push_back(m);}NT=T.size();live.reset();for(int i=0;i<NT;i++)live.set(i);opp.assign(NT,live);samples=0;colour(6);eliminate();fail+=live.any();}
void row(int a,int s){if(a==7){check(s);return;}int old[4];copy(cols,cols+4,old);for(int m=0;m<16;m++){int d=__builtin_popcount((unsigned)m);if(d>2)continue;bool ok=true;for(int i=0;i<4;i++)if(m>>i&1){if(__builtin_popcount((unsigned)old[i])==2)ok=false;if(i<3&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}if(!ok)continue;for(int i=0;i<4;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+4);w[a]=d;row(a+1,s+d);}copy(old,old+4,cols);}
void run(vector<int>S){fill(A,A+7,0);int v=0;edges=0;auto e=[](int a,int b){A[a]|=1<<b;A[b]|=1<<a;};for(int c:S){int m=abs(c);for(int j=0;j<m-1;j++)e(v+j,v+j+1);if(c>0)e(v,v+m-1);edges+=m-1+(c>0);v+=m;}if(edges<3)return;for(int a=0;a<7;a++)d[a]=__builtin_popcount((unsigned)A[a]);profiles=fail=0;row(0,0);cout<<"SHAPE";for(int z:S)cout<<" "<<z;cout<<" edges "<<edges<<" profiles "<<profiles<<" fail "<<fail<<endl;}
vector<int>sh,S;void part(int left,int i){if(!left){run(sh);return;}for(int j=i;j<(int)S.size();j++)if(abs(S[j])<=left){sh.push_back(S[j]);part(left-abs(S[j]),j);sh.pop_back();}}
int main(){for(int a=1;a<=7;a++)S.push_back(-a);for(int a=3;a<=7;a++)S.push_back(a);part(7,0);}
