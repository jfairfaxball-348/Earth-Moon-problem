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
if(type==4)x=pop[aa]>=2;
if(type==5)x=aa==bb&&aa!=0;
if(type==3)x=(pop[aa]>=2&&bb==cc&&bb!=0);
if(x)bad|=1ull<<i;}
if(!bad)return;int e=type==0?0:type==1?1:type==2?2:type==3?4:type==4?7:9;int r=type==0?1:type==1?2:type==2?3:type==3?4:type==4?5:6;gs.push_back({bad,a,b,c,n,e,r,f,code});}
struct Key{U mask;uint32_t v;bool operator==(const Key&o)const{return mask==o.mask&&v==o.v;}};struct Hash{size_t operator()(const Key&k)const{return k.mask*11995408973635179863ULL+k.v;}};
unordered_set<Key,Hash>memo;vector<int>path;long long states=0,solved=0;
bool go(U left,unsigned used,int c,int e,int f,int r){if(!left)return true;if(c<2)return false;Key key={left,used|(c<<14)|(e<<18)|(f<<23)|(r<<24)};if(memo.count(key))return false;states++;
int best=-1,bn=INT_MAX;vector<int>cand;
for(int i=0;i<35;i++)if(left>>i&1){int n=0;vector<int>cur;for(int gi:by[i]){G &g=gs[gi];if(g.c<=c&&g.e<=e&&g.f<=f&&g.r<=r&&compat(used,g.code)){n++;if(n>=bn)break;cur.push_back(gi);}}
if(n==0){memo.insert(key);return false;}if(n<bn){bn=n;best=i;cand=move(cur);}}
sort(cand.begin(),cand.end(),[&](int a,int b){return __builtin_popcountll(gs[a].bad&left)*gs[b].c>__builtin_popcountll(gs[b].bad&left)*gs[a].c;});
for(int i:cand){G&g=gs[i];path.push_back(i);if(go(left&~g.bad,used+g.code,c-g.c,e-g.e,f-g.f,r-g.r))return true;path.pop_back();}
memo.insert(key);return false;}
int main(int argc,char**argv){int target=atoi(argv[1]);int L=atoi(argv[2]);int offset=atoi(argv[3]);for(int a=0;a<128;a++){pop[a]=__builtin_popcount((unsigned)a);if(pop[a]==4)P.push_back(a);}full=(1ull<<35)-1;
for(int a=1;a<128;a++)if(pop[a]>=3&&pop[a]<=5)add(a,0,0,0);for(int a=1;a<128;a++)if(pop[a]>=2&&pop[a]<=3)add(a,0,0,4);for(int a=1;a<128;a++)if(pop[a]<=5)for(int b=a;b<128;b++)if(pop[b]<=5)add(a,b,0,5);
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
for(int s=2;s<=8;s++){int cases=0,fails=0;for(int a=0;a<=5;a++)if(a==0||a>=3)for(int b=0;b<=a;b++)if(b==0||b>=3)if(a+b<=s&&!(a==5&&b==5))for(int t=0;t<=min(a,b);t++)if(a+b-t<=7){
 int x=(1<<a)-1,y=((1<<t)-1)|(((1<<(b-t))-1)<<a);unsigned used=addcode(x)+addcode(y);U left=0;for(int i=0;i<35;i++)if(pop[P[i]&x]<=2&&pop[P[i]&y]<=2)left|=1ull<<i;
 cases++;memo.clear();path.clear();states=0;
 if(go(left,used,target-s,s+offset,1-(a==5)-(b==5),L)){fails++;cout<<"FAIL cB "<<s<<" heavy "<<a<<" "<<b<<" "<<t<<" groups";for(int i:path){auto g=gs[i];cout<<" ["<<g.mask1<<","<<g.mask2<<","<<g.mask3<<" e"<<g.e<<"]";}cout<<endl;}
 solved+=states;
 }cout<<"cB "<<s<<" cases "<<cases<<" fail "<<fails<<" cumulative states "<<solved<<endl;}
}
