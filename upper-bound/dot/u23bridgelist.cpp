#include <bits/stdc++.h>
using namespace std;int k,cols[7],w[6],row[6],mate[6],cap[13],a[6],rem[13];vector<int> opts;vector<array<int,3>> typ;vector<int> alive;
long long total[15],checks[15],fail[15],bad5[15],no3[15],unrestrictedfail=0;vector<vector<int>> classes;
int col(int x){return x<6?a[x]:x-6;}
bool pack(const vector<int>&v,int i,int left){
 if(!left)return true;if(i==(int)v.size())return false;
 auto [x,y,z]=typ[v[i]];int hi=min({left,rem[x],rem[y],rem[z]});
 for(int j=hi;j>=0;j--){rem[x]-=j;rem[y]-=j;rem[z]-=j;if(pack(v,i+1,left-j)){rem[x]+=j;rem[y]+=j;rem[z]+=j;return true;}rem[x]+=j;rem[y]+=j;rem[z]+=j;}return false;
}
bool live(int n){if(alive.empty())return false;copy(cap,cap+13,rem);return pack(alive,0,n);}
void refine(){vector<vector<int>> out;for(auto &v:classes){map<int,vector<int>> bins;for(int i:v){auto [x,y,z]=typ[i];int mask=(1<<col(x))|(1<<col(y))|(1<<col(z));if(__builtin_popcount((unsigned)mask)==3)bins[mask].push_back(i);}for(auto &[mask,t]:bins){copy(cap,cap+13,rem);if(pack(t,0,4))out.push_back(move(t));}}classes=move(out);}
void allcolor(int x){if(classes.empty())return;if(x==6){refine();return;}for(int p=0;p<7;p++)if(!(row[x]>>p&1)&&(mate[x]<0||mate[x]>x||a[mate[x]]!=p)){a[x]=p;allcolor(x+1);if(classes.empty())return;}}
int Pcur,samples;
void sample(){samples++;vector<int> out;for(int id:alive){auto [x,y,z]=typ[id];if(((1<<col(x))|(1<<col(y))|(1<<col(z)))==Pcur)out.push_back(id);}alive=move(out);}
void palette(int P){
 vector<vector<pair<int,int>>> choices;vector<pair<int,int>> comp;Pcur=P;
 for(int x=0;x<6;x++){int y=mate[x];if(y>=0&&y<x)continue;comp.emplace_back(x,y);vector<pair<int,int>> ch;
 for(int p=0;p<7;p++)if((P>>p&1)&&!(row[x]>>p&1)){if(y<0)ch.emplace_back(p,-1);else for(int q=0;q<7;q++)if(q!=p&&(P>>q&1)&&!(row[y]>>q&1))ch.emplace_back(p,q);}
 if(ch.empty())return;choices.push_back(move(ch));}
 auto setc=[&](int i,int j){auto [x,y]=comp[i];auto [p,q]=choices[i][j];a[x]=p;if(y>=0)a[y]=q;};
 for(int i=0;i<(int)comp.size();i++)setc(i,0);sample();
 for(int i=0;i<(int)comp.size()&&!alive.empty();i++)for(int j=1;j<(int)choices[i].size()&&!alive.empty();j++){setc(i,j);sample();setc(i,0);}
}
void test(int s){
 if(s!=14)return;int n5=0;for(int a=0;a<6;a++)n5+=w[a]==5;if(n5>1)return;
 total[s]++;for(int a=0;a<6;a++){row[a]=0;for(int p=0;p<7;p++)if(cols[p]>>a&1)row[a]|=1<<p;cap[a]=min(5,8-w[a]-(mate[a]>=0));}for(int p=0;p<7;p++)cap[p+6]=2-__builtin_popcount((unsigned)cols[p]);
 vector<int> all;typ.clear();for(int x=0;x<13;x++)for(int y=x+1;y<13;y++)for(int z=y+1;z<13;z++)if(cap[x]&&cap[y]&&cap[z]){all.push_back(typ.size());typ.push_back({x,y,z});}
 vector<int> avoid={0};if(s<=10){int mask=0;for(int p=0;p<7;p++)if(cap[p+6])mask|=1<<p;for(int A=0;A<128;A++)if((__builtin_popcount((unsigned)A)==3||__builtin_popcount((unsigned)A)==2)&&(mask&(127^A))==(127^A))avoid.push_back(A);}
 for(int ban:avoid){checks[s]++;alive=all;samples=0;for(int P=0;P<128&&!alive.empty();P++)if(__builtin_popcount((unsigned)P)==3&&(!ban||(P&ban)!=ban))palette(P);
 if(!samples)no3[s]++;
 if(live(4)){fail[s]++;classes={all};allcolor(0);if(!classes.empty()){unrestrictedfail++;cout<<"UNRESTRICTED FAIL cols";for(int x:cols)cout<<" "<<x;cout<<" classes ";for(auto &v:classes){cout<<"[";for(int id:v){auto [x,y,z]=typ[id];cout<<x<<","<<y<<","<<z<<" ";}cout<<"]";}cout<<endl;}bool five=live(5);bad5[s]+=five;if(true){cout<<"PROFILE";for(int i:cols)cout<<" "<<i;cout<<endl;cout<<"FAIL "<<k<<" "<<s<<" ban "<<ban<<" samples "<<samples<<" types";for(int id:alive){auto [x,y,z]=typ[id];cout<<" "<<x<<","<<y<<","<<z;}cout<<" five "<<five<<endl;}}}
}
void gen(int p,int lo,int s){if(s+2*(7-p)<14)return;if(p==7){test(s);return;}for(int i=lo;i<(int)opts.size();i++){int m=opts[i];bool ok=true;for(int a=0;a<6;a++)if((m>>a&1)&&w[a]==5)ok=false;if(!ok)continue;for(int a=0;a<6;a++)w[a]+=m>>a&1;cols[p]=m;gen(p+1,i,s+__builtin_popcount((unsigned)m));for(int a=0;a<6;a++)w[a]-=m>>a&1;}}
int main(int argc,char**argv){k=atoi(argv[1]);for(int a=0;a<6;a++)mate[a]=a<2*k?a^1:-1;for(int x=0;x<64;x++)if(__builtin_popcount((unsigned)x)<=2)opts.push_back(x);gen(0,0,0);for(int s=9;s<=14;s++)cout<<k<<" "<<s<<" profiles "<<total[s]<<" checks "<<checks[s]<<" fail "<<fail[s]<<" bad5 "<<bad5[s]<<" no3 "<<no3[s]<<endl;cout<<"unrestrictedfail "<<unrestrictedfail<<endl;}
