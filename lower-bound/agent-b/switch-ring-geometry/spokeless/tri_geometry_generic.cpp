#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
extern "C" int em_planar_bool(int,int,const int*,int,int*);
using U=uint32_t;
int n=13;U ALL=8191;U Q[20],F[20],P[20],initial[20],bad[20],R0[20];int map0[20],rel[20],lower[20],upper[20];
long long leaves=0,tested=0,tries=0,partial=0;
bool rec(U assigned,U avail,int k){
 if(!avail){
  leaves++;
  U R[20];
  for(int u=0;u<n;u++) R[u]=ALL&~((1u<<u)|F[u]|P[u]);
  for(int u=0;u<n;u++){
   U S=R[u]&~((1u<<(u+1))-1);
   while(S){int v=__builtin_ctz(S);S&=S-1;if(__builtin_popcount(R[u]&R[v])<2)return false;}
  }
  int ed[240],ptr=0;for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if((R[u]>>v)&1){ed[ptr++]=u;ed[ptr++]=v;}
  tested++;int buffer[300];int ok=em_planar_bool(n,ptr/2,ed,0,buffer);
  if(!ok)return false;
  cout<<"SPLIT\n";for(int h=0;h<2;h++){
   U *T=h?R:P;
   for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if((T[u]>>v)&1)cout<<u<<' '<<v<<' ';
   cout<<"\n";
  }return true;
 }
 U opts[20];int b=-1,score=100000;
 for(int u=0;u<n;u++)if(!(assigned&(1u<<u))){
  U B=initial[u]&avail;
  bool eligible=lower[u]<0||(assigned&(1u<<lower[u]));
  if(eligible&&lower[u]>=0)B&=~((1u<<(map0[lower[u]]+1))-1);
  for(int i=0;i<n;i++)if((assigned>>i)&1){
   if((F[u]>>i)&1)B&=~Q[map0[i]];else B&=~bad[map0[i]];
  }
  if(!B)return false;opts[u]=B;
  if(eligible){
   int s=16*__builtin_popcount(B)-__builtin_popcount(F[u])*2-__builtin_popcount(F[u]&assigned);
   if(s<score){b=u;score=s;}
  }
 }
 if(k>=4){
  U A=assigned;
  while(A){int u=__builtin_ctz(A);A&=A-1;
   U B=A&~(F[u]|P[u]);
   while(B){int v=__builtin_ctz(B);B&=B-1;
    U RF=~(F[u]|F[v]);U P0=R0[map0[u]]&R0[map0[v]];
    int possible=__builtin_popcount(assigned&RF&~(P[u]|P[v]|(1u<<u)|(1u<<v)));
    if(possible>=2)continue;
    U Z=~assigned&ALL&RF;
    while(Z&&possible<2){int z=__builtin_ctz(Z);Z&=Z-1;possible+=bool(opts[z]&P0);}
    if(possible<2)return false;
   }
  }
 }
 U C=opts[b];
 while(C){
  int z=__builtin_ctz(C);C&=C-1;
  U old=P[b];P[b]=0;
  for(int i=0;i<n;i++)if((assigned>>i)&1&&((Q[z]>>map0[i])&1)){P[i]|=1u<<b;P[b]|=1u<<i;}
  map0[b]=z;
  if(rec(assigned|(1u<<b),avail^(1u<<z),k+1))return true;
  for(int i=0;i<n;i++)P[i]&=~(1u<<b);P[b]=old;
 }
 return false;
}
int main(int argc,char**argv){
 ifstream f(argv[1]);string l;getline(f,l);n=stoi(l);ALL=(1u<<n)-1;
 int u,v;while(f>>u>>v){F[u]|=1u<<v;F[v]|=1u<<u;}
 for(int i=0;i<n;i++){lower[i]=-1;for(int j=0;j<i;j++)if((F[i]|(1u<<i))==(F[j]|(1u<<j))||F[i]==F[j])lower[i]=j;}
 auto st=chrono::steady_clock::now();int secs=atoi(argv[2]);long long start=argc>3?atoll(argv[3]):0, serial=0;
 while(getline(cin,l)){
  if(l.empty()||l[0]!=n+63)continue;
  if(serial++<start)continue;
  if(chrono::duration<double>(chrono::steady_clock::now()-st).count()>secs){cerr<<"TIMEOUT "<<tries<<" "<<leaves<<" "<<tested<<endl;return 3;}
  for(int i=0;i<n;i++){Q[i]=0;P[i]=0;initial[i]=0;}
  int k=0;
  for(int u=1;u<n;u++)for(int v=0;v<u;v++,k++)if(((l[1+k/6]-63)>>(5-k%6))&1){Q[u]|=1u<<v;Q[v]|=1u<<u;}
  for(int u=0;u<n;u++)for(int z=0;z<n;z++)if(__builtin_popcount(Q[z])+__builtin_popcount(F[u])<=n-4)initial[u]|=1u<<z;
  for(int i=0;i<n;i++)R0[i]=ALL&~(Q[i]|(1u<<i));
  for(int i=0;i<n;i++){bad[i]=0;for(int j=0;j<n;j++)if((R0[i]>>j)&1&&__builtin_popcount(R0[i]&R0[j])<2)bad[i]|=1u<<j;}
  tries++;
  if(rec(0,ALL,0)){cerr<<"SAT "<<tries<<" "<<leaves<<" "<<tested<<endl;return 0;}
  if(tries%2000==0)cerr<<tries<<" "<<leaves<<" "<<tested<<endl;
 }
 cerr<<"COMPLETE "<<tries<<" "<<leaves<<" "<<tested<<endl;
}
