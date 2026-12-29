#include<bits/stdc++.h>
using namespace std;using U=__uint128_t;vector<int> R;int pc[128];struct G{array<int,7>uses;int w,e,rows,five;U bad;};vector<G>Glist;vector<int>by[70];U FULL=(U(1)<<70)-1;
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
 if(bad)Glist.push_back({u,w,edges,(type==0?1:type==1?2:type==2?3:type==3?4:type==5?5:type==6?6:5),five,bad});
}
bool matches(const G&g,const array<int,7>&r,int w,int e,int n,int f){if(g.w>w||g.e>e||g.rows>n||g.five>f)return false;for(int j=0;j<7;j++)if(g.uses[j]>r[j])return false;return true;}
map<tuple<U,array<int,7>,int,int,int,int,bool>,bool>cache;long long nodes=0;
bool cover(U bad,array<int,7> rem,int w,int e,int n,int f,bool special=false){if(bad==FULL)return w>=max(0,n-2*e);if(w<2)return false;auto key=make_tuple(bad,rem,w,e,n,f,special);auto it=cache.find(key);if(it!=cache.end())return it->second;nodes++;
 // Choose rarest uncovered triple by compatible group count.
 int b=-1;vector<int> list;
 for(int j=0;j<70;j++)if(!(bad>>j&1)){vector<int> cand;for(int i:by[j])if((!special||Glist[i].e<7)&&matches(Glist[i],rem,w,e,n,f))cand.push_back(i);if(cand.empty()){cache[key]=false;return false;}if(b<0||cand.size()<list.size()){b=j;list=move(cand);}}
 for(int i:list){auto &g=Glist[i];auto rr=rem;for(int j=0;j<7;j++)rr[j]-=g.uses[j];if(cover(bad|g.bad,rr,w-g.w,e-g.e,n-g.rows,f-g.five,special||g.e>=7)){cache[key]=true;return true;}}cache[key]=false;return false;}
int cols[7];long long prof[15],sigs[15],fails[15];set<tuple<U,array<int,7>,int>>seen[15];
void test(int s,int f){if(s<0||s>8)return;prof[s]++;U bad=0;for(int j=0;j<70;j++){int P=127^R[j],w[6]={};bool ok=true;for(int p=0;p<7;p++)if(P>>p&1)for(int a=0;a<6;a++)if(cols[p]>>a&1)if(++w[a]>pc[P]-2)ok=false;if(!ok)bad|=U(1)<<j;}array<int,7>rem;for(int p=0;p<7;p++)rem[p]=2-pc[cols[p]];if(!seen[s].insert({bad,rem,f}).second)return;sigs[s]++;cache.clear();if(cover(bad,rem,14-s,s+10,10,1-f))fails[s]++;}
void row(int a,int s,int f){if(s>8)return;if(a==6){test(s,f);return;}int old[7];copy(cols,cols+7,old);for(int m=0;m<128;m++){int z=pc[m];if(z>5||(z==5&&f)||s+z>8)continue;bool ok=true;for(int j=0;j<7;j++)if(m>>j&1){if(pc[old[j]]==2)ok=false;if(j<6&&old[j]==old[j+1]&&!(m>>(j+1)&1))ok=false;}if(!ok)continue;for(int j=0;j<7;j++)cols[j]=old[j]|(((m>>j)&1)<<a);sort(cols,cols+7);int cap=0;for(int j=0;j<7;j++)cap+=min(5-a,2-pc[cols[j]]);if(s+z+cap<0)continue;row(a+1,s+z,f+(z==5));}copy(old,old+7,cols);}
int main(int argc,char**argv){int target=atoi(argv[1]),L=atoi(argv[2]),offset=atoi(argv[3]);for(int i=0;i<128;i++){pc[i]=__builtin_popcount((unsigned)i);if(pc[i]==3||pc[i]==4)R.push_back(i);}
 vector<int> one,two,three;for(int i=1;i<128;i++)if(pc[i]<=5){one.push_back(i);if(pc[i]>=2)two.push_back(i);if(pc[i]>=3)three.push_back(i);}
 for(int x:three)make({x},0,0);for(int x:two)if(pc[x]<=3)make({x},5,7);for(int x:one)for(int y:one)if(x<=y)make({x,y},6,9);
 for(int x:two)for(int y:two){make({x,y},1,1);make({x,y},2,2);}
 for(int x:two)for(int y:one)for(int z:one)make({x,y,z},3,4);
// independently enumerate two K3 ends by joining ordered pairs of noncut masks.
struct E{vector<int>m;array<int,7>uses;int w,f;U bad;};vector<E>end;
for(int x:one)for(int y:one)if(x<=y&&!(pc[x]==5&&pc[y]==5)){
 U bad=0;for(int j=0;j<70;j++)if(pc[R[j]&x]>=pc[R[j]]-2&&(R[j]&x)==(R[j]&y))bad|=U(1)<<j;if(!bad)continue;
 array<int,7>u;for(int j=0;j<7;j++)u[j]=(x>>j&1)+(y>>j&1);end.push_back({{x,y},u,pc[x]+pc[y],(pc[x]==5)+(pc[y]==5),bad});}
for(int i=0;i<(int)end.size();i++)for(int j=i;j<(int)end.size();j++){auto &a=end[i];auto &b=end[j];if(!(a.bad&b.bad)||a.w+b.w>14||a.f+b.f>1)continue;array<int,7>u;bool ok=true;for(int z=0;z<7;z++){u[z]=a.uses[z]+b.uses[z];if(u[z]>2)ok=false;}if(ok)Glist.push_back({u,a.w+b.w,6,5,a.f+b.f,a.bad&b.bad});}
 sort(Glist.begin(),Glist.end(),[](const G&a,const G&b){return tie(a.uses,a.w,a.e,a.rows,a.five,a.bad)<tie(b.uses,b.w,b.e,b.rows,b.five,b.bad);});
 Glist.erase(unique(Glist.begin(),Glist.end(),[](const G&a,const G&b){return tie(a.uses,a.w,a.e,a.rows,a.five,a.bad)==tie(b.uses,b.w,b.e,b.rows,b.five,b.bad);}),Glist.end());
 for(int i=0;i<(int)Glist.size();i++)for(int j=0;j<70;j++)if(Glist[i].bad>>j&1)by[j].push_back(i);
 cout<<"groups "<<Glist.size()<<endl;
row(0,0,0);for(int cb=0;cb<=8;cb++)cout<<"cb "<<cb<<" profiles "<<prof[cb]<<" sig "<<sigs[cb]<<" fail "<<fails[cb]<<endl;}