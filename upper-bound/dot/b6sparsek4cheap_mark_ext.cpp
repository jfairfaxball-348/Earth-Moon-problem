#include<bits/stdc++.h>
using namespace std;using U=__uint128_t;
vector<int>P;U full;int pop[128];int bits(U x){return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64));};
struct G{U bad;int mask1,mask2,mask3,c,e,r,f;unsigned code;int type;int mask4=0;};
vector<G>gs,rawgs;vector<int> by[70],rawby[70];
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
if(!bad)return;int e=type==0?0:type==1?1:type==2?2:type==3?4:type==4?7:9;int r=type==0?1:type==1?2:type==2?3:type==3?4:type==4?5:6;gs.push_back({bad,a,b,c,n,e,r,f,code,type});}
struct Key{U mask;uint32_t v;bool operator==(const Key&o)const{return mask==o.mask&&v==o.v;}};struct Hash{size_t operator()(const Key&k)const{return (uint64_t)k.mask*11995408973635179863ULL+(uint64_t)(k.mask>>64)*37+k.v;}};
unordered_set<Key,Hash>memo;vector<int>path;long long states=0,solved=0;
bool go(U left,unsigned used,int c,int e,int f,int r,bool big=false){if(!left){if(!big){if(r<5||e<7||c<2)return false;r-=5;e-=7;c-=2;}return c>=max(0,r-2*e);}if(c<2)return false;Key key={left,used|(c<<14)|(e<<18)|(f<<23)|(r<<24)|(big<<29)};if(memo.count(key))return false;states++;
int best=-1,bn=INT_MAX;vector<int>cand;
for(int i=0;i<70;i++)if(left>>i&1){int n=0;vector<int>cur;for(int gi:by[i]){G &g=gs[gi];if(g.c<=c&&g.e<=e&&g.f<=f&&g.r<=r&&(g.e>=7?!big:(big||(r-g.r>=6&&e-g.e>=7&&c-g.c>=2)))&&compat(used,g.code)){n++;if(n>=bn)break;cur.push_back(gi);}}
if(n==0){memo.insert(key);return false;}if(n<bn){bn=n;best=i;cand=move(cur);}}
sort(cand.begin(),cand.end(),[&](int a,int b){return bits(gs[a].bad&left)*gs[b].c>bits(gs[b].bad&left)*gs[a].c;});
for(int i:cand){G&g=gs[i];path.push_back(i);if(go(left&~g.bad,used+g.code,c-g.c,e-g.e,f-g.f,r-g.r,big||g.e>=7))return true;path.pop_back();}
memo.insert(key);return false;}
int cols[7],w[6],A[6],degree[6],edges;vector<int>opts;long long prof[15],fails[15],sigs[15],enhanced[15],efail[15];map<tuple<U,unsigned,int>,bool>seen[9][9];struct Pal{bool ok=false;array<int,6>may{},same{};};unordered_map<int,Pal>cache;
void color(int a,int *ls,int *colors,Pal &out){if(a==6){out.ok=true;for(int i=0;i<6;i++){out.may[i]|=1<<colors[i];for(int j=0;j<6;j++)if(i!=j&&colors[i]==colors[j])out.same[i]|=1<<j;}return;}for(int p=ls[a];p;p&=p-1){int c=__builtin_ctz((unsigned)p);bool ok=true;for(int b=0;b<a;b++)if((A[a]>>b&1)&&colors[b]==c)ok=false;if(ok){colors[a]=c;color(a+1,ls,colors,out);}}}
Pal& feasible(int mask){int v[4],k=0,key=0;for(int j=0;j<7;j++)if(mask>>j&1){v[k]=cols[j];key|=v[k]<<(6*k);k++;}key|=k<<24;auto it=cache.find(key);if(it!=cache.end())return it->second;int ls[6];for(int a=0;a<6;a++){ls[a]=(1<<k)-1;for(int j=0;j<k;j++)if(v[j]>>a&1)ls[a]&=~(1<<j);}Pal out;int c[6];color(0,ls,c,out);return cache.emplace(key,out).first->second;}
struct MKey{U left,once;uint32_t v;bool operator==(const MKey&o)const{return left==o.left&&once==o.once&&v==o.v;}};struct MH{size_t operator()(const MKey&k)const{return (uint64_t)k.left*11995408973635179863ULL+(uint64_t)(k.left>>64)*37+(uint64_t)k.once*127+(uint64_t)(k.once>>64)*313+k.v;}};
unordered_set<MKey,MH>mmemo;vector<int>mpath;U fixrow[3][128];vector<U>marks;
bool mgo(U left,U once,unsigned used,int c,int e,int f,int r,bool big=false){if(!left){if(!big){if(r<5||e<7||c<2)return false;r-=5;e-=7;c-=2;}return c>=max(0,r-2*e);}if(c<2)return false;MKey key={left,left&once,used|(c<<14)|(e<<18)|(f<<23)|(r<<24)|(big<<29)};if(mmemo.count(key))return false;int best=-1,bn=INT_MAX;vector<int>cand;for(int i=0;i<70;i++)if(left>>i&1){vector<int>cur;int n=0;for(int gi:rawby[i]){auto &g=rawgs[gi];if(g.c<=c&&g.e<=e&&g.f<=f&&g.r<=r&&(g.e>=7?!big:(big||(r-g.r>=6&&e-g.e>=7&&c-g.c>=2)))&&compat(used,g.code)){if(++n>=bn)break;cur.push_back(gi);}}if(n==0){mmemo.insert(key);return false;}if(n<bn){bn=n;best=i;cand=move(cur);}}sort(cand.begin(),cand.end(),[&](int a,int b){auto&x=rawgs[a];auto&y=rawgs[b];return bits(x.bad&left&~(marks[a]&~once))*y.c>bits(y.bad&left&~(marks[b]&~once))*x.c;});
 for(int i:cand){auto&g=rawgs[i];U mark=marks[i]&g.bad;U nl=left&~((g.bad&~mark)|(mark&once));mpath.push_back(i);if(mgo(nl,once|mark,used+g.code,c-g.c,e-g.e,f-g.f,r-g.r,big||g.e>=7))return true;mpath.pop_back();}mmemo.insert(key);return false;}
