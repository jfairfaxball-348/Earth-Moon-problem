#include <bits/stdc++.h>
using namespace std;
int k,S[3], s,own[29],w[29], pv[29];unsigned N[29],avail[29];unsigned long long flat[29][9];
unordered_map<unsigned long long,unsigned long long> result;
void rec(unsigned U, unsigned long long m){
 if(!U){unsigned long long key=m;for(int i=0;i<s;i++)key|=(unsigned long long)w[S[i]]<<(9*k+4*i);result[key]++;return;}
 int x=-1,b=10;
 for(unsigned A=U;A;A&=A-1){int v=__builtin_ctz(A);int z=__builtin_popcount(avail[v]);if(z<b){b=z;x=v;if(b<=1)break;}}
 if(b==0)return;
 U^=1u<<x;
 for(unsigned A=avail[x];A;A&=A-1){
  unsigned a=A&-A,T=0;int c=__builtin_ctz(a);w[x]=c;
  for(unsigned H=N[x]&U;H;H&=H-1){int v=__builtin_ctz(H);if(avail[v]&a)avail[v]^=a,T|=1u<<v;}
  rec(U,m|flat[x][c]);
  for(;T;T&=T-1)avail[__builtin_ctz(T)]^=a;
 }
}
int main(){unsigned U;cin>>k>>s>>U;for(int i=0;i<s;i++)cin>>S[i];for(int i=0;i<29;i++){
 cin>>N[i]>>avail[i]>>own[i]>>pv[i];
 for(int c=0;c<9;c++)for(int j=0;j<k;j++)if(own[i]>>j&1)flat[i][c]|=1ull<<(9*j+c);
}
unsigned long long m=0;
for(int i=0;i<29;i++)if(pv[i]>=0){
 int c=pv[i];w[i]=c;m|=flat[i][c];
 for(unsigned Q=N[i]&U;Q;Q&=Q-1)avail[__builtin_ctz(Q)]&=~(1u<<c);
}
rec(U,m);
for(auto [key,v]:result){for(int j=0;j<s;j++)cout<<((key>>(9*k+4*j))&15)<<" ";for(int j=0;j<k;j++)cout<<((key>>(9*j))&511)<<" ";cout<<v<<"\n";}
}
