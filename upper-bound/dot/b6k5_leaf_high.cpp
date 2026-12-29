#include<bits/stdc++.h>
using namespace std;using U=uint64_t;const int N=6;int cols[7],w[7],A[7],deg[7],sz,skip[7],target;vector<pair<int,int>>comp;vector<int>opts,P;int pc[128];
struct Table{bool good;array<int,7>may;};unordered_map<uint32_t,Table>cache;
int L[7],fix[7];
bool feasible(){for(auto [start,c]:comp){int m=abs(c),end=start+m-1;int F=L[start];if(fix[start]>=0)F&=1<<fix[start];bool ok=false;
 for(int p=0;p<4;p++)if(F>>p&1){int poss=1<<p;for(int x=start+1;x<=end&&poss;x++){int q=L[x];if(fix[x]>=0)q&=1<<fix[x];if(__builtin_popcount((unsigned)poss)==1)q&=~poss;poss=q;}if(c>0)poss&=~(1<<p);if(poss){ok=true;break;}}if(!ok)return false;}return true;}
Table compute(array<int,4>v){Table t{};t.good=true;for(int a=0;a<N;a++){L[a]=15;for(int j=0;j<4;j++)if(v[j]>>a&1)L[a]&=~(1<<j);if(pc[L[a]]<2){t.good=false;return t;}}
 fill(fix,fix+N,-1);for(int a=0;a<N;a++)for(int p=0;p<4;p++)if(L[a]>>p&1){fix[a]=p;if(feasible())t.may[a]|=1<<p;fix[a]=-1;}return t;}
struct G{array<int,7>use;int c,e,n,f;U bad;};vector<G>Gs;vector<int>by[35];
void addG(vector<int>v,int type,int e,int n){
 G g{};g.e=e;g.n=n;for(int m:v){g.c+=pc[m];g.f+=pc[m]==5;for(int p=0;p<7;p++)g.use[p]+=m>>p&1;}
 if(g.c>9||g.f>1||*max_element(g.use.begin(),g.use.end())>2)return;
 for(int i=0;i<35;i++){int p=P[i],a=v[0]&~p,b=v.size()>1?v[1]&~p:0,c=v.size()>2?v[2]&~p:0;bool fail=false;
 if(type==0)fail=pc[p|v[0]]==7;if(type==1)fail=pc[a]>=2&&a==b;if(type==2)fail=pc[a]>=2&&pc[b]>=2;if(type==3)fail=pc[a]>=2&&b&&b==c;
 if(fail)g.bad|=1ull<<i;}
 if(g.bad)Gs.push_back(g);}
bool cover(U left,array<int,7>rem,int c,int e,int n,int f){if(!left)return true;if(c<3)return false;
 int p=__builtin_ctzll(left);for(int i:by[p]){auto &g=Gs[i];if(g.c>c||g.e>e||g.n>n||g.f>f)continue;bool ok=true;for(int j=0;j<7;j++)if(g.use[j]>rem[j])ok=false;if(!ok)continue;auto rr=rem;for(int j=0;j<7;j++)rr[j]-=g.use[j];if(cover(left&~g.bad,rr,c-g.c,e-g.e,n-g.n,f-g.f))return true;}return false;}
