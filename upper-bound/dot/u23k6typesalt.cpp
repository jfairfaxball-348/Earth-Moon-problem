#include <bits/stdc++.h>
using namespace std;
int k,cols[7],weight[6],f[6],cap[13],mate[6],c[6],rem[13],start;long long prof[15],checks[15],fail[15],bad3[15],bad6[15],bad4[15],no3[15];vector<pair<int,int>> types;vector<vector<int>> classes;
bool place(const vector<int>&v,int first,int n){
 if(!n)return true;
 for(int i=first;i<(int)v.size();i++){
  auto [a,b]=types[v[i]];
  // Repeat matched pair at most 4: five K6 noncuts would form another K7.
  if(rem[a]&&rem[b]){rem[a]--;rem[b]--;if(place(v,i,n-1)){rem[a]++;rem[b]++;return true;}rem[a]++;rem[b]++;}
 }
 return false;
}
bool pack(const vector<int>&v,int n){
 if(v.empty())return false;
 if(v.size()==1){auto [a,b]=types[v[0]];return min({cap[a],cap[b],a<6&&mate[a]==b?4:5})>=n;}
 // independent safe packing relaxation for multi-type classes: matched pairs
 // may repeat 5 (overestimate only). Single types enforce exact K7 restriction.
 copy(cap,cap+13,rem);return place(v,0,n);
}
int colour(int v){return v<6?c[v]:v-6;}
void sample(int n){vector<vector<int>> out;for(auto &v:classes){map<int,vector<int>> bins;
 for(int i:v){auto [a,b]=types[i];int x=colour(a),y=colour(b);if(x!=y)bins[(1<<x)|(1<<y)].push_back(i);}
 for(auto &[key,u]:bins)if(pack(u,n))out.push_back(move(u));}classes=move(out);}
int samples=0;
void assignments(int a,int P,int n){
 if(classes.empty())return;
 if(a==6){samples++;sample(n);return;}
 for(int j=0;j<7;j++)if((P>>j&1)&&!(f[a]>>j&1)&&(mate[a]<0||mate[a]>a||c[mate[a]]!=j)){
 c[a]=j;assignments(a+1,P,n);if(classes.empty())return;}
}
void palettes(int size,int avoid,int n){
 for(int P=0;P<128&&!classes.empty();P++)if(P!=avoid&&__builtin_popcount((unsigned)P)==size)assignments(0,P,n);
}
void check(int s){
 if(s<start)return;
 prof[s]++;
 for(int a=0;a<6;a++){f[a]=0;for(int p=0;p<7;p++)if(cols[p]>>a&1)f[a]|=1<<p;cap[a]=min(5,8-weight[a]-(mate[a]>=0));}
 for(int p=0;p<7;p++)cap[6+p]=2-__builtin_popcount((unsigned)cols[p]);
 types.clear(); vector<int> all;for(int a=0;a<13;a++)for(int b=a+1;b<13;b++)if(cap[a]&&cap[b]){all.push_back(types.size());types.emplace_back(a,b);}
 vector<int> avoid={0};
 if(k==3&&s>=9&&s<=10){int avail=0;for(int p=0;p<7;p++)if(cap[p+6])avail|=1<<p;for(int P=0;P<128;P++)if(__builtin_popcount((unsigned)P)==3&&((127^P)&avail)==(127^P))avoid.push_back(P);}
 for(int ban:avoid){checks[s]++;classes={all};samples=0;palettes(3,ban,5);
 if(classes.empty())continue;
 if(s<14){fail[s]++;if(fail[s]<=2)cout<<"FAIL "<<k<<" "<<s<<" ban "<<ban<<endl;continue;}
 bad3[s]++;if(!samples)no3[s]++;bool six=false;for(auto&v:classes)if(pack(v,6))six=true;bad6[s]+=six;
 palettes(4,0,5);if(!classes.empty())bad4[s]++;}
}
void row(int a,int s,int five){
 if(s+5*(6-a)<start||s>14)return;if(a==6){check(s);return;}
 int old[7];copy(cols,cols+7,old);
 for(int m=0;m<128;m++){int d=__builtin_popcount((unsigned)m);if(d>5||(d==5&&five)||s+d>14)continue;
 bool ok=true;for(int i=0;i<7;i++)if(m>>i&1){if(__builtin_popcount((unsigned)old[i])==2)ok=false;if(i<6&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}
 if(!ok)continue;for(int i=0;i<7;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+7);weight[a]=d;row(a+1,s+d,five+(d==5));}
 copy(old,old+7,cols);
}
int main(int argc,char**argv){k=atoi(argv[1]);start=11-k;for(int a=0;a<6;a++)mate[a]=a<2*k?a^1:-1;row(0,0,0);for(int s=start;s<=14;s++)cout<<k<<" "<<s<<" profiles "<<prof[s]<<" checks "<<checks[s]<<" fail "<<fail[s]<<" bad3 "<<bad3[s]<<" bad6 "<<bad6[s]<<" no3 "<<no3[s]<<" bad4 "<<bad4[s]<<endl;}
