#include <algorithm>
#include <array>
#include <bitset>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <vector>
#include <cassert>
extern "C" int em_planar_bool(int,int,const int*,int,int*);
using namespace std;
using U=uint16_t;
using A=array<U,12>;
const U ALL=4095;
int bitnum(int a,int b){if(a>b)swap(a,b);int z=0;for(int i=0;i<a;i++)z+=5-i;return z+b-a-1;}
void add(A&W,int a,int b){W[a]|=1u<<b;W[b]|=1u<<a;}
void del(A&W,int a,int b){W[a]&=~(1u<<b);W[b]&=~(1u<<a);}
bool has(const A&W,int a,int b){return W[a]>>b&1;}
bool quickK33(const A&W){
 for(int a=0;a<10;a++)for(int b=a+1;b<11;b++){
    U x=W[a]&W[b];if(__builtin_popcount(x)<3)continue;
    for(int c=b+1;c<12;c++)if(__builtin_popcount(x&W[c])>=3)return true;
 }
 return false;
}
bool planar(const A&W){
 if(quickK33(W))return false;
 int val[132],m=0;
 for(int a=0;a<11;a++)for(U w=W[a]&(~U(0)<<(a+1));w;w&=w-1){val[2*m]=a;val[2*m+1]=__builtin_ctz(w);m++;}
 int tmp=0,z=em_planar_bool(12,m,val,0,&tmp);if(z<0)throw 45;return z==1;
}
A readg6(const string&s){
 if(s.size()!=12||s[0]!='K')throw 45;
 A G={};int b=0,e=0;
 for(int j=1;j<12;j++)for(int i=0;i<j;i++,b++)if((s[1+b/6]-63)>>(5-b%6)&1){add(G,i,j);e++;}
 if(e!=30)throw 46;
 return G;
}
struct Choice{U back,miss;};
int main(int argc,char**argv){
 if(argc!=6)return 1;
 ifstream in(argv[1]);int miss=stoi(argv[2]),start=stoi(argv[3]);double seconds=stod(argv[4]);ofstream out(argv[5]);
 vector<U>D;array<int,6>a={0,1,2,3,4,5};
 do{U z=0;for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)if(miss>>bitnum(i,j)&1)z|=1<<bitnum(a[i],a[j]);D.push_back(z);}while(next_permutation(a.begin(),a.end()));
 sort(D.begin(),D.end());D.erase(unique(D.begin(),D.end()),D.end());
 vector<vector<Choice>> P(1<<15);vector<uint16_t> seen(1<<15,0);
 for(int t=0;t<1<<15;t++){
    for(U z:D)if(__builtin_popcount(z&t)<=1){
       U b=(~(z|t))&32767;
       if(seen[b]==t+1)continue;seen[b]=t+1;P[t].push_back({b,z});
    }
 }
 vector<array<int,6>> R;
 vector<U> Rm;
 for(int p=0;p<4096;p++)if(__builtin_popcount(p)==6){
    array<int,6>V;int j=0;for(int i=0;i<12;i++)if(p>>i&1)V[j++]=i;
    R.push_back(V);Rm.push_back(p);
 }
 long long rims=0,legal=0,lower=0,calls=0,tries=0;int index=0;using C=chrono::steady_clock;auto st=C::now();string s;
 auto elapsed=[&](){return chrono::duration<double>(C::now()-st).count();};
 auto report=[&](const char*state){
    cout<<state<<" index "<<index<<" visited "<<tries<<" rim "<<rims<<" legal "<<legal<<" lower_planar "<<lower<<" full_checks "<<calls<<" pattern "<<D.size()<<" seconds "<<elapsed()<<endl;
 };
 while(getline(in,s)){
    if(s[0]=='>')continue;
    if(index<start){index++;continue;}
    if(elapsed()>seconds){report("budget");return 0;}
    A T=readg6(s),B={};for(int i=0;i<12;i++)B[i]=ALL&~(T[i]|(1<<i));tries++;
    for(int k=0;k<int(R.size());k++){
       const auto &V=R[k];U rmask=Rm[k];U t=0;int bit=0;rims++;
       for(int i=0;i<6;i++)for(int j=i+1;j<6;j++,bit++)if(has(T,V[i],V[j]))t|=1<<bit;
       if(P[t].empty())continue;legal++;
       A W=B;for(int i:V)W[i]&=~rmask;
       if(!planar(W))continue;lower++;
       array<pair<int,int>,15>edges;bit=0;
       for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)edges[bit++]={V[i],V[j]};
       for(auto c:P[t]){
          A G=W;calls++;for(U z=c.back;z;z&=z-1){auto e=edges[__builtin_ctz(z)];add(G,e.first,e.second);}
          if(!planar(G))continue;
          A H=T;for(U z=c.miss;z;z&=z-1){auto e=edges[__builtin_ctz(z)];del(H,e.first,e.second);}
          assert(planar(H));
          out<<"{\"n\":12,\"catalogue_index\":"<<index<<",\"edges_part1\":[";
          for(int j=0;j<2;j++){
             if(j)out<<"],\"edges_part2\":[";
             bool z=false;const auto &X=j?G:H;
             for(int a=0;a<12;a++)for(int b=a+1;b<12;b++)if(has(X,a,b)){if(z)out<<",";z=true;out<<"["<<a<<","<<b<<"]";}
          }
          out<<"]}\n";report("planar-local");return 0;
       }
    }
    index++;
 }
 report("complete");
 return 0;
}