long long profiles,tests,needcover,failed;int minRepair;
void test(){
 int n5=0;for(int a=0;a<N;a++)n5+=w[a]==5;if(n5>1)return;profiles++;
 U rowmay[7][7]={},good=0;for(int i=0;i<35;i++){int m=P[i];array<int,4>v;int j=0;array<int,4>original;for(int p=0;p<7;p++)if(m>>p&1){v[j]=cols[p];original[j++]=p;} // cols sorted, v sorted.
 uint32_t key=v[0]|(v[1]<<7)|(v[2]<<14)|(v[3]<<21);auto it=cache.find(key);if(it==cache.end())it=cache.emplace(key,compute(v)).first;auto&t=it->second;if(!t.good)continue;good|=1ull<<i;for(int a=0;a<N;a++)for(int q=0;q<4;q++)if(t.may[a]>>q&1)rowmay[a][original[q]]|=1ull<<i;}
 array<int,7>rem;int avail=0;for(int p=0;p<7;p++){rem[p]=2-__builtin_popcount((unsigned)cols[p]);if(rem[p])avail|=1<<p;}
 for(int F=0;F<128;F++)if((F&avail)==F&&(pc[F]==4||pc[F]==5)&&pc[F]<=14-target&&!(n5&&pc[F]==5)){
 int weight=pc[F],c_rem=14-target-weight,e_rem=target+4+sz-11; // after K4+K2 end
 if(e_rem<0)continue;int f=1-n5-(weight==5);
 U may[7]={},slack=0;for(int a=0;a<N;a++)for(int p=0;p<7;p++)if(F>>p&1)may[a]|=rowmay[a][p];for(int i=0;i<35;i++)if((good>>i&1)&&pc[P[i]&F]>=weight-1)slack|=1ull<<i;
 auto rr=rem;for(int p=0;p<7;p++)rr[p]-=F>>p&1;
 for(int a=0;a<N;a++)for(int b=a;b<N;b++)if((weight==4)==(a<b)){
 U repair=slack|may[a]|may[b];tests++;int n=__builtin_popcountll(repair);minRepair=min(minRepair,n);
 int upper=c_rem<3?0:c_rem==3?1:c_rem==4?(e_rem?5:4):c_rem==5?(f?10:5):c_rem==6?13:35;
 if(n>upper)continue;needcover++;if(cover(repair,rr,c_rem,e_rem,4,f)){failed++;if(failed<=4){cout<<"FAIL cols";for(int x:cols)cout<<" "<<x;cout<<" leaf "<<F<<" B "<<a<<","<<b<<" repair "<<n<<endl;}}}
 }
}
void gen(int p,int lo,int sum){if(sum>target||sum+2*(7-p)<target)return;if(p==7){if(sum==target)test();return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i];bool ok=true;for(int a=0;a<N;a++)if((m>>a&1)&&w[a]==5)ok=false;if(!ok)continue;for(int a=0;a<N;a++)w[a]+=m>>a&1;cols[p]=m;gen(p+1,i,sum+__builtin_popcount((unsigned)m));for(int a=0;a<N;a++)w[a]-=m>>a&1;}}
void run(vector<int>shape,int s){comp.clear();fill(A,A+N,0);int v=0;sz=0;auto e=[](int a,int b){A[a]|=1<<b;A[b]|=1<<a;};for(int c:shape){int m=abs(c);comp.emplace_back(v,c);for(int j=0;j<m-1;j++)e(v+j,v+j+1);if(c>0)e(v,v+m-1);sz+=m-1+(c>0);v+=m;}if(s+sz<7)return;
 for(int a=0;a<N;a++)deg[a]=__builtin_popcount((unsigned)A[a]);target=s;profiles=tests=needcover=failed=0;minRepair=999;gen(0,0,0);
 cout<<"SHAPE";for(int c:shape)cout<<" "<<c;cout<<" cb "<<s<<" profiles "<<profiles<<" tests "<<tests<<" minRepair "<<minRepair<<" cover "<<needcover<<" fail "<<failed<<" cached "<<cache.size()<<endl;}
vector<int>sh,S;
void part(int left,int i,int target){if(!left){cache.clear();run(sh,target);return;}for(int j=i;j<(int)S.size();j++)if(abs(S[j])<=left){sh.push_back(S[j]);part(left-abs(S[j]),j,target);sh.pop_back();}}
int main(int argc,char**argv){for(int x=0;x<128;x++){pc[x]=__builtin_popcount((unsigned)x);if(x<64&&pc[x]<=2)opts.push_back(x);if(pc[x]==4)P.push_back(x);}vector<int>one,two,three;for(int i=1;i<128;i++)if(pc[i]<=5){one.push_back(i);if(pc[i]>=2)two.push_back(i);if(pc[i]>=3)three.push_back(i);}
 for(int x:three)addG({x},0,0,1);for(int x:two)for(int y:two)if(x<=y){addG({x,y},1,1,2);addG({x,y},2,2,3);}for(int x:two)for(int y:one)for(int z:one)if(y<=z)addG({x,y,z},3,4,4);
 for(int i=0;i<(int)Gs.size();i++)for(int j=0;j<35;j++)if(Gs[i].bad>>j&1)by[j].push_back(i);
 for(int i=1;i<=N;i++)S.push_back(-i);for(int i=3;i<=N;i++)S.push_back(i);part(N,0,atoi(argv[1]));}
