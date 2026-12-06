#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;using U=uint32_t;
struct Quota{U a;int r;bool separator;};
int pop(U a){return __builtin_popcount(a);}
bool conn(U a,const vector<U>& N){
 if(!a)return true;
 U q=a&(-a),seen=q;
 while(q){U v=q&(-q);q^=v;U r=N[__builtin_ctz(v)]&a&~seen;seen|=r;q|=r;}
 return seen==a;
}
bool two_cut(U a,const vector<U>& N){
 if(pop(a)<4)return false;
 if(!conn(a,N))return true;
 for(U q=a;q;q&=q-1){
   U v=q&(-q);
   if(!conn(a^v,N))return true;
   for(U p=q^v;p;p&=p-1)if(!conn(a^v^(p&(-p)),N))return true;
 }
 return false;
}
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n,k,m,h;cin>>n>>m>>h>>k;assert(n<=24);
 vector<U>N(n);for(int i=0;i<m;i++){int a,b;cin>>a>>b;N[a]|=1u<<b;N[b]|=1u<<a;}
 vector<U> support(k);for(auto &s:support)cin>>s;
 vector<unsigned short> e(1u<<n);vector<Quota>Q;
 for(U A=1;A<(1u<<n);A++){
   int v=__builtin_ctz(A),w=pop(A),hi=min(w,h);U B=A&(A-1);
   e[A]=e[B]+pop(N[v]&B);
   if(w<4||e[A]+2*hi+1<6*w)continue;
   int d=6*w-e[A]-1;bool cut=false;
   if(!(d&1)&&two_cut(A,N))cut=true;
   int r=d/2+(cut?0:1);
   if(r<=hi)Q.push_back({A,r,cut});
 }
 sort(Q.begin(),Q.end(),[](const Quota&a,const Quota&b){if(a.r!=b.r)return a.r<b.r;return pop(a.a)>pop(b.a);});
 int cnt=0,c0=0,c1=0;
 for(U s:support){
    auto p=find_if(Q.begin(),Q.end(),[&](const Quota&x){return pop(s&x.a)>=x.r;});
    if(p==Q.end()){cout<<s<<" 0 0\n";cnt++;}
    else{cout<<s<<" "<<p->a<<" "<<(p->separator?2:1)<<"\n";if(p->separator)c1++;else c0++;}
 }
 cerr<<"quotas "<<Q.size()<<" density "<<c0<<" separator "<<c1<<" survivors "<<cnt<<"\n";
}
