#include <array>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
int main(int argc,char**argv){
 if(argc!=6)return 2;
 int w[4];for(int i=0;i<4;i++)w[i]=std::stoi(argv[i+1]);
 std::vector<int> v[4];
 v[0]={(1<<w[0])-1};
 int hues=std::stoi(argv[5]);
 for(int i=1;i<4;i++)for(int m=0;m<(1<<hues);m++)if(__builtin_popcount((unsigned)m)==w[i])v[i].push_back(m);
 std::array<unsigned char,262144> seen={};
 const int a=v[0][0];
 for(int b:v[1])for(int c:v[2])for(int d:v[3]){
  int z=0;
  for(int x:{a&b,a&c,a&d,b&c,b&d,c&d})z=8*z+__builtin_popcount((unsigned)x);
  seen[z]=1;
 }
 for(int i=0;i<(int)seen.size();i++)if(seen[i]){
  int q=i;int x[6];for(int j=5;j>=0;j--){x[j]=q%8;q/=8;}
  for(int j=0;j<6;j++)std::cout<<x[j];std::cout<<"\n";
 }
}
