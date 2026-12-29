#include<bits/stdc++.h>
using namespace std;using U=__uint128_t;
vector<int>P;U full;int pop[128];int bits(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));};
struct G{U bad;int mask1,mask2,mask3,c,e,r,f;unsigned code;};
vector<G>gs;vector<int> by[70];
unsigned addcode(int x){unsigned z=0;for(int a=0;a<7;a++)if(x>>a&1)z|=1u<<(2*a);return z;}
bool compat(unsigned a,unsigned b){for(int j=0;j<7;j++)if(((a>>(2*j))&3)+((b>>(2*j))&3)>2)return false;return true;}
void add(int a,int b,int c,int type){int n=pop[a]+pop[b]+pop[c],f=(pop[a]==5)+(pop[b]==5)+(pop[c]==5);if(n>14||f>1)return;unsigned code=addcode(a)+addcode(b);if(!compat(addcode(a),addcode(b))||!compat(code,addcode(c)))return;code+=addcode(c);U bad=0;
for(int i=0;i<70;i++){int p=P[i],aa=a&~p,bb=b&~p,cc=c&~p,k=pop[p];bool x=false;
if(type==0)x=(7-pop[p|a]<=0);
if(type==1)x=(aa==bb&&pop[aa]>=6-k);
if(type==2)x=(pop[aa]>=6-k&&pop[bb]>=6-k);
if(type==4)x=pop[aa]>=6-k;
if(type==5)x=aa==bb&&pop[aa]>=5-k;
if(type==3)x=(pop[aa]>=6-k&&bb==cc&&pop[bb]>=5-k);
if(x)bad|=U(1)<<i;}
if(!bad)return;int e=type==0?0:type==1?1:type==2?2:type==3?4:type==4?7:9;int r=type==0?1:type==1?2:type==2?3:type==3?4:type==4?5:6;gs.push_back({bad,a,b,c,n,e,r,f,code});}
struct Key{U mask;uint32_t v;bool operator==(const Key&o)const{return mask==o.mask&&v==o.v;}};struct Hash{size_t operator()(const Key&k)const{return (uint64_t)k.mask*11995408973635179863ULL+(uint64_t)(k.mask>>64)*37+k.v;}};
unordered_set<Key,Hash>memo;vector<int>path;long long states=0,solved=0;
bool go(U left,unsigned used,int c,int e,int f,int r,bool special=false){if(!left)return c>=max(0,r-2*e);if(c<2)return false;Key key={left,used|(c<<14)|(e<<18)|(f<<23)|(r<<24)|(special<<29)};if(memo.count(key))return false;states++;
int best=-1,bn=INT_MAX;vector<int>cand;
for(int i=0;i<70;i++)if(left>>i&1){int n=0;vector<int>cur;for(int gi:by[i]){G &g=gs[gi];if(g.c<=c&&g.e<=e&&g.f<=f&&g.r<=r&&(!special||g.e<7)&&compat(used,g.code)){n++;if(n>=bn)break;cur.push_back(gi);}}
if(n==0){memo.insert(key);return false;}if(n<bn){bn=n;best=i;cand=move(cur);}}
sort(cand.begin(),cand.end(),[&](int a,int b){return bits(gs[a].bad&left)*gs[b].c>bits(gs[b].bad&left)*gs[a].c;});
for(int i:cand){G&g=gs[i];path.push_back(i);if(go(left&~g.bad,used+g.code,c-g.c,e-g.e,f-g.f,r-g.r,special||g.e>=7))return true;path.pop_back();}
memo.insert(key);return false;}
int cols[7],w[6];vector<int>opts;long long prof[15],fails[15],sigs[15];set<tuple<U,unsigned,int>>seen[15];
void test(int s,int f){if(s<0||s>8)return;prof[s]++;U left=0;for(int i=0;i<70;i++){int p=P[i],wt[6]={};bool ok=true;for(int j=0;j<7;j++)if(p>>j&1)for(int a=0;a<6;a++)if(cols[j]>>a&1){if(++wt[a]>pop[p]-2)ok=false;}if(ok)left|=U(1)<<i;}unsigned used=0;for(int j=0;j<7;j++)used|=pop[cols[j]]<<(2*j);if(!seen[s].insert({left,used,f}).second)return;sigs[s]++;memo.clear();path.clear();states=0;if(go(left,used,14-s,s+10,1-f,10)){fails[s]++;if(fails[s]<=8){cout<<"COVER "<<s<<" cols";for(int x:cols)cout<<" "<<x;cout<<" groups";for(int i:path){auto g=gs[i];cout<<" ["<<g.mask1<<","<<g.mask2<<","<<g.mask3<<" e"<<g.e<<"]";}cout<<endl;}}}
void gen(int p,int lo,int s,int f){if(s>8||s+2*(7-p)<0)return;if(p==7){test(s,f);return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i],nf=f;bool ok=true;for(int a=0;a<6;a++)if(m>>a&1){if(w[a]==5)ok=false;nf+=w[a]==4;}if(!ok||nf>1)continue;for(int a=0;a<6;a++)w[a]+=m>>a&1;cols[p]=m;gen(p+1,i,s+pop[m],nf);for(int a=0;a<6;a++)w[a]-=m>>a&1;}}
int main(int argc,char**argv){int target=atoi(argv[1]);int L=atoi(argv[2]);int offset=atoi(argv[3]);for(int a=0;a<128;a++){pop[a]=__builtin_popcount((unsigned)a);if(pop[a]==3||pop[a]==4)P.push_back(a);}full=(U(1)<<70)-1;
for(int a=1;a<128;a++)if(pop[a]>=3&&pop[a]<=5)add(a,0,0,0);for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=3)add(a,0,0,4);for(int a=1;a<128;a++)if(pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]<=5)add(a,b,0,5);
for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]>=2&&pop[b]<=5){add(a,b,0,1);add(a,b,0,2);}
for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=5)for(int b=1;b<128;b++)if(pop[b]>=1&&pop[b]<=5)for(int c=b;c<128;c++)if(pop[c]>=1&&pop[c]<=5)add(a,b,c,3);
// Two K3 end blocks, four noncuts and at least one articulation, six edges.
struct End{U bad;unsigned code;int w,f;};vector<End>ends;
for(int a=1;a<128;a++)if(pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]<=5&&pop[a]+pop[b]<=12&&!(pop[a]==5&&pop[b]==5)){
 unsigned ca=addcode(a),cb=addcode(b);if(!compat(ca,cb))continue;U bad=0;for(int i=0;i<70;i++){int aa=a&~P[i],bb=b&~P[i];if(pop[aa]>=5-pop[P[i]]&&aa==bb)bad|=U(1)<<i;}if(bad)ends.push_back({bad,ca+cb,pop[a]+pop[b],(pop[a]==5)+(pop[b]==5)});}
