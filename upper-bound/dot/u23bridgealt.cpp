#include<bits/stdc++.h>
using namespace std;int C[7],F[6],cap[6],c[6],rem[6];vector<int>T;vector<vector<int>> sig;vector<bool> bad;int ncolor;
void color(int a){if(a==6){ncolor++;for(int i=0;i<20;i++)if(!bad[i]){int p=0;for(int x=0;x<6;x++)if(T[i]>>x&1)p|=1<<c[x];if(__builtin_popcount((unsigned)p)!=3)bad[i]=true;else sig[i].push_back(p);}return;}for(int p=0;p<7;p++)if(!(F[a]>>p&1)&&(a%2==0||c[a-1]!=p)){c[a]=p;color(a+1);}}
bool fill(const vector<int>&v,int i,int n){if(!n)return true;for(int j=i;j<(int)v.size();j++){int m=T[v[j]];bool ok=true;for(int x=0;x<6;x++)if((m>>x&1)&&!rem[x])ok=false;if(!ok)continue;for(int x=0;x<6;x++)rem[x]-=m>>x&1;if(fill(v,j,n-1))return true;for(int x=0;x<6;x++)rem[x]+=m>>x&1;}return false;}
int main(){string label;int total=0,fail=0;while(cin>>label){if(label!="PROFILE")return 2;for(int j=0;j<7;j++)cin>>C[j];for(int x=0;x<6;x++){F[x]=0;for(int p=0;p<7;p++)if(C[p]>>x&1)F[x]|=1<<p;cap[x]=min(5,7-__builtin_popcount((unsigned)F[x]));}
 T.clear();for(int m=0;m<64;m++)if(__builtin_popcount((unsigned)m)==3)T.push_back(m);
 sig.assign(20,{});bad.assign(20,false);ncolor=0;color(0);map<vector<int>,vector<int>> G;for(int i=0;i<20;i++)if(!bad[i])G[sig[i]].push_back(i);bool wrong=false;for(auto &[v,types]:G){copy(cap,cap+6,rem);if(fill(types,0,4))wrong=true;}
 total++;fail+=wrong;cout<<"PROFILE";for(int i:C)cout<<" "<<i;cout<<" colourings "<<ncolor<<" classes "<<G.size()<<" fail "<<wrong<<endl;}
 cout<<"total "<<total<<" fail "<<fail<<endl;}
