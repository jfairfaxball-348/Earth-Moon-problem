// Exhaustive fifth-transfer screen with one-step prefix unlock masks.
#include <array>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;
using Mask=array<U,4>;
constexpr int N=193;
static void setb(Mask& a,int i){a[i>>6]|=U(1)<<(i&63);}
static bool hasa(const Mask&a,int i){return a[i>>6]>>(i&63)&1;}
static bool empty(const Mask&a){return !(a[0]|a[1]|a[2]|a[3]);}
static bool disjoint(const Mask&a,const Mask&b){return !((a[0]&b[0])|(a[1]&b[1])|(a[2]&b[2])|(a[3]&b[3]));}
static U key(const int*l,int k){U x=0;for(int j=0;j<k;++j)x=(x<<8)|U(l[j]+1);return x;}
static Mask both(const Mask&a,const Mask&b){return {a[0]&b[0],a[1]&b[1],a[2]&b[2],a[3]&b[3]};}
struct Index {
 vector<Mask> single[N];
 vector<Mask> pairs[N][N];
 unordered_map<U,vector<Mask>> more;
 // Visit each active literal obstruction whose incoming part is contained
 // in I and whose retained edges have not yet been transferred out.
 template<class F> bool visit(const Mask&T,const int*I,int n,F f) const {
  for(int a=0;a<n;++a)for(const Mask&x:single[I[a]])if(disjoint(T,x)&&f(x))return true;
  for(int a=0;a<n;++a)for(int b=a+1;b<n;++b)for(const Mask&x:pairs[I[a]][I[b]])if(disjoint(T,x)&&f(x))return true;
  if(n<3||more.empty())return false;
  for(int mask=0;mask<(1<<n);++mask){
    if(__builtin_popcount(unsigned(mask))<3)continue;
    int A[5],s=0;
    for(int i=0;i<n;++i)if(mask>>i&1)A[s++]=I[i];
    auto hit=more.find(key(A,s));
    if(hit!=more.end())for(const Mask&x:hit->second)if(disjoint(T,x)&&f(x))return true;
  }
  return false;
 }
};
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int n;if(!(cin>>n)||n!=N)return 2;
 int own[N];for(int&i:own)if(!(cin>>i)||i<0||i>1)return 2;
 int sizes[2];if(!(cin>>sizes[0]>>sizes[1])||sizes[0]<0||sizes[1]<0)return 2;
 static Index D[2];
 for(int j=0;j<2;++j)for(int i=0;i<sizes[j];++i){
  int k;if(!(cin>>k)||k<1||k>n)return 2;
  Mask b{};vector<int> in;int previous=-1;
  for(int t=0;t<k;++t){
   int e;if(!(cin>>e)||e<=previous||e>=n)return 2;
   previous=e;
   if(own[e]==j)setb(b,e);else in.push_back(e);
  }
  if(in.empty())return 2;
  if(in.size()==1)D[j].single[in[0]].push_back(b);
  else if(in.size()==2)D[j].pairs[in[0]][in[1]].push_back(b);
  else if(in.size()<=5)D[j].more[key(in.data(),in.size())].push_back(b);
 }
 U num=0,out=0,prefix=0,retest=0;
 for(int a=0;a<n-4;++a)for(int b=a+1;b<n-3;++b)for(int c=b+1;c<n-2;++c){
  int I[2][5],k[2]={0,0};Mask P{};
  for(int e:{a,b,c}){int j=1-own[e];I[j][k[j]++]=e;setb(P,e);}
  for(int d=c+1;d<n-1;++d){
   const int j=1-own[d];I[j][k[j]]=d;Mask T=P;setb(T,d);
   int k0=k[0]+(j==0),k1=k[1]+(j==1);
   ++prefix;num+=U(n-1-d);
   Mask M={~U(0),~U(0),~U(0),~U(0)};bool hit=false;
   auto hard=[&](const Mask&W){hit=true;M=both(M,W);return empty(M);};
   if(D[0].visit(T,I[0],k0,hard)||D[1].visit(T,I[1],k1,hard))continue;
   auto final=[&](int f){
    ++retest;int g=1-own[f];const int kk=g==0?k0:k1;
    I[g][kk]=f;Mask W=T;setb(W,f);
    auto accept=[](const Mask&){return true;};
    if(D[0].visit(W,I[0],k0+(g==0),accept)||D[1].visit(W,I[1],k1+(g==1),accept))return;
    ++out;cout<<a<<' '<<b<<' '<<c<<' '<<d<<' '<<f<<'\n';
   };
   if(!hit){
    for(int f=d+1;f<n;++f)final(f);
   }else{
    int slot=d>>6;
    M[slot]&= ((d&63)==63)?U(0):(~U(0)<<((d&63)+1));
    for(;slot<4;++slot)while(M[slot]){
     int bit=__builtin_ctzll(M[slot]);M[slot]&=M[slot]-1;
     int f=64*slot+bit;if(f<n)final(f);
    }
   }
  }
 }
 cerr<<num<<" enumerated; "<<out<<" unrefuted; "<<prefix<<" prefixes; "<<retest<<" full tests\n";
 return 0;
}
