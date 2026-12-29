#include<bits/stdc++.h>
using namespace std;using U=uint64_t;const int N=7;int cols[7],w[7],A[7],deg[7],sz,skip[7],target;vector<pair<int,int>>comp;vector<int>opts,P;int pc[128];
struct Table{bool good;array<int,7>may;};unordered_map<uint32_t,Table>cache;
int L[7],fix[7];
bool search(int *c){int a=-1,best=5,m=0;for(int x=0;x<N;x++)if(c[x]<0){int z=L[x];for(int y=0;y<N;y++)if((A[x]>>y&1)&&c[y]>=0)z&=~(1<<c[y]);int k=__builtin_popcount((unsigned)z);if(k<best){a=x;best=k;m=z;}}if(a<0)return true;for(int z=m;z;z&=z-1){c[a]=__builtin_ctz((unsigned)z);if(search(c)){c[a]=-1;return true;}c[a]=-1;}return false;}
bool feasible(){int c[N];copy(fix,fix+N,c);for(int a=0;a<N;a++)if(c[a]>=0){if(!(L[a]>>c[a]&1))return false;for(int b=a+1;b<N;b++)if((A[a]>>b&1)&&c[b]==c[a])return false;}return search(c);}
Table compute(array<int,4>v){Table t{};t.good=true;int ss=0;for(int x:v)ss+=__builtin_popcount((unsigned)x);if(ss>=8){t.good=false;return t;}for(int a=0;a<N;a++){L[a]=15;for(int j=0;j<4;j++)if(v[j]>>a&1)L[a]&=~(1<<j);if(pc[L[a]]<2){t.good=false;return t;}}int c[N];function<void(int)>rec=[&](int a){if(a<0){for(int x=0;x<N;x++)t.may[x]|=1<<c[x];return;}for(int r=0;r<4;r++)if(L[a]>>r&1){bool ok=true;for(int b=a+1;b<N;b++)if((A[a]>>b&1)&&c[b]==r)ok=false;if(ok){c[a]=r;rec(a-1);}}};rec(N-1);return t;}
struct G{array<int,7>use;int c,e,n,f;U bad;};vector<G>Gs;vector<int>by[35];
void addG(vector<int>v,int type,int e,int n){
 G g{};g.e=e;g.n=n;for(int m:v){g.c+=pc[m];g.f+=pc[m]==5;for(int p=0;p<7;p++)g.use[p]+=m>>p&1;}
 if(g.c>10||g.f>1||*max_element(g.use.begin(),g.use.end())>2)return;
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
 for(int F=0;F<128;F++)if((F&avail)==F&&(pc[F]==4||pc[F]==5)&&pc[F]<=13-target&&!(n5&&pc[F]==5)){
 int weight=pc[F],c_rem=13-target-weight,e_rem=target-3+sz-11; // after K4+K2 end
 if(e_rem<0)continue;int f=1-n5-(weight==5);
 U may[7]={},slack=0;for(int a=0;a<N;a++)for(int p=0;p<7;p++)if(F>>p&1)may[a]|=rowmay[a][p];for(int i=0;i<35;i++)if((good>>i&1)&&pc[P[i]&F]>=weight-1)slack|=1ull<<i;
 auto rr=rem;for(int p=0;p<7;p++)rr[p]-=F>>p&1;
 for(int a=0;a<N;a++)for(int b=a;b<N;b++)if((weight==4)==(a<b)){
 U repair=slack|may[a]|may[b];tests++;int n=__builtin_popcountll(repair);minRepair=min(minRepair,n);
 int upper=c_rem<3?0:c_rem==3?1:c_rem==4?(e_rem?5:4):c_rem==5?(f?10:5):c_rem==6?13:22;
 if(n>upper)continue;needcover++;if(cover(repair,rr,c_rem,e_rem,3,f)){failed++;if(failed<=4){cout<<"FAIL cols";for(int x:cols)cout<<" "<<x;cout<<" leaf "<<F<<" B "<<a<<","<<b<<" repair "<<n<<endl;}}}
 }
}
void row(int a,int s,int f){if(s>target)return;if(a==N){if(s==target)test();return;}int old[7];copy(cols,cols+7,old);for(int m=0;m<128;m++){int z=pc[m];if(z>5||s+z>target||(z==5&&f))continue;bool ok=true;for(int p=0;p<7;p++)if(m>>p&1){if(pc[old[p]]==2)ok=false;if(p<6&&old[p]==old[p+1]&&!(m>>(p+1)&1))ok=false;}if(!ok)continue;for(int p=0;p<7;p++)cols[p]=old[p]|(((m>>p)&1)<<a);sort(cols,cols+7);int cap=0;for(int p=0;p<7;p++)cap+=min(N-a-1,2-pc[cols[p]]);if(s+z+cap<target)continue;w[a]=z;row(a+1,s+z,f+(z==5));}copy(old,old+7,cols);}
void run(unsigned mask,int s){cache.clear();comp.clear();fill(A,A+N,0);int bit=0;sz=__builtin_popcount(mask);for(int a=0;a<N;a++)for(int b=a+1;b<N;b++,bit++)if(mask>>bit&1){A[a]|=1<<b;A[b]|=1<<a;}for(int a=0;a<N;a++)deg[a]=__builtin_popcount((unsigned)A[a]);if(*max_element(deg,deg+N)<=2||s+sz<14||s+sz>19||s>7)return;target=s;profiles=tests=needcover=failed=0;minRepair=999;fill(cols,cols+7,0);row(0,0,0);cout<<"GRAPH "<<mask<<" edges "<<sz<<" cb "<<s<<" profiles "<<profiles<<" tests "<<tests<<" minRepair "<<minRepair<<" cover "<<needcover<<" fail "<<failed<<" cached "<<cache.size()<<endl;}
int main(int argc,char**argv){for(int x=0;x<128;x++){pc[x]=__builtin_popcount((unsigned)x);if(x<128&&pc[x]<=2)opts.push_back(x);if(pc[x]==4)P.push_back(x);}vector<int>one,two,three;for(int i=1;i<128;i++)if(pc[i]<=5){one.push_back(i);if(pc[i]>=2)two.push_back(i);if(pc[i]>=3)three.push_back(i);}
 for(int x:three)addG({x},0,0,1);for(int x:two)for(int y:two)if(x<=y){addG({x,y},1,1,2);addG({x,y},2,2,3);}for(int x:two)for(int y:one)for(int z:one)if(y<=z)addG({x,y,z},3,4,4);
 for(int i=0;i<(int)Gs.size();i++)for(int j=0;j<35;j++)if(Gs[i].bad>>j&1)by[j].push_back(i);
 unsigned code;int cb;while(cin>>code>>cb)run(code,cb);}

