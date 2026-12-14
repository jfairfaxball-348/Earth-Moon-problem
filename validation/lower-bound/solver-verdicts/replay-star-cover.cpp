#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using U=uint64_t;
int main(){
 int n,k,r; if(!(std::cin>>n>>k>>r)||n>63||k>63||k<1)return 2;
 if(r<0||r>12||n<9)return 2;
 std::vector<std::vector<U>> collision(n,std::vector<U>(n));
 for(int i=0;i<k;i++){
   std::vector<int> w(n);
   for(int &c:w)if(!(std::cin>>c)||c<0||c>=9)return 2;
   for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)
      if(w[u]==w[v])collision[u][v]|=U(1)<<i;
 }
 const U all=(U(1)<<k)-1;
 std::unordered_map<U,U> one;
 std::vector<int> chosen;
 uint64_t supports=0;
 // Enumerate increasing nine-tuples. Surviving bits are exactly the
 // palette words having no equal-colour pair among the chosen labels.
 auto enum9=[&](auto &go,int next,U survived,U a)->void{
   int need=9-int(chosen.size());
   if(!need){supports++;one.try_emplace(survived,a);return;}
   for(int u=next;u+need<=n;u++){
     U h=survived;for(int v:chosen)h&=~collision[v][u];
     if(!h)continue;
     chosen.push_back(u);go(go,u+1,h,a|(U(1)<<u));chosen.pop_back();
   }
 };
 enum9(enum9,0,all,0);
 std::vector<U> p,sets[63];
 for(auto [a,b]:one)p.push_back(a);
 std::sort(p.begin(),p.end(),[](U x,U y){int a=std::popcount(x),b=std::popcount(y);return a!=b?a>b:x<y;});
 // A set contained in another set cannot help when the budget is "at most".
 std::vector<U> top;
 for(U a:p){bool sub=false;for(U b:top)if((a&b)==a){sub=true;break;}if(!sub)top.push_back(a);}
 for(U a:top)for(U t=a;t;t&=t-1)sets[std::countr_zero(t)].push_back(a);
 std::cout<<"rainbow supports "<<supports<<" masks "<<p.size()<<" maximal "<<top.size()<<std::endl;
 if(top.empty())return 2;
 std::unordered_set<U> memo[14];std::vector<U> sol;uint64_t calls=0;
 auto go=[&](auto &f,U todo,int m)->bool{
   calls++;
   if(!todo)return true;if(!m)return false;
   if(memo[m].contains(todo))return false;
   int max=0;
   for(U z:top){max=std::max(max,std::popcount(z&todo));if(max==std::popcount(todo))break;}
   if(max*m<std::popcount(todo)){memo[m].insert(todo);return false;}
   int i=-1;
   for(U t=todo;t;t&=t-1){int a=std::countr_zero(t);if(i<0||sets[a].size()<sets[i].size())i=a;}
   for(U a:sets[i])if(f(f,todo&~a,m-1)){sol.push_back(a);return true;}
   memo[m].insert(todo);return false;
 };
 bool yes=go(go,all,r);
 std::cout<<(yes?"COVER":"NO COVER")<<" calls "<<calls<<'\n';
 if(yes)for(U a:sol){U z=one[a];for(int i=0;i<n;i++)if((z>>i)&1)std::cout<<i<<' ';std::cout<<'\n';}
 return 0;
}
