#include<bits/stdc++.h>
using namespace std;
int w[6],f[6],degree[6],c[6],cols[7],cnt[6],k,s; vector<array<int,6>> col;
vector<int> T;
struct Rec{vector<int> good;};map<array<int,6>,vector<Rec>> G;long long nrec=0,ncheck=0,fail=0;
void color(int a){if(a==6){array<int,6>x;copy(c,c+6,x.begin());col.push_back(x);return;}for(int p=0;p<7;p++)if(!(f[a]>>p&1)&&(a>=4||a%2==0||c[a-1]!=p)){c[a]=p;color(a+1);}}
vector<array<int,20>> forbidden;
void add(const vector<int>& v){
 // A matched edge plus FIVE low clique vertices is another K7.
 for(int pair=0;pair<4;pair+=2)if(all_of(v.begin(),v.end(),[&](int i){return (T[i]&(3<<pair))==(3<<pair);}))return;
 array<int,6> d;copy(cnt,cnt+6,d.begin());Rec r;
 for(int j=0;j<(int)col.size();j++){int p=forbidden[j][v[0]];bool safe=__builtin_popcount((unsigned)p)<3;for(int i:v)if(forbidden[j][i]!=p)safe=true;if(safe)r.good.push_back(j);}
 G[d].push_back(move(r));nrec++;
}
void gen(int i,int left,vector<int>&v){
 if(!left){add(v);return;}if(i==20)return;
 int mask=T[i];int hi=left;for(int a=0;a<6;a++)if(mask>>a&1)hi=min(hi,degree[a]-cnt[a]);
 for(int j=0;j<=hi;j++){gen(i+1,left-j,v);if(j==hi)break;v.push_back(i);for(int a=0;a<6;a++)cnt[a]+=mask>>a&1;}
 for(int j=0;j<hi;j++){v.pop_back();for(int a=0;a<6;a++)cnt[a]-=mask>>a&1;}
}
int main(int argc,char**argv){
 for(int j=0;j<7;j++)cols[j]=atoi(argv[j+1]);for(int x=0;x<6;x++){for(int j=0;j<7;j++)if(cols[j]>>x&1)f[x]|=1<<j;degree[x]=8-__builtin_popcount((unsigned)f[x])-(x<4);}
 for(int m=0;m<64;m++)if(__builtin_popcount((unsigned)m)==3)T.push_back(m);
 color(0);for(auto &x:col){array<int,20> a;for(int i=0;i<20;i++){int p=0;for(int j=0;j<6;j++)if(T[i]>>j&1)p|=1<<x[j];a[i]=p;}forbidden.push_back(a);}
 vector<int> v;gen(0,5,v);
 for(auto &[d,list]:G){array<int,6> other;for(int a=0;a<6;a++)other[a]=degree[a]-d[a];auto it=G.find(other);if(it==G.end())continue;for(auto &x:list)for(auto &y:it->second){ncheck++;bool ok=false;size_t a=0,b=0;while(a<x.good.size()&&b<y.good.size()){if(x.good[a]==y.good[b]){ok=true;break;}if(x.good[a]<y.good[b])a++;else b++;}if(!ok)fail++;}}
 cout<<"cols";for(int x:cols)cout<<" "<<x;cout<<" assignments "<<col.size()<<" low5 multisets "<<nrec<<" ordered pairs "<<ncheck<<" fail "<<fail<<endl;
}
