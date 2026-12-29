#include<bits/stdc++.h>
using namespace std;using U=uint64_t;vector<int> R;int pc[128];struct G{array<int,7>uses;int w,e,rows,five;U bad;};vector<G>Glist;vector<int>by[35];U FULL=(1ull<<35)-1;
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
 if(bad)Glist.push_back({u,w,edges,(type==0?1:type==1?2:type==2?3:type==3?4:5),five,bad});
}
bool matches(const G&g,const array<int,7>&r,int w,int e,int n,int f){if(g.w>w||g.e>e||g.rows>n||g.five>f)return false;for(int j=0;j<7;j++)if(g.uses[j]>r[j])return false;return true;}
map<tuple<U,array<int,7>,int,int,int,int>,bool>cache;long long nodes=0;
bool cover(U bad,array<int,7> rem,int w,int e,int n,int f){if(bad==FULL)return true;if(w<2)return false;auto key=make_tuple(bad,rem,w,e,n,f);auto it=cache.find(key);if(it!=cache.end())return it->second;nodes++;
 // Choose rarest uncovered triple by compatible group count.
 int b=-1;vector<int> list;
 for(int j=0;j<35;j++)if(!(bad>>j&1)){vector<int> cand;for(int i:by[j])if(matches(Glist[i],rem,w,e,n,f))cand.push_back(i);if(cand.empty()){cache[key]=false;return false;}if(b<0||cand.size()<list.size()){b=j;list=move(cand);}}
 for(int i:list){auto &g=Glist[i];auto rr=rem;for(int j=0;j<7;j++)rr[j]-=g.uses[j];if(cover(bad|g.bad,rr,w-g.w,e-g.e,n-g.rows,f-g.five)){cache[key]=true;return true;}}cache[key]=false;return false;}
int cols[7];long long profiles[15],risky[15],sigcount[15],failed[15];vector<int>pairmask;int nbase;
using Sig=tuple<U,array<int,7>,int,array<U,21>>;set<Sig> seen[15];
void test(int cb,int f){if(cb<8||cb>10)return;profiles[cb]++;U bad=0;array<int,7>rem;array<U,21>q{};for(int j=0;j<7;j++)rem[j]=2-pc[cols[j]];
 for(int j=0;j<35;j++){int r=R[j],P=127^r,wt[7]={};bool good=true;vector<int>ins;for(int k=0;k<7;k++)if(P>>k&1){ins.push_back(k);for(int a=0;a<7;a++)if(cols[k]>>a&1)if(++wt[a]>2)good=false;}int tot=0;for(int k:ins)tot+=pc[cols[k]];if(!good||tot==8){bad|=1ull<<j;continue;}
 for(int t=0;t<21;t++)if((P&pairmask[t])==pairmask[t]){int a=__builtin_ctz((unsigned)pairmask[t]),b=__builtin_ctz((unsigned)(pairmask[t]&(pairmask[t]-1)));if(cols[a]!=cols[b]||pc[cols[a]]>=2)continue;int z=P^pairmask[t],x=__builtin_ctz((unsigned)z),y=__builtin_ctz((unsigned)(z&(z-1)));if(cols[x]!=cols[y]||pc[cols[x]]!=2)continue;int sz=2*pc[cols[a]]+4;if((sz==4&&cb==8)||(sz==6))q[t]|=1ull<<j;}}
 U all=0;for(U z:q)all|=z;if(!all)return;risky[cb]++;Sig sig={bad,rem,f,q};if(!seen[cb].insert(sig).second)return;sigcount[cb]++;
 for(int t=0;t<21;t++)if(q[t]){array<int,7>u{};for(int j=0;j<7;j++)u[j]=pairmask[t]>>j&1;int i=Glist.size();Glist.push_back({u,2,0,0,0,q[t]});for(int b=0;b<35;b++)if(q[t]>>b&1)by[b].push_back(i);}
 cache.clear();if(cover(bad,rem,13-cb,cb+6-10,4,1-f)){failed[cb]++;cout<<"COVER "<<cb<<" cols";for(int x:cols)cout<<" "<<x;cout<<endl;}for(int b=0;b<35;b++)while(!by[b].empty()&&by[b].back()>=nbase)by[b].pop_back();Glist.resize(nbase);}
