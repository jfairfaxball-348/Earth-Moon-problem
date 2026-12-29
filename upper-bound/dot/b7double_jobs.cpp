#include<bits/stdc++.h>
using namespace std;using U=uint64_t;const int N=7;int A[N],w[N],pc[128],cols[7],E,typ,cb,gcode;vector<int>opts,P3,P4;unordered_set<int>risk;unordered_set<U>profiles;unordered_map<int,bool>cache;long long ntest,njob,nnone;
bool col(int a,int*ls,int*c){if(a==N)return true;for(int z=ls[a];z;z&=z-1){int p=__builtin_ctz((unsigned)z);bool ok=true;for(int b=0;b<a;b++)if((A[a]>>b&1)&&c[b]==p)ok=false;if(ok){c[a]=p;if(col(a+1,ls,c))return true;}}return false;}
bool feasible3(int key,int*v){auto it=cache.find(key);if(it!=cache.end())return it->second;int ls[N],c[N];for(int a=0;a<N;a++){ls[a]=7;for(int p=0;p<3;p++)if(v[p]>>a&1)ls[a]&=~(1<<p);}return cache[key]=col(0,ls,c);}
void job(int F){njob++;cout<<"JOB "<<gcode<<" "<<typ<<" "<<cb<<" "<<F;for(int x:cols)cout<<" "<<x;cout<<endl;}
void test(U code){int five=0;fill(w,w+N,0);for(int j=0;j<7;j++){cols[j]=(code>>(7*j))&127;for(int a=0;a<N;a++)w[a]+=cols[j]>>a&1;}for(int a=0;a<N;a++)five+=w[a]==5;
vector<int>safe;
for(int P:P3){int v[3],k=0,key=0;for(int j=0;j<7;j++)if(P>>j&1){v[k]=cols[j];key|=v[k]<<(7*k);k++;}if(feasible3(key,v))safe.push_back(P);}
for(int P:P4){int k=0,key=0,s=0,wt[N]={};bool ok=true;for(int j=0;j<7;j++)if(P>>j&1){key|=cols[j]<<(7*k++);s+=pc[cols[j]];for(int a=0;a<N;a++)if(cols[j]>>a&1)if(++wt[a]>2)ok=false;}if(ok&&s<=7&&!risk.count(key))safe.push_back(P);}
if(safe.empty())nnone++;
if(typ==1){if(safe.empty())job(-1);return;}
// Type0 has one singleton; actual F mask weight0..5, only test necessary profiles.
// A palette protects it iff P union F != all seven.
int avail=0;for(int p=0;p<7;p++)if(pc[cols[p]]<2)avail|=1<<p;
for(int F=0;F<128;F++)if((F&avail)==F&&pc[F]<=5&&pc[F]<=13-cb&&!(five&&pc[F]==5)){ntest++;bool ok=false;for(int P:safe)if((P|F)!=127){ok=true;break;}if(!ok)job(F);}
}
array<int,4>base;int extra[3];
void gen(int p,int lo,int left,int five){if(left<0||left>2*(3-p))return;if(p==3){if(left)return;int v[7];copy(base.begin(),base.end(),v);copy(extra,extra+3,v+4);sort(v,v+7);U code=0;for(int j=0;j<7;j++)code|=U(v[j])<<(7*j);profiles.insert(code);return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i],nf=five;bool ok=true;for(int a=0;a<N;a++)if(m>>a&1){if(w[a]>=5)ok=false;nf+=w[a]==4;}if(!ok||nf>1)continue;for(int a=0;a<N;a++)w[a]+=m>>a&1;extra[p]=m;gen(p+1,i,left-pc[m],nf);for(int a=0;a<N;a++)w[a]-=m>>a&1;}}
int main(){for(int i=0;i<128;i++){pc[i]=__builtin_popcount((unsigned)i);if(pc[i]<=2)opts.push_back(i);if(pc[i]==3)P3.push_back(i);if(pc[i]==4)P4.push_back(i);}unsigned m;int count;while(cin>>m>>count){gcode=m;map<pair<int,int>,set<int>>all;for(int i=0;i<count;i++){int t,c,k;cin>>t>>c>>k;all[{t,c}].insert(k);}fill(A,A+N,0);int bit=0;E=__builtin_popcount(m);for(int a=0;a<N;a++)for(int b=a+1;b<N;b++,bit++)if(m>>bit&1){A[a]|=1<<b;A[b]|=1<<a;}cache.clear();
for(typ=0;typ<2;typ++){cb=15+typ-E;if(cb<0||cb>12)continue;risk.clear();risk.insert(all[{typ,cb}].begin(),all[{typ,cb}].end());if(risk.empty())continue;profiles.clear();ntest=njob=nnone=0;
for(int key:risk){int s=0,five=0;fill(w,w+N,0);for(int i=0;i<4;i++){base[i]=(key>>(7*i))&127;s+=pc[base[i]];for(int a=0;a<N;a++)w[a]+=base[i]>>a&1;}gen(0,0,cb-s,five);}
vector<U>v(profiles.begin(),profiles.end());sort(v.begin(),v.end());for(U code:v)test(code);cout<<"GRAPH "<<m<<" typ "<<typ<<" cb "<<cb<<" risks "<<risk.size()<<" profiles "<<profiles.size()<<" noSafe "<<nnone<<" tests "<<ntest<<" jobs "<<njob<<endl;}
}}
