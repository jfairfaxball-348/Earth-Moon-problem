#include<bits/stdc++.h>
using namespace std;using U=uint64_t;vector<int> R;int pc[128];struct G{array<int,7>uses;int w,e,rows,five;U bad;};vector<G>Glist;vector<int>by[35];U FULL=(1ull<<35)-1;
void make(vector<int>mask,int type,int edges){
 array<int,7>u{};int w=0,five=0;for(int m:mask){w+=pc[m];five+=pc[m]==5;for(int j=0;j<7;j++)if(m>>j&1)u[j]++;}
 if(w>11||five>1||*max_element(u.begin(),u.end())>2)return;
 U bad=0;for(int j=0;j<35;j++){int r=R[j];bool x=false;
 if(type==0)x=(r&mask[0])==r;
 if(type==1)x=pc[r&mask[0]]>=2&&(r&mask[0])==(r&mask[1]);
 if(type==2)x=pc[r&mask[0]]>=2&&pc[r&mask[1]]>=2;
 if(type==3)x=pc[r&mask[0]]>=2&&(r&mask[1])&&(r&mask[1])==(r&mask[2]);
 if(x)bad|=1ull<<j;}
 if(bad)Glist.push_back({u,w,edges,(int)mask.size(),five,bad});
}
bool matches(const G&g,const array<int,7>&r,int w,int e,int n,int f){if(g.w>w||g.e>e||g.rows>n||g.five>f)return false;for(int j=0;j<7;j++)if(g.uses[j]>r[j])return false;return true;}
map<tuple<U,array<int,7>,int,int,int,int>,bool>cache;long long nodes=0;
bool cover(U bad,array<int,7> rem,int w,int e,int n,int f){if(bad==FULL)return true;if(w<3)return false;auto key=make_tuple(bad,rem,w,e,n,f);auto it=cache.find(key);if(it!=cache.end())return it->second;nodes++;
 // Choose rarest uncovered triple by compatible group count.
 int b=-1;vector<int> list;
 for(int j=0;j<35;j++)if(!(bad>>j&1)){vector<int> cand;for(int i:by[j])if(matches(Glist[i],rem,w,e,n,f))cand.push_back(i);if(cand.empty()){cache[key]=false;return false;}if(b<0||cand.size()<list.size()){b=j;list=move(cand);}}
 for(int i:list){auto &g=Glist[i];auto rr=rem;for(int j=0;j<7;j++)rr[j]-=g.uses[j];if(cover(bad|g.bad,rr,w-g.w,e-g.e,n-g.rows,f-g.five)){cache[key]=true;return true;}}cache[key]=false;return false;}
int main(){for(int i=0;i<128;i++){pc[i]=__builtin_popcount((unsigned)i);if(pc[i]==3)R.push_back(i);}
 vector<int> one,two,three;for(int i=1;i<128;i++)if(pc[i]<=5){one.push_back(i);if(pc[i]>=2)two.push_back(i);if(pc[i]>=3)three.push_back(i);}
 for(int x:three)make({x},0,0);
 for(int x:two)for(int y:two){make({x,y},1,1);make({x,y},2,2);}
 for(int x:two)for(int y:one)for(int z:one)make({x,y,z},3,4);
 sort(Glist.begin(),Glist.end(),[](const G&a,const G&b){return tie(a.uses,a.w,a.e,a.rows,a.five,a.bad)<tie(b.uses,b.w,b.e,b.rows,b.five,b.bad);});
 Glist.erase(unique(Glist.begin(),Glist.end(),[](const G&a,const G&b){return tie(a.uses,a.w,a.e,a.rows,a.five,a.bad)==tie(b.uses,b.w,b.e,b.rows,b.five,b.bad);}),Glist.end());
 for(int i=0;i<(int)Glist.size();i++)for(int j=0;j<35;j++)if(Glist[i].bad>>j&1)by[j].push_back(i);
 cout<<"groups "<<Glist.size()<<endl;
 // Instead of canonical intersection directly, enumerate all ordered heavy-row masks,
 // collect distinct weight/intersection patterns, then select lexicographically first representative.
 map<tuple<int,int,int>,pair<int,int>> patterns;vector<int> heavy={0};heavy.insert(heavy.end(),three.begin(),three.end());
 for(int a:heavy)for(int b:heavy)if(pc[a]>=pc[b]&&pc[a]+pc[b]<=8&&!(pc[a]==5&&pc[b]==5))patterns.try_emplace(make_tuple(pc[a],pc[b],pc[a&b]),make_pair(a,b));
 for(int s=3;s<=8;s++){int n=0,fail=0;for(auto &[key,pair]:patterns){auto [a,b]=pair;if(pc[a]+pc[b]>s)continue;
 U bad=0;for(int j=0;j<35;j++)if(pc[a&~R[j]]>2||pc[b&~R[j]]>2)bad|=1ull<<j;
 array<int,7> rem;for(int j=0;j<7;j++)rem[j]=2-(a>>j&1)-(b>>j&1);
 n++;cache.clear();if(cover(bad,rem,14-s,s-3,8,1-(pc[a]==5)-(pc[b]==5)))fail++;
 }cout<<"cB "<<s<<" cases "<<n<<" fail "<<fail<<" nodes "<<nodes<<endl;}
}
