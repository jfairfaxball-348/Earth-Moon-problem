#include<bits/stdc++.h>
using namespace std;
const int N=7,TN=11;int cols[4],w[7],deg[7],A[7],L[7],c[7],cap[11],sz,sP,cnt[11],firstC[11];vector<int>opts,T;vector<bitset<330>> opp;bitset<330> active;int NT;long long prof,fail[14],raw,samples;bool found[14];
bool extra(int a,int rem,int five){if(a==7)return rem==0;if(rem<0)return false;for(int x=0;x<=3&&x<=rem;x++){int z=w[a]+x,D=8-deg[a]-z;if(z>5||(z==5&&five)||D<cnt[a]||D>cnt[a]+3)continue;if(extra(a+1,rem-x,five+(z==5)))return true;}return false;}
bool checkDegree(){int cq=0;for(int a=7;a<11;a++)cq+=cnt[a];bool ok=false;for(int cb=8;cb<=13;cb++)if(cb+sz>=16&&cb>=sP&&cb-sP<=6&&cq<=13-cb&&extra(0,cb-sP,0)){found[cb]=true;ok=true;}return ok;}
// pack a four-row clique into a candidate list; then pack second clique using intersection of incompatibilities.
bool second(bitset<330> cand,int start,int k){if(!k)return checkDegree();if(cand.none())return false;bool ok=false;
 for(int i=start;i<NT;i++)if(cand[i]){int m=T[i];bool x=true;for(int a=0;a<TN;a++)if((m>>a&1)&&cnt[a]>=cap[a])x=false;if(!x)continue;for(int a=0;a<TN;a++)cnt[a]+=m>>a&1;ok|=second(cand,i,k-1);for(int a=0;a<TN;a++)cnt[a]-=m>>a&1;}return ok;}
bool first(bitset<330> cand,bitset<330> other,int start,int k){if(!k)return second(other,0,3);if(cand.none()||other.none())return false;bool ok=false;
 for(int i=start;i<NT;i++)if(cand[i]){int m=T[i];bool x=true;for(int a=0;a<TN;a++)if((m>>a&1)&&cnt[a]>=cap[a])x=false;if(!x)continue;auto t=other&opp[i];if(t.none())continue;for(int a=0;a<TN;a++)cnt[a]+=m>>a&1;ok|=first(cand,t,i,k-1);for(int a=0;a<TN;a++)cnt[a]-=m>>a&1;}return ok;}
// Prune each candidate type if its opposite types cannot even pack 4 independent of first clique.
bool can4(const bitset<330>&v,int i,int k){if(!k)return true;for(int j=i;j<NT;j++)if(v[j]){int m=T[j];bool ok=true;for(int a=0;a<TN;a++)if((m>>a&1)&&cnt[a]>=cap[a])ok=false;if(!ok)continue;for(int a=0;a<TN;a++)cnt[a]+=m>>a&1;bool z=can4(v,j,k-1);for(int a=0;a<TN;a++)cnt[a]-=m>>a&1;if(z)return true;}return false;}
bool reduce(){bool change=true;while(change){change=false;for(int i=0;i<NT;i++)if(active[i]){auto cand=opp[i]&active;fill(cnt,cnt+TN,0);int m=T[i];for(int a=0;a<TN;a++)cnt[a]=m>>a&1;if(!can4(cand,0,3)){active.reset(i);change=true;}}}return active.any();}
void sample(){
 samples++;bitset<330>good;for(int i=0;i<NT;i++)if(active[i]){int m=T[i],used=0;for(int j=0;j<TN;j++)if(m>>j&1)used|=1<<(j<N?c[j]:j-N);if(__builtin_popcount((unsigned)used)<4)good.set(i);}
 for(int i=0;i<NT;i++)if(good[i])opp[i]&=~good;
}
void assign(int a){if(active.none())return;if(a==N){sample();if(samples%16==0)reduce();return;}for(int p=0;p<4;p++)if(L[a]>>p&1){bool ok=true;for(int b=0;b<a;b++)if((A[a]>>b&1)&&c[b]==p)ok=false;if(ok){c[a]=p;assign(a+1);if(active.none())return;}}}
void check(int s){if(s<2||s>7)return;sP=s;prof++;
 for(int a=0;a<N;a++){L[a]=15;for(int p=0;p<4;p++)if(cols[p]>>a&1)L[a]&=~(1<<p);cap[a]=min(8,8-deg[a]-w[a]);}
 for(int p=0;p<4;p++)cap[N+p]=2-__builtin_popcount((unsigned)cols[p]);
 T.clear();for(int m=0;m<(1<<TN);m++)if(__builtin_popcount((unsigned)m)==4){bool ok=true;for(int a=0;a<TN;a++)if((m>>a&1)&&!cap[a])ok=false;if(ok)T.push_back(m);}NT=T.size();active.reset();for(int i=0;i<NT;i++)active.set(i);opp.assign(NT,active);samples=0;
 assign(0);if(!reduce())return;raw++;
 fill(cnt,cnt+TN,0);fill(found,found+14,false);first(active,active,0,3);for(int cb=8;cb<=13;cb++)if(found[cb]){fail[cb]++;if(fail[cb]<=1){cout<<"FAIL "<<cb<<" cols";for(int x:cols)cout<<" "<<x;cout<<" active "<<active.count()<<endl;}}
}
void gen(int p,int lo,int s){if(p==4){check(s);return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i];bool ok=true;for(int a=0;a<N;a++)if((m>>a&1)&&w[a]==2)ok=false;if(!ok)continue;for(int a=0;a<N;a++)w[a]+=m>>a&1;cols[p]=m;gen(p+1,i,s+__builtin_popcount((unsigned)m));for(int a=0;a<N;a++)w[a]-=m>>a&1;}}
void run(vector<int>shape){fill(A,A+N,0);int v=0;sz=0;auto e=[](int a,int b){A[a]|=1<<b;A[b]|=1<<a;};for(int c:shape){int m=abs(c);for(int j=0;j<m-1;j++)e(v+j,v+j+1);if(c>0)e(v,v+m-1);sz+=m-1+(c>0);v+=m;}if(sz<3)return;for(int a=0;a<N;a++)deg[a]=__builtin_popcount((unsigned)A[a]);prof=raw=0;fill(fail,fail+14,0);gen(0,0,0);cout<<"SHAPE";for(int c:shape)cout<<" "<<c;cout<<" edges "<<sz<<" profiles "<<prof<<" raw "<<raw<<" fail";for(int cb=8;cb<=13;cb++)cout<<" "<<fail[cb];cout<<endl;}
vector<int>sh,S;void part(int left,int j){if(!left){run(sh);return;}for(int i=j;i<(int)S.size();i++)if(abs(S[i])<=left){sh.push_back(S[i]);part(left-abs(S[i]),i);sh.pop_back();}}
int main(int argc,char**argv){for(int x=0;x<(1<<N);x++)if(__builtin_popcount((unsigned)x)<=2)opts.push_back(x);if(argc>1){vector<int>p;for(int j=1;j<argc;j++)p.push_back(atoi(argv[j]));run(p);return 0;}for(int i=1;i<=N;i++)S.push_back(-i);for(int i=3;i<=N;i++)S.push_back(i);part(N,0);}
