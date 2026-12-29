#include<bits/stdc++.h>
using namespace std;using U=uint64_t;vector<int> R;int pc[128];struct G{array<int,7>uses;int w,e,rows,five;U bad;bool fix;};vector<G>Glist;vector<int>by[35];U FULL=(1ull<<35)-1;
void make(vector<int>mask,int type,int edges){
 array<int,7>u{};int w=0,five=0;for(int m:mask){w+=pc[m];five+=pc[m]==5;for(int j=0;j<7;j++)if(m>>j&1)u[j]++;}
 if(w>14||five>1||*max_element(u.begin(),u.end())>2)return;
 U bad=0;for(int j=0;j<35;j++){int r=R[j];bool x=false;
 if(type==0)x=(r&mask[0])==r;
 if(type==1)x=pc[r&mask[0]]>=2&&(r&mask[0])==(r&mask[1]);
 if(type==2)x=pc[r&mask[0]]>=2&&pc[r&mask[1]]>=2;
 if(type==4)x=(r&mask[0])&&((r&mask[0])==(r&mask[1]))&&(r&mask[2])&&((r&mask[2])==(r&mask[3]));
 if(type==3)x=pc[r&mask[0]]>=2&&(r&mask[1])&&(r&mask[1])==(r&mask[2]);
 if(x)bad|=1ull<<j;}
 bool fix=type==0?pc[mask[0]]>=4:type==1||type==2?max(pc[mask[0]],pc[mask[1]])>=4:type==3?(pc[mask[0]]>=4||pc[mask[1]]==4||pc[mask[2]]==4):false;if(bad)Glist.push_back({u,w,edges,(type==0?1:type==1?2:type==2?3:type==3?4:5),five,bad,fix});
}
bool matches(const G&g,const array<int,7>&r,int w,int e,int n,int f){if(g.w>w||g.e>e||g.rows>n||g.five>f)return false;for(int j=0;j<7;j++)if(g.uses[j]>r[j])return false;return true;}
map<tuple<U,U,array<int,7>,int,int,int,int>,bool>cache;long long nodes=0;
bool cover(U done,U once,array<int,7>rem,int w,int e,int n,int f){if(done==FULL)return true;if(w<3)return false;auto key=make_tuple(done,once&~done,rem,w,e,n,f);auto it=cache.find(key);if(it!=cache.end())return it->second;nodes++;
int b=-1;vector<int>list;for(int j=0;j<35;j++)if(!(done>>j&1)){vector<int>cand;for(int i:by[j])if(matches(Glist[i],rem,w,e,n,f))cand.push_back(i);if(cand.empty()){cache[key]=false;return false;}if(b<0||cand.size()<list.size()){b=j;list=move(cand);}}
for(int i:list){auto &g=Glist[i];auto rr=rem;for(int j=0;j<7;j++)rr[j]-=g.uses[j];U nd=done|(g.fix?(g.bad&once):g.bad);if(cover(nd,once|g.bad,rr,w-g.w,e-g.e,n-g.rows,f-g.five)){cache[key]=true;return true;}}cache[key]=false;return false;}
int main(){for(int a=0;a<128;a++){pc[a]=__builtin_popcount((unsigned)a);if(pc[a]==3)R.push_back(a);}
 vector<int> one,two,three;for(int i=1;i<128;i++)if(pc[i]<=5){one.push_back(i);if(pc[i]>=2)two.push_back(i);if(pc[i]>=3)three.push_back(i);}
 for(int x:three)make({x},0,0);
 for(int x:two)for(int y:two){make({x,y},1,1);make({x,y},2,2);}
 for(int x:two)for(int y:one)for(int z:one)make({x,y,z},3,4);
// independently enumerate two K3 ends by joining ordered pairs of noncut masks.
struct E{vector<int>m;array<int,7>uses;int w,f;U bad;bool fix;};vector<E>end;
for(int x:one)for(int y:one)if(x<=y&&!(pc[x]==5&&pc[y]==5)){
 U bad=0;for(int j=0;j<35;j++)if((R[j]&x)&&(R[j]&x)==(R[j]&y))bad|=1ull<<j;if(!bad)continue;
 array<int,7>u;for(int j=0;j<7;j++)u[j]=(x>>j&1)+(y>>j&1);end.push_back({{x,y},u,pc[x]+pc[y],(pc[x]==5)+(pc[y]==5),bad,pc[x]==4||pc[y]==4});}
for(int i=0;i<(int)end.size();i++)for(int j=i;j<(int)end.size();j++){auto &a=end[i];auto &b=end[j];if(!(a.bad&b.bad)||a.w+b.w>14||a.f+b.f>1)continue;array<int,7>u;bool ok=true;for(int z=0;z<7;z++){u[z]=a.uses[z]+b.uses[z];if(u[z]>2)ok=false;}if(ok)Glist.push_back({u,a.w+b.w,6,5,a.f+b.f,a.bad&b.bad,a.fix||b.fix});}
 sort(Glist.begin(),Glist.end(),[](const G&a,const G&b){return tie(a.uses,a.w,a.e,a.rows,a.five,a.bad,a.fix)<tie(b.uses,b.w,b.e,b.rows,b.five,b.bad,b.fix);});
 Glist.erase(unique(Glist.begin(),Glist.end(),[](const G&a,const G&b){return tie(a.uses,a.w,a.e,a.rows,a.five,a.bad,a.fix)==tie(b.uses,b.w,b.e,b.rows,b.five,b.bad,b.fix);}),Glist.end());
 for(int i=0;i<(int)Glist.size();i++)for(int j=0;j<35;j++)if(Glist[i].bad>>j&1)by[j].push_back(i);
 cout<<"groups "<<Glist.size()<<endl;

array<int,7>rem;rem.fill(2);cout<<(cover(0,0,rem,14,13,10,1)?"FAIL":"ZERO")<<" nodes "<<nodes<<endl;}