#include <dlfcn.h>
#include <cstdint>
#include <iostream>
#include <vector>
using F = int(*)(int,int,const int*,int,int*);
struct Edge{int u,v,b;};
int main(int argc,char**argv){
 if(argc!=2)return 2;
 auto h=dlopen(argv[1],RTLD_NOW);if(!h)return 2;
 F f=reinterpret_cast<F>(dlsym(h,"em_planar_bool"));if(!f)return 2;
 std::ios::sync_with_stdio(false);std::cin.tie(nullptr);
 int n,m,k;std::uint64_t count;
 if(!(std::cin>>n>>m>>k>>count)||n!=38||m!=193||k<1||k>8)return 2;
 std::vector<Edge>E(m);
 for(auto&a:E)if(!(std::cin>>a.u>>a.v>>a.b)||a.u<0||a.u>=a.v||a.v>=n||a.b<0||a.b>1)return 2;
 std::vector<int> v[2];for(auto& W:v)W.reserve(2*m);
 for(std::uint64_t c=0;c<count;++c){
   int last=-1,z=0;int A[8]{};
   for(int i=0;i<k;++i){int u;if(!(std::cin>>u)||u<=last||u>=m)return 2;last=u;A[i]=u;}
   for(auto& W:v)W.clear();
   for(int i=0;i<m;++i){unsigned b=E[i].b;
      if(z<k&&A[z]==i){b^=1;++z;}
      v[b].push_back(E[i].u);v[b].push_back(E[i].v);
   }
   int out=0;for(auto& W:v)if(f(n,W.size()/2,W.data(),0,&out)!=1){std::cerr<<"nonplanar or error at "<<c<<"\n";return 3;}
   if((c+1)%50000==0)std::cerr<<(c+1)<<" independent Boyer-Myrvold assignments\n";
 }
 int trailing;if(std::cin>>trailing)return 4;
 std::cout<<"verified "<<count<<" planar pairs with Boyer-Myrvold\n";
}
