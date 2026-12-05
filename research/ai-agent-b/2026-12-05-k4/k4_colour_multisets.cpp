#include <array>
#include <iostream>
#include <set>
#include <utility>
using A=std::array<int,4>;using P=std::array<int,6>;
std::set<std::pair<A,P>> keys;
int low=3,high=5;
void gen(int s,int left,A w,P p){
 if(s==16){
  if(left)return;
  if(w[0]<low||w[3]>high||w[0]>w[1]||w[1]>w[2]||w[2]>w[3])return;
  keys.emplace(w,p);return;
 }
 for(int i=0;i<=left;i++){
  gen(s+1,left-i,w,p);
  for(int j=0;j<4;j++)if(s>>j&1)w[j]++;
  int z=0;
  for(int j=0;j<4;j++)for(int k=j+1;k<4;k++,z++)if((s>>j&1)&&(s>>k&1))p[z]++;
 }
}
int main(int argc,char**argv){
 if(argc>1){low=1;high=7;}
 gen(0,9,{},{});
 for(auto &x:keys){for(int j:x.first)std::cout<<j;std::cout<<" ";for(int j:x.second)std::cout<<j;std::cout<<"\n";}
}
