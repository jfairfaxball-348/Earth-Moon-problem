#include <fstream>
#include <iostream>
#include <vector>
using namespace std;
struct S{unsigned a,b,c;unsigned long long w;};
int main(){vector<S> r[2];S z{};for(int i=0;i<2;i++){ifstream f("right"+to_string(i));while(f>>z.a>>z.b>>z.c>>z.w)r[i].push_back(z);}
ifstream f("left");int i;unsigned long long good=0;
while(f>>i>>z.a>>z.b>>z.c>>z.w) {
 unsigned long long q=0;
 for(const auto &t:r[i]){
  unsigned a=z.a&~t.a,b=z.b&~t.b,c=z.c&~t.c;
  if(a&&b&&c&&__builtin_popcount(a|b)>1&&__builtin_popcount(a|c)>1&&__builtin_popcount(b|c)>1&&__builtin_popcount(a|b|c)>2)q+=t.w;
 }
 good+=q*z.w;
}
cout<<good<<" labelled extensions, "<<good/2<<" partitions\n";}