void row(int a,int s,int f){if(s>10)return;if(a==7){test(s,f);return;}int old[7];copy(cols,cols+7,old);for(int m=0;m<128;m++){int z=pc[m];if(z>5||(z==5&&f)||s+z>10)continue;bool ok=true;for(int j=0;j<7;j++)if(m>>j&1){if(pc[old[j]]==2)ok=false;if(j<6&&old[j]==old[j+1]&&!(m>>(j+1)&1))ok=false;}if(!ok)continue;for(int j=0;j<7;j++)cols[j]=old[j]|(((m>>j)&1)<<a);sort(cols,cols+7);int cap=0;for(int j=0;j<7;j++)cap+=min(6-a,2-pc[cols[j]]);if(s+z+cap<8)continue;row(a+1,s+z,f+(z==5));}copy(old,old+7,cols);}
int main(){for(int i=0;i<128;i++){pc[i]=__builtin_popcount((unsigned)i);if(pc[i]==3)R.push_back(i);if(pc[i]==2)pairmask.push_back(i);}
 vector<int> one,two,three;for(int i=1;i<128;i++)if(pc[i]<=5){one.push_back(i);if(pc[i]>=2)two.push_back(i);if(pc[i]>=3)three.push_back(i);}
 for(int x:three)make({x},0,0);
 for(int x:two)for(int y:two){make({x,y},1,1);make({x,y},2,2);}
 for(int x:two)for(int y:one)for(int z:one)make({x,y,z},3,4);
// independently enumerate two K3 ends by joining ordered pairs of noncut masks.
struct E{vector<int>m;array<int,7>uses;int w,f;U bad;};vector<E>end;
for(int x:one)for(int y:one)if(x<=y&&!(pc[x]==5&&pc[y]==5)){
 U bad=0;for(int j=0;j<35;j++)if((R[j]&x)&&(R[j]&x)==(R[j]&y))bad|=1ull<<j;if(!bad)continue;
 array<int,7>u;for(int j=0;j<7;j++)u[j]=(x>>j&1)+(y>>j&1);end.push_back({{x,y},u,pc[x]+pc[y],(pc[x]==5)+(pc[y]==5),bad});}
for(int i=0;i<(int)end.size();i++)for(int j=i;j<(int)end.size();j++){auto &a=end[i];auto &b=end[j];if(!(a.bad&b.bad)||a.w+b.w>14||a.f+b.f>1)continue;array<int,7>u;bool ok=true;for(int z=0;z<7;z++){u[z]=a.uses[z]+b.uses[z];if(u[z]>2)ok=false;}if(ok)Glist.push_back({u,a.w+b.w,6,5,a.f+b.f,a.bad&b.bad});}
 sort(Glist.begin(),Glist.end(),[](const G&a,const G&b){return tie(a.uses,a.w,a.e,a.rows,a.five,a.bad)<tie(b.uses,b.w,b.e,b.rows,b.five,b.bad);});
 Glist.erase(unique(Glist.begin(),Glist.end(),[](const G&a,const G&b){return tie(a.uses,a.w,a.e,a.rows,a.five,a.bad)==tie(b.uses,b.w,b.e,b.rows,b.five,b.bad);}),Glist.end());
 for(int i=0;i<(int)Glist.size();i++)for(int j=0;j<35;j++)if(Glist[i].bad>>j&1)by[j].push_back(i);
 cout<<"groups "<<Glist.size()<<endl;

nbase=Glist.size();row(0,0,0);for(int cb=8;cb<=10;cb++)cout<<"cb "<<cb<<" profiles "<<profiles[cb]<<" risky "<<risky[cb]<<" sig "<<sigcount[cb]<<" fail "<<failed[cb]<<endl;}

