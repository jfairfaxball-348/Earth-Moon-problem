#include<bits/stdc++.h>
using namespace std;using U=uint64_t;
vector<int>P;U full;int pop[128];
struct G{U bad;int mask1,mask2,mask3,c,e,r,f;unsigned code;};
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
if(!bad)return;int e=type==0?0:type==1?1:type==2?2:4;int r=type==0?1:type==1?2:type==2?3:4;gs.push_back({bad,a,b,c,n,e,r,f,code});}
struct Key{U mask;uint32_t v;bool operator==(const Key&o)const{return mask==o.mask&&v==o.v;}};struct Hash{size_t operator()(const Key&k)const{return k.mask*11995408973635179863ULL+k.v;}};
unordered_set<Key,Hash>memo;vector<int>path;long long states=0,solved=0;
bool go(U left,unsigned used,int c,int e,int f,int r){if(!left)return true;if(c<2)return false;Key key={left,used|(c<<14)|(e<<18)|(f<<23)|(r<<24)};if(memo.count(key))return false;states++;
int best=-1,bn=INT_MAX;vector<int>cand;
for(int i=0;i<35;i++)if(left>>i&1){int n=0;vector<int>cur;for(int gi:by[i]){G &g=gs[gi];if(g.c<=c&&g.e<=e&&g.f<=f&&g.r<=r&&compat(used,g.code)){n++;if(n>=bn)break;cur.push_back(gi);}}
if(n==0){memo.insert(key);return false;}if(n<bn){bn=n;best=i;cand=move(cur);}}
sort(cand.begin(),cand.end(),[&](int a,int b){return __builtin_popcountll(gs[a].bad&left)*gs[b].c>__builtin_popcountll(gs[b].bad&left)*gs[a].c;});
for(int i:cand){G&g=gs[i];path.push_back(i);if(go(left&~g.bad,used+g.code,c-g.c,e-g.e,f-g.f,r-g.r))return true;path.pop_back();}
memo.insert(key);return false;}
int cols[7],w[7],n5;vector<int>opts;long long profiles[15],risky[15],failed[15],sigcount[15];struct Sig{U good;unsigned used;int f;array<U,21> q;bool operator<(const Sig&o)const{return tie(good,used,f,q)<tie(o.good,o.used,o.f,o.q);}};set<Sig> seen[15];vector<int>pairs;vector<int>qby[35];int nbase;
bool exact(const Sig&s,int cb){vector<G> add;for(int j=0;j<21;j++)if(s.q[j])add.push_back({s.q[j],pairs[j],0,0,2,0,0,0,addcode(pairs[j])});
 for(auto g:add){int i=gs.size();gs.push_back(g);for(int b=0;b<35;b++)if(g.bad>>b&1)by[b].push_back(i);}
 memo.clear();path.clear();bool ans=go(s.good,s.used,13-cb,cb+6-10,1-s.f,4);
 if(ans){cout<<"COVER cb "<<cb<<" cols";for(int c:cols)cout<<" "<<c;cout<<" witness";for(int i:path){auto g=gs[i];cout<<" ["<<g.mask1<<","<<g.mask2<<","<<g.mask3<<" c"<<g.c<<" e"<<g.e<<" r"<<g.r<<"]";}cout<<endl;}
 for(int b=0;b<35;b++)while(!by[b].empty()&&by[b].back()>=nbase)by[b].pop_back();gs.resize(nbase);return ans;}
void test(int cb,int f){if(cb<8||cb>10)return;profiles[cb]++;Sig s{};s.f=f;for(int p=0;p<7;p++)s.used|=pop[cols[p]]<<(2*p);U bad=0;
 for(int i=0;i<35;i++){int mask=P[i],m[4],id[4],n=0,wt[7]={},tot=0;bool ok=true;for(int j=0;j<7;j++)if(mask>>j&1){m[n]=cols[j];id[n++]=j;tot+=pop[cols[j]];for(int a=0;a<7;a++)if(cols[j]>>a&1)if(++wt[a]>2)ok=false;}if(!ok||tot==8)continue;s.good|=1ull<<i;
 if(m[0]!=m[1]||m[2]!=m[3])continue;if(!((tot==4&&cb==8)||(tot==6)))continue;
 int off=pop[m[0]]<2?0:2;if(pop[m[off]]!=(tot==4?0:1)||pop[m[2-off]]!=2)continue;int pair=(1<<id[off])|(1<<id[off+1]);int p=find(pairs.begin(),pairs.end(),pair)-pairs.begin();s.q[p]|=1ull<<i;bad|=1ull<<i;}
 if(!bad)return;risky[cb]++;int upper=cb<9?13:cb==9?10:cb==10?5:cb==11?1:0;
 
 if(!seen[cb].insert(s).second)return;sigcount[cb]++;if(exact(s,cb))failed[cb]++;}
