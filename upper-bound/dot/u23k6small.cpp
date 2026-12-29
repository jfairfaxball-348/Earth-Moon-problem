#include <bits/stdc++.h>
using namespace std;
int cols[7],w[6],row[6],mate[6],k,cap[13],a[6],tmpcap[13];vector<int> opts;vector<pair<int,int>> typ;vector<vector<int>> cls;
long long total[15],fail[15],nosample[15],nsteps[15],fail6=0,tests[15],specialfail=0;int samplecount;
bool pack(const vector<int>&v,int i,int left){
 if(!left)return true;if(i==(int)v.size())return false;
 auto [x,y]=typ[v[i]];
 int z=min({left,tmpcap[x],tmpcap[y],(x<6&&mate[x]==y)?4:5});
 for(int j=z;j>=0;j--){tmpcap[x]-=j;tmpcap[y]-=j;if(pack(v,i+1,left-j)){tmpcap[x]+=j;tmpcap[y]+=j;return true;}tmpcap[x]+=j;tmpcap[y]+=j;}
 return false;
}
bool live(const vector<int>&v){if(v.empty())return false;copy(cap,cap+13,tmpcap);return pack(v,0,5);}
int col(int x){return x<6?a[x]:x-6;}
void sample(){
 if(cls.empty())return;samplecount++;vector<vector<int>> nxt;
 for(auto &v:cls){vector<int> by[49];for(auto id:v){auto [x,y]=typ[id];int p=col(x),q=col(y);if(p==q)continue;if(p>q)swap(p,q);by[7*p+q].push_back(id);}
 for(auto &t:by)if(live(t))nxt.push_back(move(t));}
 cls=move(nxt);
}
// baseline then one-component and two-component variations. Exact property is sound
// even if not all proper colourings tried; remaining classes are unresolved.
void coloursets(int P){
 vector<vector<pair<int,int>>> choices;vector<pair<int,int>> comp;
 for(int x=0;x<6;x++){int y=mate[x];if(y>=0&&y<x)continue;comp.emplace_back(x,y);vector<pair<int,int>> ch;
 for(int p=0;p<7;p++)if((P>>p&1)&&!(row[x]>>p&1)){
 if(y<0)ch.emplace_back(p,-1);else for(int q=0;q<7;q++)if(q!=p&&(P>>q&1)&&!(row[y]>>q&1))ch.emplace_back(p,q);}
 if(ch.empty())return;choices.push_back(move(ch));}
 auto setc=[&](int i,int j){auto [x,y]=comp[i];auto [p,q]=choices[i][j];a[x]=p;if(y>=0)a[y]=q;};
 for(int i=0;i<(int)comp.size();i++)setc(i,0);sample();
 for(int i=0;i<(int)comp.size()&&!cls.empty();i++)for(int j=1;j<(int)choices[i].size()&&!cls.empty();j++){setc(i,j);sample();setc(i,0);}
 // if any residual, perturb two components; sufficient for many profiles.
 for(int i=0;i<(int)comp.size()&&!cls.empty();i++)for(int j=i+1;j<(int)comp.size()&&!cls.empty();j++)
 for(int p=1;p<(int)choices[i].size()&&!cls.empty();p++)for(int q=1;q<(int)choices[j].size()&&!cls.empty();q++){setc(i,p);setc(j,q);sample();setc(i,0);setc(j,0);}
}
void test(int s){
 if(s<11-k||s>10)return;int n5=0;for(int a=0;a<6;a++)n5+=w[a]==5;if(n5>1)return;
 total[s]++;
 for(int a=0;a<6;a++){row[a]=0;for(int p=0;p<7;p++)if(cols[p]>>a&1)row[a]|=1<<p;cap[a]=min(5,8-w[a]-(mate[a]>=0));}
 for(int p=0;p<7;p++)cap[p+6]=2-__builtin_popcount((unsigned)cols[p]);
 samplecount=0;typ.clear();vector<int> v;for(int x=0;x<13;x++)for(int y=x+1;y<13;y++)if(cap[x]&&cap[y]){v.push_back(typ.size());typ.emplace_back(x,y);}
 vector<int> avoid={0};if(k==3&&s>=9){int mask=0;for(int p=0;p<7;p++)if(cap[p+6])mask|=1<<p;
for(int p=0;p<128;p++)if(__builtin_popcount((unsigned)p)==3&&(mask&(127^p))==(127^p))avoid.push_back(p);}
bool failed=false;for(int bad:avoid){tests[s]++;cls={v};for(int P=0;P<128&&!cls.empty();P++)if(__builtin_popcount((unsigned)P)==3&&P!=bad)coloursets(P);
if(!cls.empty()){failed=true;if(bad)specialfail++;break;}}
 if(!samplecount)nosample[s]++;
 nsteps[s]+=samplecount;
 if(failed){fail[s]++;if(fail[s]<=4){cout<<"FAIL "<<k<<" "<<s<<" cols";for(int x:cols)cout<<" "<<x;cout<<" classes";for(auto&t:cls){cout<<" [";for(int id:t)cout<<typ[id].first<<","<<typ[id].second<<" ";cout<<"]";}cout<<" steps "<<samplecount<<endl;}}
}
void gen(int p,int lo,int s){if(s+2*(7-p)<11-k||s>10)return;if(p==7){test(s);return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i];bool ok=true;for(int a=0;a<6;a++)if((m>>a&1)&&w[a]==5)ok=false;if(!ok)continue;for(int a=0;a<6;a++)w[a]+=m>>a&1;cols[p]=m;gen(p+1,i,s+__builtin_popcount((unsigned)m));for(int a=0;a<6;a++)w[a]-=m>>a&1;}}
int main(int argc,char** argv){k=atoi(argv[1]);for(int a=0;a<6;a++)mate[a]=a<2*k?a^1:-1;for(int x=0;x<64;x++)if(__builtin_popcount((unsigned)x)<=2)opts.push_back(x);gen(0,0,0);for(int s=11-k;s<=10;s++)cout<<k<<" "<<s<<" "<<total[s]<<" unresolved "<<fail[s]<<" no sample "<<nosample[s]<<" steps "<<nsteps[s]<<" tests "<<tests[s]<<endl;cout<<"specialfail "<<specialfail<<endl;}
