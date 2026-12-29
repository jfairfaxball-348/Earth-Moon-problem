#include<bits/stdc++.h>
using namespace std;using U=uint64_t;const int N=7;int A[N],w[N],pc[128],cols[7],E,typ,cb,gcode;vector<int>opts,P3,P4;unordered_set<int>risk;unordered_set<U>profiles;unordered_map<int,bool>cache;long long ntest,njob,nnone;
vector<vector<int>>parts;vector<int>part;
void partition(int a){if(a==N){if(part.size()<=3)parts.push_back(part);return;}for(int i=0;i<(int)part.size();i++)if(!(part[i]&A[a])){part[i]|=1<<a;partition(a+1);part[i]^=1<<a;}part.push_back(1<<a);partition(a+1);part.pop_back();}
bool feasible3(int key,int*v){auto it=cache.find(key);if(it!=cache.end())return it->second;for(auto &q:parts){int ls[3],k=0;for(int m:q){ls[k]=7;for(int j=0;j<3;j++)if(v[j]&m)ls[k]&=~(1<<j);k++;}bool ok=true;for(int z=1;z<(1<<k);z++){int u=0;for(int i=0;i<k;i++)if(z>>i&1)u|=ls[i];if(pc[u]<pc[z])ok=false;}if(ok)return cache[key]=true;}return cache[key]=false;}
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
void genrow(int a,int left,int five){if(left<0)return;if(a==N){if(left)return;int v[7];copy(base.begin(),base.end(),v);copy(extra,extra+3,v+4);sort(v,v+7);U code=0;for(int j=0;j<7;j++)code|=U(v[j])<<(7*j);profiles.insert(code);return;}int old[3];copy(extra,extra+3,old);for(int m=0;m<8;m++){int z=pc[m],W=w[a]+z;if(z>left||W>5||(W==5&&five))continue;bool ok=true;for(int j=0;j<3;j++)if(m>>j&1){if(pc[old[j]]==2)ok=false;if(j<2&&old[j]==old[j+1]&&!(m>>(j+1)&1))ok=false;}if(!ok)continue;for(int j=0;j<3;j++)extra[j]=old[j]|(((m>>j)&1)<<a);sort(extra,extra+3);int cap=0;for(int j=0;j<3;j++)cap+=min(N-1-a,2-pc[extra[j]]);if(left-z>cap)continue;genrow(a+1,left-z,five+(W==5));}copy(old,old+3,extra);}
int main(){for(int i=0;i<128;i++){pc[i]=__builtin_popcount((unsigned)i);if(pc[i]<=2)opts.push_back(i);if(pc[i]==3)P3.push_back(i);if(pc[i]==4)P4.push_back(i);}unsigned m;int count;while(cin>>m>>count){gcode=m;map<pair<int,int>,set<int>>all;for(int i=0;i<count;i++){int t,c,k;cin>>t>>c>>k;all[{t,c}].insert(k);}fill(A,A+N,0);int bit=0;E=__builtin_popcount(m);for(int a=0;a<N;a++)for(int b=a+1;b<N;b++,bit++)if(m>>bit&1){A[a]|=1<<b;A[b]|=1<<a;}cache.clear();parts.clear();part.clear();partition(0);
for(typ=0;typ<2;typ++){cb=15+typ-E;if(cb<0||cb>12)continue;risk.clear();risk.insert(all[{typ,cb}].begin(),all[{typ,cb}].end());if(risk.empty())continue;profiles.clear();ntest=njob=nnone=0;
for(int key:risk){int s=0,five=0;fill(w,w+N,0);for(int i=0;i<4;i++){base[i]=(key>>(7*i))&127;s+=pc[base[i]];for(int a=0;a<N;a++)w[a]+=base[i]>>a&1;}fill(extra,extra+3,0);genrow(0,cb-s,five);}
vector<U>v(profiles.begin(),profiles.end());sort(v.begin(),v.end());for(U code:v)test(code);cout<<"GRAPH "<<m<<" typ "<<typ<<" cb "<<cb<<" risks "<<risk.size()<<" profiles "<<profiles.size()<<" noSafe "<<nnone<<" tests "<<ntest<<" jobs "<<njob<<endl;}
}}
