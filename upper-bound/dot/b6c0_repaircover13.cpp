#include<bits/stdc++.h>
using namespace std;using U=uint64_t;
vector<int>P;U full;int pop[128];
struct G{U bad;int mask1,mask2,mask3,c,e,r,f;unsigned code;bool fix;};
vector<G>gs;vector<int> by[35];
unsigned addcode(int x){unsigned z=0;for(int a=0;a<7;a++)if(x>>a&1)z|=1u<<(2*a);return z;}
bool compat(unsigned a,unsigned b){for(int j=0;j<7;j++)if(((a>>(2*j))&3)+((b>>(2*j))&3)>2)return false;return true;}
void add(int a,int b,int c,int type){int n=pop[a]+pop[b]+pop[c],f=(pop[a]==5)+(pop[b]==5)+(pop[c]==5);if(n>14||f>1)return;unsigned code=addcode(a)+addcode(b);if(!compat(addcode(a),addcode(b))||!compat(code,addcode(c)))return;code+=addcode(c);U bad=0;
for(int i=0;i<35;i++){int p=P[i],aa=a&~p,bb=b&~p,cc=c&~p;bool x=false;
if(type==0)x=(7-pop[p|a]<=0);
if(type==1)x=(aa==bb&&pop[aa]>=2);
if(type==2)x=(pop[aa]>=2&&pop[bb]>=2);
if(type==3)x=(pop[aa]>=2&&bb==cc&&bb!=0);
if(x)bad|=1ull<<i;}
if(!bad)return;int e=type==0?0:type==1?1:type==2?2:4;int r=type==0?1:type==1?2:type==2?3:4;bool fix=(type==0?pop[a]>=4:type==1||type==2?max(pop[a],pop[b])>=4:type==3?(pop[a]>=4||pop[b]==4||pop[c]==4):false);gs.push_back({bad,a,b,c,n,e,r,f,code,fix});}
struct Key{U left,once;uint32_t v;bool operator==(const Key&o)const{return left==o.left&&once==o.once&&v==o.v;}};struct Hash{size_t operator()(const Key&k)const{return k.left*11995408973635179863ULL+k.once*36969+k.v;}};
unordered_set<Key,Hash>memo;vector<int>path;long long states=0;bool go(U left,U once,unsigned used,int c,int e,int f,int r){if(!left)return true;if(c<3)return false;Key key={left,once&left,used|(c<<14)|(e<<18)|(f<<23)|(r<<24)};if(memo.count(key))return false;states++;
int best=-1,bn=INT_MAX;vector<int>cand;for(int i=0;i<35;i++)if(left>>i&1){vector<int>cur;int n=0;for(int gi:by[i]){G&g=gs[gi];if(g.c<=c&&g.e<=e&&g.f<=f&&g.r<=r&&compat(used,g.code)){if(++n>=bn)break;cur.push_back(gi);}}if(n==0){memo.insert(key);return false;}if(n<bn){bn=n;best=i;cand=move(cur);}}
sort(cand.begin(),cand.end(),[&](int a,int b){auto &x=gs[a],&y=gs[b];return __builtin_popcountll(x.bad&left)*(x.fix?1:2)*y.c>__builtin_popcountll(y.bad&left)*(y.fix?1:2)*x.c;});
for(int i:cand){auto&g=gs[i];U nl=left&~(g.fix?(once&g.bad):g.bad),no=once|g.bad;path.push_back(i);if(go(nl,no,used+g.code,c-g.c,e-g.e,f-g.f,r-g.r))return true;path.pop_back();}memo.insert(key);return false;}
int main(){for(int a=0;a<128;a++){pop[a]=__builtin_popcount((unsigned)a);if(pop[a]==4)P.push_back(a);}full=(1ull<<35)-1;
for(int a=1;a<128;a++)if(pop[a]>=3&&pop[a]<=5)add(a,0,0,0);
for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]>=2&&pop[b]<=5){add(a,b,0,1);add(a,b,0,2);}
for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=5)for(int b=1;b<128;b++)if(pop[b]>=1&&pop[b]<=5)for(int c=b;c<128;c++)if(pop[c]>=1&&pop[c]<=5)add(a,b,c,3);
// Two K3 end blocks, four noncuts and at least one articulation, six edges.
struct End{U bad;unsigned code;int w,f;bool fix;};vector<End>ends;
for(int a=1;a<128;a++)if(pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]<=5&&pop[a]+pop[b]<=12&&!(pop[a]==5&&pop[b]==5)){
 unsigned ca=addcode(a),cb=addcode(b);if(!compat(ca,cb))continue;U bad=0;for(int i=0;i<35;i++){int aa=a&~P[i],bb=b&~P[i];if(aa&&aa==bb)bad|=1ull<<i;}if(bad)ends.push_back({bad,ca+cb,pop[a]+pop[b],(pop[a]==5)+(pop[b]==5),pop[a]==4||pop[b]==4});}
sort(ends.begin(),ends.end(),[](const End&a,const End&b){return tie(a.bad,a.code,a.w,a.f,a.fix)<tie(b.bad,b.code,b.w,b.f,b.fix);});ends.erase(unique(ends.begin(),ends.end(),[](const End&a,const End&b){return tie(a.bad,a.code,a.w,a.f,a.fix)==tie(b.bad,b.code,b.w,b.f,b.fix);}),ends.end());
for(int i=0;i<(int)ends.size();i++)for(int j=i;j<(int)ends.size();j++){auto a=ends[i],b=ends[j];if(a.w+b.w>14||a.f+b.f>1||!(a.bad&b.bad)||!compat(a.code,b.code))continue;gs.push_back({a.bad&b.bad,0,0,0,a.w+b.w,6,5,a.f+b.f,a.code+b.code,a.fix||b.fix});}
// Deduplicate by necessary resource bounds and cover. Prefer smaller edge cost if identical.
sort(gs.begin(),gs.end(),[](const G&a,const G&b){return tie(a.bad,a.code,a.c,a.e,a.r,a.f,a.fix)<tie(b.bad,b.code,b.c,b.e,b.r,b.f,b.fix);});
gs.erase(unique(gs.begin(),gs.end(),[](const G&a,const G&b){return tie(a.bad,a.code,a.c,a.e,a.r,a.f,a.fix)==tie(b.bad,b.code,b.c,b.e,b.r,b.f,b.fix);}),gs.end());
for(int i=0;i<(int)gs.size();i++)for(int b=0;b<35;b++)if(gs[i].bad>>b&1)by[b].push_back(i);
cout<<"groups "<<gs.size()<<endl;

if(go(full,0,0,14,13,1,10)){cout<<"FAIL";for(int i:path){auto g=gs[i];cout<<" ["<<g.mask1<<","<<g.mask2<<","<<g.mask3<<" e"<<g.e<<" fix"<<g.fix<<"]";}cout<<endl;}else cout<<"ZERO states "<<states<<endl;}