sort(ends.begin(),ends.end(),[](const End&a,const End&b){return tie(a.bad,a.code,a.w,a.f)<tie(b.bad,b.code,b.w,b.f);});ends.erase(unique(ends.begin(),ends.end(),[](const End&a,const End&b){return tie(a.bad,a.code,a.w,a.f)==tie(b.bad,b.code,b.w,b.f);}),ends.end());
for(int i=0;i<(int)ends.size();i++)for(int j=i;j<(int)ends.size();j++){auto a=ends[i],b=ends[j];if(a.w+b.w>14||a.f+b.f>1||!(a.bad&b.bad)||!compat(a.code,b.code))continue;gs.push_back({a.bad&b.bad,0,0,0,a.w+b.w,6,5,a.f+b.f,a.code+b.code});}
// Deduplicate by necessary resource bounds and cover. Prefer smaller edge cost if identical.
sort(gs.begin(),gs.end(),[](const G&a,const G&b){return tie(a.bad,a.code,a.c,a.e,a.r,a.f)<tie(b.bad,b.code,b.c,b.e,b.r,b.f);});
gs.erase(unique(gs.begin(),gs.end(),[](const G&a,const G&b){return tie(a.bad,a.code,a.c,a.e,a.r,a.f)==tie(b.bad,b.code,b.c,b.e,b.r,b.f);}),gs.end());
for(int i=0;i<(int)gs.size();i++)for(int b=0;b<70;b++)if(gs[i].bad>>b&1)by[b].push_back(i);
cout<<"groups "<<gs.size()<<endl;
for(int m=0;m<64;m++)if(pop[m]<=2)opts.push_back(m);gen(0,0,0,0);for(int cb=0;cb<=8;cb++)cout<<"cb "<<cb<<" profiles "<<prof[cb]<<" sig "<<sigs[cb]<<" fail "<<fails[cb]<<endl;}