bool enhancedTest(U left,unsigned used,int cb,int f){memset(fixrow,0,sizeof(fixrow));int elig=0,allowC=0;for(int a=0;a<6;a++)if(8-degree[a]-w[a]>=1)elig|=1<<a;for(int j=0;j<7;j++)if(pop[cols[j]]<2)allowC|=1<<j;
for(int j=0;j<70;j++)if(left>>j&1){int Pm=P[j];Pal &pal=feasible(Pm);for(int F=1;F<128;F++)if((F&allowC)==F&&pop[F]<=5){int fmask=0,k=0;for(int i=0;i<7;i++)if(Pm>>i&1){if(F>>i&1)fmask|=1<<k;k++;}int safe=0;for(int a=0;a<6;a++)if(!(pal.may[a]&fmask))safe|=1<<a;safe&=elig;int mx=0;for(int s=safe;s;s=(s-1)&safe){bool ok=true;for(int a=0;a<6;a++)if((s>>a&1)&&(s&pal.same[a]))ok=false;if(ok)mx=max(mx,pop[s]);}for(int d=0;d<3;d++){int D=7-d-pop[F];if(D>mx)fixrow[d][F]|=U(1)<<j;}}}
marks.resize(rawgs.size());for(int i=0;i<(int)rawgs.size();i++){auto &g=rawgs[i];U v=0;int t=g.type;if(t==0)v=fixrow[0][g.mask1];if(t==1||t==2)v=fixrow[1][g.mask1]|fixrow[1][g.mask2];if(t==3)v=fixrow[1][g.mask1]|fixrow[2][g.mask2]|fixrow[2][g.mask3];if(t==4)v=fixrow[1][g.mask1];if(t==5)v=fixrow[2][g.mask1]|fixrow[2][g.mask2];if(t==6)v=fixrow[2][g.mask1]|fixrow[2][g.mask2]|fixrow[2][g.mask3]|fixrow[2][g.mask4];marks[i]=v;}
mmemo.clear();mpath.clear();bool fail=mgo(left,0,used,14-cb,4+cb+edges,1-f,10);if(fail&&efail[cb]<3){cout<<"ENHANCEDFAIL "<<cb<<" cols";for(int x:cols)cout<<" "<<x;cout<<" groups";for(int i:mpath){auto g=rawgs[i];cout<<" ["<<g.mask1<<","<<g.mask2<<","<<g.mask3<<" t"<<g.type<<"]";}cout<<endl;}return fail;}
void test(int s,int f){if(s>8||s+edges<3||s+edges>15)return;prof[s]++;U left=0;for(int i=0;i<70;i++)if(feasible(P[i]).ok)left|=U(1)<<i;unsigned used=0;for(int j=0;j<7;j++)used|=pop[cols[j]]<<(2*j);auto key=make_tuple(left,used,f);auto it=seen[edges][s].find(key);bool bad;if(it==seen[edges][s].end()){sigs[s]++;memo.clear();path.clear();states=0;bad=go(left,used,14-s,s+4+edges,1-f,10);seen[edges][s][key]=bad;if(bad)fails[s]++;}else bad=it->second;if(bad){enhanced[s]++;if(enhancedTest(left,used,s,f))efail[s]++;}}
void gen(int p,int lo,int s,int f){if(s>8||s+edges>15||s+2*(7-p)+edges<3)return;if(p==7){test(s,f);return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i],nf=f;bool ok=true;for(int a=0;a<6;a++)if(m>>a&1){if(w[a]==5)ok=false;nf+=w[a]==4;}if(!ok||nf>1)continue;for(int a=0;a<6;a++)w[a]+=m>>a&1;cols[p]=m;gen(p+1,i,s+pop[m],nf);for(int a=0;a<6;a++)w[a]-=m>>a&1;}}
void run(unsigned m){fill(A,A+6,0);int bit=0,dm=0;edges=__builtin_popcount(m);for(int a=0;a<6;a++)for(int b=a+1;b<6;b++,bit++)if(m>>bit&1){A[a]|=1<<b;A[b]|=1<<a;}for(int a=0;a<6;a++){degree[a]=pop[A[a]];dm=max(dm,degree[a]);}if(dm<=2)return;cache.clear();fill(prof,prof+15,0);fill(fails,fails+15,0);fill(sigs,sigs+15,0);fill(enhanced,enhanced+15,0);fill(efail,efail+15,0);gen(0,0,0,0);cout<<"GRAPH "<<m<<" edges "<<edges<<" cache "<<cache.size()<<" profiles";for(int s=0;s<=8;s++)cout<<" "<<prof[s];cout<<" sigs";for(int s=0;s<=8;s++)cout<<" "<<sigs[s];cout<<" fail";for(int s=0;s<=8;s++)cout<<" "<<fails[s];cout<<" enhanced";for(int s=0;s<=8;s++)cout<<" "<<enhanced[s];cout<<" efail";for(int s=0;s<=8;s++)cout<<" "<<efail[s];cout<<endl;}
int main(int argc,char**argv){int target=atoi(argv[1]);int L=atoi(argv[2]);int offset=atoi(argv[3]);for(int a=0;a<128;a++){pop[a]=__builtin_popcount((unsigned)a);if(pop[a]==3||pop[a]==4)P.push_back(a);}full=(U(1)<<70)-1;
for(int a=1;a<128;a++)if(pop[a]>=3&&pop[a]<=5)add(a,0,0,0);for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=3)add(a,0,0,4);for(int a=1;a<128;a++)if(pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]<=5)add(a,b,0,5);
for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]>=2&&pop[b]<=5){add(a,b,0,1);add(a,b,0,2);}
for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=5)for(int b=1;b<128;b++)if(pop[b]>=1&&pop[b]<=5)for(int c=b;c<128;c++)if(pop[c]>=1&&pop[c]<=5)add(a,b,c,3);
struct End{U bad;unsigned code;int w,f,x,y;};vector<End>ends;
for(int a=1;a<128;a++)if(pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]<=5&&!(pop[a]==5&&pop[b]==5)){unsigned ca=addcode(a),cb=addcode(b);if(!compat(ca,cb))continue;U bad=0;for(int i=0;i<70;i++){int aa=a&~P[i],bb=b&~P[i];if(pop[aa]>=5-pop[P[i]]&&aa==bb)bad|=U(1)<<i;}if(bad)ends.push_back({bad,ca+cb,pop[a]+pop[b],(pop[a]==5)+(pop[b]==5),a,b});}
for(int i=0;i<(int)ends.size();i++)for(int j=i;j<(int)ends.size();j++){auto a=ends[i],b=ends[j];if(a.w+b.w>14||a.f+b.f>1||!(a.bad&b.bad)||!compat(a.code,b.code))continue;gs.push_back({a.bad&b.bad,a.x,a.y,b.x,a.w+b.w,6,5,a.f+b.f,a.code+b.code,6,b.y});}
rawgs=gs;for(int i=0;i<(int)rawgs.size();i++)for(int b=0;b<70;b++)if(rawgs[i].bad>>b&1)rawby[b].push_back(i);cout<<"rawgroups "<<rawgs.size()<<endl;
// Deduplicate by necessary resource bounds and cover. Prefer smaller edge cost if identical.
sort(gs.begin(),gs.end(),[](const G&a,const G&b){return tie(a.bad,a.code,a.c,a.e,a.r,a.f)<tie(b.bad,b.code,b.c,b.e,b.r,b.f);});
gs.erase(unique(gs.begin(),gs.end(),[](const G&a,const G&b){return tie(a.bad,a.code,a.c,a.e,a.r,a.f)==tie(b.bad,b.code,b.c,b.e,b.r,b.f);}),gs.end());
for(int i=0;i<(int)gs.size();i++)for(int b=0;b<70;b++)if(gs[i].bad>>b&1)by[b].push_back(i);
cout<<"groups "<<gs.size()<<endl;
for(int m=0;m<64;m++)if(pop[m]<=2)opts.push_back(m);unsigned m;while(cin>>m)run(m);}