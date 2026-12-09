#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using U=uint64_t;
int id[9][9],cl[512],L[512],nb[9],d[9],p[9],sizeM[512];
bool stable[512],completeM[512];
bool edge(U g,int i,int j){return (g>>id[i][j])&1;}
U add(U g,int n,int M){for(int i=0;i<n;i++)if(M>>i&1)g|=1ull<<id[i][n];return g;}
void degrees(U g,int n){for(int i=0;i<n;i++)d[i]=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++)if(edge(g,i,j))d[i]++,d[j]++;}
U canonical(U g,int n){
 degrees(g,n);
 for(int i=0;i<n;i++)p[i]=i;
 sort(p,p+n,[](int a,int b){return d[a]<d[b]||(d[a]==d[b]&&a<b);});
 // All permutations preserving degree order are considered, independently within classes.
 vector<pair<int,int>> B;
 for(int i=0,j;i<n;i=j){j=i+1;while(j<n&&d[p[j]]==d[p[i]])j++;B.push_back({i,j});}
 U best=~0ull;
 auto go=[&](auto&& go,int k)->void {
   if(k==(int)B.size()){
    U Q=0;for(int j=1;j<n;j++)for(int i=0;i<j;i++)if(edge(g,p[i],p[j]))Q|=1ull<<id[i][j];
    best=min(best,Q);return;
   }
   auto [i,j]=B[k];do{go(go,k+1);}while(next_permutation(p+i,p+j));
 };go(go,0);return best;
}
bool affordable(U g,int n,int z){
 degrees(g,n);
 for(int i=0;i<n;i++){d[i]+=2+(i==z);nb[i]=0;}
 for(int j=1;j<n;j++)for(int i=0;i<j;i++){
  if(edge(g,i,j))nb[i]|=1<<j,nb[j]|=1<<i;
  else if(d[i]+d[j]>11)return false;
 }
 stable[0]=completeM[0]=true;cl[0]=0;L[0]=0;
 for(int M=1;M<(1<<n);M++){
  int i=__builtin_ctz(unsigned(M)),R=M^(1<<i);
  L[M]=L[R]+d[i];
  stable[M]=stable[R]&&!(R&nb[i]);
  if(stable[M]&&L[M]>11)return false;
  completeM[M]=completeM[R]&&!(R&~nb[i]);
  if(completeM[M]) {
   cl[M]=sizeM[M];if(cl[M]>5)return false;
  }else{
   int mx=0;
   for(int Z=M;Z;Z&=Z-1)mx=max(mx,cl[M^(Z&-Z)]);
   cl[M]=mx;
  }
  if(L[M]>11*cl[M])return false;
 }
 return true;
}
int main(){
 for(int j=1;j<9;j++)for(int i=0;i<j;i++)id[i][j]=id[j][i]=j*(j-1)/2+i;
 for(int i=0;i<512;i++)sizeM[i]=__builtin_popcount(unsigned(i));
 set<U> P{0},Q;
 for(int n=1;n<8;n++){
  for(U g:P)for(int t=0;t<(1<<n);t++)Q.insert(canonical(add(g,n,t),n+1));
  P.swap(Q);Q.clear();cout<<"unlabelled "<<n+1<<" "<<P.size()<<endl;
 }
 assert(P.size()==12346);
 long long W=0,A=0,afterA=0,AC=0,E1=0;
 for(U g:P){
  if(affordable(g,8,-1)){
   AC++;
   for(int j=0;j<256;j++){
    A++;
    if(affordable(add(g,8,j),9,8)){E1++;cout<<"proper model "<<g<<" "<<j<<endl;}
   }
  }
  for(int j=0;j<256;j++){
   W++;
   if(affordable(add(g,8,j),9,-1)){
    afterA++;
    U F=add(g,8,j);degrees(F,9);
    int S=0;
    for(int u=0;u<9;u++){
     assert(d[u]==3||d[u]==4);
     if(d[u]==3)S|=1<<u;
    }
    assert(sizeM[S]==4);
    for(int b=1;b<9;b++)for(int a=0;a<b;a++)assert(edge(F,a,b)==((S>>a&1)==(S>>b&1)));
    cout<<"whole model "<<g<<" "<<j<<endl;
   }
  }
 }
 cout<<"A classes "<<AC<<" proper checks "<<A<<" survivors "<<E1<<" whole checks "<<W<<" survivors "<<afterA<<endl;
 assert(AC==9&&A==2304&&E1==0&&W==3160576&&afterA==3);
}
