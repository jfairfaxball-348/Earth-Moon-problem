// Independent exact 6-colour partition enumeration by independent-set exact cover,
// then exhaust three blocked-row bitset unions, without Gallai assumptions.
#include <bits/stdc++.h>
using namespace std; using U=uint64_t; int pc(int x){return __builtin_popcount((unsigned)x);}
int main(){for(int split:{1,2}){
 int a[11]{};for(int i=0;i<11;i++)for(int j=i+1;j<11;j++){
 bool e=(j<6&&!(i==4&&j==5))||i>=6||(i==4&&j>=6&&j<6+split)||(i==5&&j>=6+split);
 if(e){a[i]|=1<<j;a[j]|=1<<i;}}
 const int all=2047;
 bool ind[2048]{};ind[0]=true;for(int S=1;S<=all;S++){int b=S&-S;ind[S]=ind[S^b]&&!(a[__builtin_ctz((unsigned)b)]&S);}
 vector<array<int,6>> parts;array<int,6>C{};
 function<void(int,int)>rec=[&](int R,int k){if(k==6){if(!R)parts.push_back(C);return;}if(pc(R)<6-k)return;int b=R&-R;for(int S=R;S;S=(S-1)&R)if((S&b)&&ind[S]){C[k]=S;rec(R^S,k+1);}};rec(all,0);
 vector<int>rows;vector<vector<U>>blocks;int n=parts.size(),nwords=(n+63)/64;int cap[11];for(int i=0;i<11;i++)cap[i]=8-pc(a[i]);
 vector<int>C5;for(int S=0;S<=all;S++)if(pc(S)==5){bool cl=true;for(int i=0;i<11;i++)if((S>>i&1)&&pc(a[i]&S)!=4)cl=false;if(cl)C5.push_back(S);}
 for(int S=0;S<=all;S++)if(pc(S)==6){bool ok=true;for(int v=0;v<11;v++)if((S>>v&1)&&cap[v]<1)ok=false;for(int C:C5)if((S&C)==C)ok=false;if(!ok)continue;
  vector<U>bits(nwords);for(int p=0;p<n;p++){bool hit=true;for(int C:parts[p])hit&=(C&S)!=0;if(hit)bits[p/64]|=1ull<<(p%64);}rows.push_back(S);blocks.push_back(bits);}
 long long count=0,bad=0;for(unsigned i=0;i<rows.size();i++)for(unsigned j=i;j<rows.size();j++)for(unsigned k=j;k<rows.size();k++){
 int R=rows[i],S=rows[j],T=rows[k],both=(R&S)|(R&T)|(S&T),three=R&S&T;bool ok=true;
 for(int v=0;v<11;v++)if((cap[v]<2&&(both>>v&1))||(cap[v]<3&&(three>>v&1)))ok=false;
 if(!ok)continue;count++;
 for(int w=0;w<nwords;w++){U expected=(w==nwords-1&&n%64)?(1ull<<(n%64))-1:~0ull;if((blocks[i][w]|blocks[j][w]|blocks[k][w])!=expected){ok=false;break;}}
 bad+=ok;}
 cerr<<"split "<<split<<" Lparts "<<n<<" rows "<<rows.size()<<" triples "<<count<<" no6 "<<bad<<"\n";
}}
