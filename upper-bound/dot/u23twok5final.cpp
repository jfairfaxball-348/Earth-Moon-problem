#include<bits/stdc++.h>
using namespace std;
int cols[7],row[6],d[6],colour[6];vector<array<int,3>> typ;vector<array<int,6>> assignments;
vector<array<int,20>> signatures;vector<int> path;int degs[6];long long mults=0,pairs=0,fail=0;
struct Rec{array<int,5> types;vector<uint64_t> bad;};map<int,vector<Rec>> groups;
int key(const int *x){int n=0,m=1;for(int a=0;a<6;a++){n+=x[a]*m;m*=9;}return n;}
void colgen(int a){if(a==6){array<int,6>x;copy(colour,colour+6,x.begin());assignments.push_back(x);return;}for(int p=0;p<7;p++)if(!(row[a]>>p&1)&&(a>=4||a%2==0||colour[a-1]!=p)){colour[a]=p;colgen(a+1);}}
void finish(){
 // no matched pair adjacent to all five low vertices; would be extra K7.
 for(int x=0;x<4;x+=2){bool all=true;for(int t:path){auto v=typ[t];if(find(v.begin(),v.end(),x)==v.end()||find(v.begin(),v.end(),x+1)==v.end())all=false;}if(all)return;}
 mults++;Rec r;copy(path.begin(),path.end(),r.types.begin());r.bad.resize((assignments.size()+63)/64);
 for(int i=0;i<(int)assignments.size();i++){int mask=signatures[i][path[0]];if(__builtin_popcount((unsigned)mask)!=3)continue;bool same=true;for(int j=1;j<5;j++)if(signatures[i][path[j]]!=mask)same=false;if(same)r.bad[i/64]|=1ull<<(i%64);}
 groups[key(degs)].push_back(move(r));
}
void gen(int lo,int n){if(n==5){finish();return;}for(int t=lo;t<20;t++){auto [x,y,z]=typ[t];if(degs[x]==min(5,d[x])||degs[y]==min(5,d[y])||degs[z]==min(5,d[z]))continue;degs[x]++;degs[y]++;degs[z]++;path.push_back(t);gen(t,n+1);path.pop_back();degs[x]--;degs[y]--;degs[z]--;}}
int main(int argc,char**argv){
 for(int i=0;i<7;i++)cols[i]=atoi(argv[i+1]);for(int x=0;x<6;x++){for(int p=0;p<7;p++)if(cols[p]>>x&1)row[x]|=1<<p;d[x]=8-__builtin_popcount((unsigned)row[x])-(x<4);}
 for(int x=0;x<6;x++)for(int y=x+1;y<6;y++)for(int z=y+1;z<6;z++)typ.push_back({x,y,z});
 colgen(0);for(auto &c:assignments){array<int,20> m;for(int t=0;t<20;t++){auto [x,y,z]=typ[t];m[t]=(1<<c[x])|(1<<c[y])|(1<<c[z]);}signatures.push_back(m);}
 gen(0,0);int totalkey=key(d);
 for(auto &[k,list]:groups){auto it=groups.find(totalkey-k);if(it==groups.end())continue;for(auto &a:list)for(auto &b:it->second){pairs++;bool ok=false;for(int i=0;i<(int)a.bad.size();i++){uint64_t mask=(i+1==(int)a.bad.size()&&assignments.size()%64)?((1ull<<(assignments.size()%64))-1):~0ull;if((a.bad[i]|b.bad[i])!=mask){ok=true;break;}}if(!ok)fail++;}}
 cout<<"cols";for(int x:cols)cout<<" "<<x;cout<<" assignments "<<assignments.size()<<" low5 multisets "<<mults<<" ordered pairs "<<pairs<<" fail "<<fail<<endl;
}
