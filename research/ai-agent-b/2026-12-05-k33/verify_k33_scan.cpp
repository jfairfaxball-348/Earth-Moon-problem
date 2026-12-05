#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
#include <algorithm>
struct Col {
  uint64_t m[2]; int v[32];
};
int main(){
 int w[6],n[3];
 while(std::cin>>w[0]){
  for(int i=1;i<6;i++)std::cin>>w[i];
  std::vector<Col> R[3];
  for(int i=0;i<3;i++){
   std::cin>>n[i]; R[i].resize(n[i]);
   for(auto &q:R[i]){for(auto &x:q.m)std::cin>>x; for(int &x:q.v)std::cin>>x;}
  }
  struct Test{int a,b,c,tf,eu;};
  std::vector<Test>T;
  for(int t=63;t>0;t--){
   int W=0,E=0;
   for(int i=0;i<6;i++)if(t>>i&1){W+=w[i];E+=6*w[i]-w[i]*(w[i]-1)/2;}
   if(W<3)continue;
   int z=2*(t&7);T.push_back({z+((t>>3)&1),z+((t>>4)&1),z+((t>>5)&1),8-4*W,12-E});
  }
  uint64_t all=0,proper=0,geometry=0,left=0;
  for(int j=0;j<n[1];j++){
   for(int k=(w[4]==w[5]?j:0);k<n[2];k++){
    Col &Y=R[1][j],&Z=R[2][k];
    uint64_t l=Y.m[0]&Z.m[0],h=Y.m[1]&Z.m[1];
    int I=w[3]==w[4]?j+1:n[0];
    for(int i=0;i<I;i++){
     Col &X=R[0][i];all++;
     if((l&X.m[0])||(h&X.m[1])){proper++;continue;}
     bool ok=std::all_of(T.begin(),T.end(),[&](Test t){return X.v[t.a]+Y.v[t.b]+Z.v[t.c]>=t.tf && X.v[16+t.a]+Y.v[16+t.b]+Z.v[16+t.c]>=t.eu;});
     if(ok){left++;std::cout<<"X "<<i<<" "<<j<<" "<<k<<"\n";}else geometry++;
    }
   }
  }
  std::cout<<"C "<<all<<" "<<proper<<" "<<geometry<<" "<<left<<"\n";
 }
}
