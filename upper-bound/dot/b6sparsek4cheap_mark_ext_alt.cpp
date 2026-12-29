#include<bits/stdc++.h>
using namespace std;using U=__uint128_t;vector<int> R;int pc[128];struct G{array<int,7>uses;int w,e,rows,five;U bad;vector<int>m;int type;};vector<G>Glist,raw;vector<int>by[70],rby[70];U FULL=(U(1)<<70)-1;
void make(vector<int>mask,int type,int edges){
 array<int,7>u{};int w=0,five=0;for(int m:mask){w+=pc[m];five+=pc[m]==5;for(int j=0;j<7;j++)if(m>>j&1)u[j]++;}
 if(w>14||five>1||*max_element(u.begin(),u.end())>2)return;
 U bad=0;for(int j=0;j<70;j++){int r=R[j],k=pc[r];bool x=false;
 if(type==0)x=(r&mask[0])==r;
 if(type==1)x=pc[r&mask[0]]>=k-1&&(r&mask[0])==(r&mask[1]);
 if(type==2)x=pc[r&mask[0]]>=k-1&&pc[r&mask[1]]>=k-1;
 if(type==4)x=pc[r&mask[0]]>=k-2&&((r&mask[0])==(r&mask[1]))&&pc[r&mask[2]]>=k-2&&((r&mask[2])==(r&mask[3]));
 if(type==5)x=pc[r&mask[0]]>=k-1;
 if(type==6)x=pc[r&mask[0]]>=k-2&&((r&mask[0])==(r&mask[1]));
 if(type==3)x=pc[r&mask[0]]>=k-1&&pc[r&mask[1]]>=k-2&&(r&mask[1])==(r&mask[2]);
 if(x)bad|=U(1)<<j;}
 if(bad)Glist.push_back({u,w,edges,(type==0?1:type==1?2:type==2?3:type==3?4:type==5?5:type==6?6:5),five,bad,mask,type});
}
bool matches(const G&g,const array<int,7>&r,int w,int e,int n,int f){if(g.w>w||g.e>e||g.rows>n||g.five>f)return false;for(int j=0;j<7;j++)if(g.uses[j]>r[j])return false;return true;}
map<tuple<U,array<int,7>,int,int,int,int,bool>,bool>cache;bool room(const G&g,int w,int e,int n,bool big){return g.e>=7?!big:(big||(w-g.w>=2&&e-g.e>=7&&n-g.rows>=6));}
bool cover(U bad,array<int,7>rem,int w,int e,int n,int f,bool big=false){if(bad==FULL){if(!big){if(w<2||e<11||n<6)return false;w-=2;e-=11;n-=6;}return w>=max(0,n-2*e);}if(w<2)return false;auto key=make_tuple(bad,rem,w,e,n,f,big);auto it=cache.find(key);if(it!=cache.end())return it->second;int b=-1;vector<int>list;
for(int j=0;j<70;j++)if(!(bad>>j&1)){vector<int>cand;for(int i:by[j])if(room(Glist[i],w,e,n,big)&&matches(Glist[i],rem,w,e,n,f))cand.push_back(i);if(cand.empty()){cache[key]=false;return false;}if(b<0||cand.size()<list.size()){b=j;list=move(cand);}}
for(int i:list){auto&g=Glist[i];auto rr=rem;for(int j=0;j<7;j++)rr[j]-=g.uses[j];if(cover(bad|g.bad,rr,w-g.w,e-g.e,n-g.rows,f-g.five,big||g.e>=7)){cache[key]=true;return true;}}cache[key]=false;return false;}
int cols[7],wt[6],A[6],degree[6],edges;long long prof[15],sigs[15],fails[15],enhanced[15],efail[15];map<tuple<U,array<int,7>,int>,bool>seen[9][9];struct Pal{bool ok=false;array<int,6>may{},same{};};unordered_map<int,Pal>palcache;vector<vector<int>>parts;vector<int>part;
void partition(int a){if(a==6){if(part.size()<=4)parts.push_back(part);return;}for(int i=0;i<(int)part.size();i++)if(!(part[i]&A[a])){part[i]|=1<<a;partition(a+1);part[i]^=1<<a;}part.push_back(1<<a);partition(a+1);part.pop_back();}
bool hall(int *ls,int k){int u[16]={};for(int s=1;s<(1<<k);s++){int a=__builtin_ctz((unsigned)s);u[s]=u[s^(1<<a)]|ls[a];if(pc[u[s]]<pc[s])return false;}return true;}
Pal& feasible(int p){int v[4],k=0,key=0;for(int j=0;j<7;j++)if(p>>j&1){v[k]=cols[j];key|=v[k]<<(6*k);k++;}key|=k<<24;auto it=palcache.find(key);if(it!=palcache.end())return it->second;Pal out;int L[6];for(int a=0;a<6;a++){L[a]=(1<<k)-1;for(int j=0;j<k;j++)if(v[j]>>a&1)L[a]&=~(1<<j);}for(auto &v:parts)if((int)v.size()<=k){int ls[4],j=0;for(int s:v){ls[j]=(1<<k)-1;for(int a=0;a<6;a++)if(s>>a&1)ls[j]&=L[a];j++;}if(!hall(ls,j))continue;out.ok=true;for(int h=0;h<j;h++){int old=ls[h],may=0;for(int z=old;z;z&=z-1){ls[h]=z&-z;if(hall(ls,j))may|=ls[h];}ls[h]=old;for(int a=0;a<6;a++)if(v[h]>>a&1){out.may[a]|=may;out.same[a]|=v[h]^(1<<a);}}}return palcache.emplace(key,out).first->second;}
map<tuple<U,U,array<int,7>,int,int,int,int,bool>,bool>mc;U fixrow[3][128];vector<U>marks;bool mcover(U bad,U once,array<int,7>rem,int w,int e,int n,int f,bool big=false){if(bad==FULL){if(!big){if(w<2||e<11||n<6)return false;w-=2;e-=11;n-=6;}return w>=max(0,n-2*e);}if(w<2)return false;auto key=make_tuple(bad,once&~bad,rem,w,e,n,f,big);auto it=mc.find(key);if(it!=mc.end())return it->second;int b=-1;vector<int>list;
for(int j=0;j<70;j++)if(!(bad>>j&1)){vector<int>cand;for(int i:rby[j])if(room(raw[i],w,e,n,big)&&matches(raw[i],rem,w,e,n,f))cand.push_back(i);if(cand.empty()){mc[key]=false;return false;}if(b<0||cand.size()<list.size()){b=j;list=move(cand);}}
for(int i:list){auto&g=raw[i];auto rr=rem;for(int j=0;j<7;j++)rr[j]-=g.uses[j];U mark=marks[i]&g.bad;U next=bad|(g.bad&~mark)|(mark&once);if(mcover(next,once|mark,rr,w-g.w,e-g.e,n-g.rows,f-g.five,big||g.e>=7)){mc[key]=true;return true;}}mc[key]=false;return false;}
bool improve(U bad,array<int,7>rem,int s,int f){memset(fixrow,0,sizeof(fixrow));int elig=0,allowC=0;for(int a=0;a<6;a++)if(8-degree[a]-wt[a]>=1)elig|=1<<a;for(int j=0;j<7;j++)if(rem[j])allowC|=1<<j;for(int j=0;j<70;j++)if(!(bad>>j&1)){int P=127^R[j];Pal&pal=feasible(P);for(int F=1;F<128;F++)if((F&allowC)==F&&pc[F]<=5){int fmask=0,k=0;for(int i=0;i<7;i++)if(P>>i&1){if(F>>i&1)fmask|=1<<k;k++;}
 for(int d=0;d<3;d++){int D=7-d-pc[F];bool witness=false;for(int X=0;X<64;X++)if(pc[X]==D&&(X&elig)==X){bool cannot=true;for(int a=0;a<6;a++)if(X>>a&1){if((pal.may[a]&fmask)||(pal.same[a]&X))cannot=false;}if(cannot){witness=true;break;}}if(!witness)fixrow[d][F]|=U(1)<<j;}}}
marks.resize(raw.size());for(int i=0;i<(int)raw.size();i++){auto&g=raw[i];U m=0;for(int j=0;j<(int)g.m.size();j++){int d=g.type==0?0:g.type==1||g.type==2||g.type==5?1:g.type==3?(j==0?1:2):2;m|=fixrow[d][g.m[j]];}marks[i]=m;}mc.clear();return mcover(bad,0,rem,14-s,s+4+edges,10,1-f);}
void test(int s,int f){if(s>8||s+edges<3||s+edges>15)return;prof[s]++;U bad=0;for(int j=0;j<70;j++)if(!feasible(127^R[j]).ok)bad|=U(1)<<j;array<int,7>rem;for(int p=0;p<7;p++)rem[p]=2-pc[cols[p]];auto key=make_tuple(bad,rem,f);auto it=seen[edges][s].find(key);bool x;if(it==seen[edges][s].end()){sigs[s]++;cache.clear();x=cover(bad,rem,14-s,s+4+edges,10,1-f);seen[edges][s][key]=x;fails[s]+=x;}else x=it->second;if(x){enhanced[s]++;if(improve(bad,rem,s,f)){efail[s]++;if(efail[s]<=2){cout<<"ENHANCEDFAIL "<<s<<" cols";for(int z:cols)cout<<" "<<z;cout<<endl;}}}}
void row(int a,int s,int f){if(s>8||s+edges>15)return;if(a==6){test(s,f);return;}int old[7];copy(cols,cols+7,old);for(int m=0;m<128;m++){int z=pc[m];if(z>5||(z==5&&f)||s+z>8)continue;bool ok=true;for(int j=0;j<7;j++)if(m>>j&1){if(pc[old[j]]==2)ok=false;if(j<6&&old[j]==old[j+1]&&!(m>>(j+1)&1))ok=false;}if(!ok)continue;for(int j=0;j<7;j++)cols[j]=old[j]|(((m>>j)&1)<<a);sort(cols,cols+7);int cap=0;for(int j=0;j<7;j++)cap+=min(5-a,2-pc[cols[j]]);if(s+z+cap+edges<3)continue;wt[a]=z;row(a+1,s+z,f+(z==5));}copy(old,old+7,cols);}
void run(unsigned m){fill(A,A+6,0);int bit=0,dm=0;edges=__builtin_popcount(m);for(int a=0;a<6;a++)for(int b=a+1;b<6;b++,bit++)if(m>>bit&1){A[a]|=1<<b;A[b]|=1<<a;}for(int a=0;a<6;a++){degree[a]=pc[A[a]];dm=max(dm,degree[a]);}if(dm<=2)return;parts.clear();part.clear();partition(0);palcache.clear();fill(prof,prof+15,0);fill(sigs,sigs+15,0);fill(fails,fails+15,0);fill(enhanced,enhanced+15,0);fill(efail,efail+15,0);fill(cols,cols+7,0);row(0,0,0);cout<<"GRAPH "<<m<<" edges "<<edges<<" profiles";for(int s=0;s<=8;s++)cout<<" "<<prof[s];cout<<" sigs";for(int s=0;s<=8;s++)cout<<" "<<sigs[s];cout<<" fail";for(int s=0;s<=8;s++)cout<<" "<<fails[s];cout<<" enhanced";for(int s=0;s<=8;s++)cout<<" "<<enhanced[s];cout<<" efail";for(int s=0;s<=8;s++)cout<<" "<<efail[s];cout<<endl;}
int main(int argc,char**argv){int target=atoi(argv[1]),L=atoi(argv[2]),offset=atoi(argv[3]);for(int i=0;i<128;i++){pc[i]=__builtin_popcount((unsigned)i);if(pc[i]==3||pc[i]==4)R.push_back(i);}
 vector<int> one,two,three;for(int i=1;i<128;i++)if(pc[i]<=5){one.push_back(i);if(pc[i]>=2)two.push_back(i);if(pc[i]>=3)three.push_back(i);}
 for(int x:three)make({x},0,0);for(int x:two)if(pc[x]<=3)make({x},5,7);for(int x:one)for(int y:one)if(x<=y)make({x,y},6,9);
 for(int x:two)for(int y:two)if(x<=y){make({x,y},1,1);make({x,y},2,2);}
 for(int x:two)for(int y:one)for(int z:one)if(y<=z)make({x,y,z},3,4);
struct E{vector<int>m;array<int,7>uses;int w,f;U bad;};vector<E>end;
for(int x:one)for(int y:one)if(x<=y&&!(pc[x]==5&&pc[y]==5)){
 U bad=0;for(int j=0;j<70;j++)if(pc[R[j]&x]>=pc[R[j]]-2&&(R[j]&x)==(R[j]&y))bad|=U(1)<<j;if(!bad)continue;
 array<int,7>u;for(int j=0;j<7;j++)u[j]=(x>>j&1)+(y>>j&1);end.push_back({{x,y},u,pc[x]+pc[y],(pc[x]==5)+(pc[y]==5),bad});}
for(int i=0;i<(int)end.size();i++)for(int j=i;j<(int)end.size();j++){auto &a=end[i];auto &b=end[j];if(!(a.bad&b.bad)||a.w+b.w>14||a.f+b.f>1)continue;array<int,7>u;bool ok=true;for(int z=0;z<7;z++){u[z]=a.uses[z]+b.uses[z];if(u[z]>2)ok=false;}if(ok)Glist.push_back({u,a.w+b.w,6,5,a.f+b.f,a.bad&b.bad,{a.m[0],a.m[1],b.m[0],b.m[1]},4});}
raw=Glist;for(int i=0;i<(int)raw.size();i++)for(int j=0;j<70;j++)if(raw[i].bad>>j&1)rby[j].push_back(i);cout<<"rawgroups "<<raw.size()<<endl;
 sort(Glist.begin(),Glist.end(),[](const G&a,const G&b){return tie(a.uses,a.w,a.e,a.rows,a.five,a.bad)<tie(b.uses,b.w,b.e,b.rows,b.five,b.bad);});
 Glist.erase(unique(Glist.begin(),Glist.end(),[](const G&a,const G&b){return tie(a.uses,a.w,a.e,a.rows,a.five,a.bad)==tie(b.uses,b.w,b.e,b.rows,b.five,b.bad);}),Glist.end());
 for(int i=0;i<(int)Glist.size();i++)for(int j=0;j<70;j++)if(Glist[i].bad>>j&1)by[j].push_back(i);
 cout<<"groups "<<Glist.size()<<endl;
unsigned m;while(cin>>m)run(m);}