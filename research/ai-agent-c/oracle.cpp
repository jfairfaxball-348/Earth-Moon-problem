#define main heuristic_main
#include "search.cpp"
#undef main
extern "C" void init(int N,int M,const int*uv){n=N;m=M;E.clear();for(int i=0;i<M;i++)E.emplace_back(uv[2*i],uv[2*i+1]);}
extern "C" int witness(const int* colors,int page,int* out){vector<int>s(colors,colors+m);auto k=obstruction(s,page);copy(k.begin(),k.end(),out);return k.size();}