void gen(int p,int lo,int sum,int f){if(sum>10||sum+2*(7-p)<8)return;if(p==7){test(sum,f);return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i],nf=f;bool ok=true;for(int a=0;a<7;a++)if(m>>a&1){if(w[a]==5)ok=false;nf+=w[a]==4;}if(!ok||nf>1)continue;for(int a=0;a<7;a++)w[a]+=m>>a&1;cols[p]=m;gen(p+1,i,sum+pop[m],nf);for(int a=0;a<7;a++)w[a]-=m>>a&1;}}
int main(){for(int a=0;a<128;a++){pop[a]=__builtin_popcount((unsigned)a);if(pop[a]==4)P.push_back(a);if(pop[a]==2)pairs.push_back(a);if(a<128&&pop[a]<=2)opts.push_back(a);}
for(int a=1;a<128;a++)if(pop[a]>=3&&pop[a]<=5)add(a,0,0,0);
for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]>=2&&pop[b]<=5){add(a,b,0,1);add(a,b,0,2);}
for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=5)for(int b=1;b<128;b++)if(pop[b]>=1&&pop[b]<=5)for(int c=b;c<128;c++)if(pop[c]>=1&&pop[c]<=5)add(a,b,c,3);
// Two K3 end blocks, four noncuts and at least one articulation, six edges.
struct End{U bad;unsigned code;int w,f;};vector<End>ends;
for(int a=1;a<128;a++)if(pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]<=5&&pop[a]+pop[b]<=12&&!(pop[a]==5&&pop[b]==5)){
 unsigned ca=addcode(a),cb=addcode(b);if(!compat(ca,cb))continue;U bad=0;for(int i=0;i<35;i++){int aa=a&~P[i],bb=b&~P[i];if(aa&&aa==bb)bad|=1ull<<i;}if(bad)ends.push_back({bad,ca+cb,pop[a]+pop[b],(pop[a]==5)+(pop[b]==5)});}
sort(ends.begin(),ends.end(),[](const End&a,const End&b){return tie(a.bad,a.code,a.w,a.f)<tie(b.bad,b.code,b.w,b.f);});ends.erase(unique(ends.begin(),ends.end(),[](const End&a,const End&b){return tie(a.bad,a.code,a.w,a.f)==tie(b.bad,b.code,b.w,b.f);}),ends.end());
for(int i=0;i<(int)ends.size();i++)for(int j=i;j<(int)ends.size();j++){auto a=ends[i],b=ends[j];if(a.w+b.w>14||a.f+b.f>1||!(a.bad&b.bad)||!compat(a.code,b.code))continue;gs.push_back({a.bad&b.bad,0,0,0,a.w+b.w,6,5,a.f+b.f,a.code+b.code});}
// Deduplicate by necessary resource bounds and cover. Prefer smaller edge cost if identical.
sort(gs.begin(),gs.end(),[](const G&a,const G&b){return tie(a.bad,a.code,a.c,a.e,a.r,a.f)<tie(b.bad,b.code,b.c,b.e,b.r,b.f);});
gs.erase(unique(gs.begin(),gs.end(),[](const G&a,const G&b){return tie(a.bad,a.code,a.c,a.e,a.r,a.f)==tie(b.bad,b.code,b.c,b.e,b.r,b.f);}),gs.end());
for(int i=0;i<(int)gs.size();i++)for(int b=0;b<35;b++)if(gs[i].bad>>b&1)by[b].push_back(i);
cout<<"groups "<<gs.size()<<endl;

nbase=gs.size();gen(0,0,0,0);for(int cb=8;cb<=10;cb++)cout<<"cb "<<cb<<" profiles "<<profiles[cb]<<" risky "<<risky[cb]<<" sig "<<sigcount[cb]<<" fail "<<failed[cb]<<endl;}

