#include <bits/stdc++.h>
using namespace std;
int cols[7], w[6], row[6], need[6],used[6]; vector<int> opts;
long long profiles=0,nopair=0,withsix=0,iso=0,cap=0,hard=0,specialfail=0; long long mandatory[15]={}; map<int,long long> ct,fail; long long edgecount[16]={};
bool possible(vector<pair<int,int>>&e,int k, int rem){
 if(!rem){for(int a=0;a<6;a++)if(used[a]<need[a])return false;return true;}if(k==(int)e.size())return false;
 int sm=0; for(int a=0;a<6;a++)sm+=w[a]; if(sm<2*rem)return false;
 auto [a,b]=e[k];int m=min({w[a],w[b],rem});
 for(int j=m;j>=0;j--){w[a]-=j;w[b]-=j;used[a]+=j;used[b]+=j;if(possible(e,k+1,rem-j)){w[a]+=j;w[b]+=j;used[a]-=j;used[b]-=j;return true;}w[a]+=j;w[b]+=j;used[a]-=j;used[b]-=j;}
 return false;
}
void finish(int sum){
 if(sum<11)return;int n5=0;for(int a=0;a<6;a++)n5+=w[a]==5;if(n5>1)return;
 profiles++;ct[sum]++;
 int usable=0,must=127;for(int p=0;p<7;p++)for(int q=p+1;q<7;q++)if(!(cols[p]&cols[q])){usable|=(1<<p)|(1<<q);must&=(1<<p)|(1<<q);}
 if(!usable)nopair++;
 for(int a=0;a<6;a++){row[a]=0;for(int p=0;p<7;p++)if(cols[p]>>a&1)row[a]|=1<<p;}
 vector<pair<int,int>> bad;for(int a=0;a<6;a++)for(int b=a+1;b<6;b++)if(!(usable&~(row[a]|row[b])))bad.emplace_back(a,b);
 edgecount[bad.size()]++; int incident=0;for(auto [a,b]:bad)incident|=(1<<a)|(1<<b);
 for(int p=0;p<7;p++)if((must>>p&1)&&__builtin_popcount((unsigned)cols[p])<2){
 mandatory[sum]++; if(sum==13){bool ok=false;for(int a=0;a<6;a++)if(!(incident>>a&1)&&(w[a]<=2||(w[a]<=3&&!(cols[p]>>a&1))))ok=true;if(!ok)specialfail++;}break;}

 int old[6];copy(w,w+6,old);for(int i=0;i<6;i++){need[i]=max(0,4-w[i]);used[i]=0;w[i]=min(5,8-w[i]);}
 int m=0;for(auto [a,b]:bad)m|=(1<<a)|(1<<b); bool x=false;int sm=0;for(int i=0;i<6;i++){if(m>>i&1)sm+=w[i];else if(need[i])x=true;}if(x)iso++;else if(sm<12)cap++;else hard++;
 if(possible(bad,0,6)){if(withsix<8){cout<<"BAD sum "<<sum<<" cols";for(auto x:cols)cout<<" "<<x;cout<<" bad";for(auto [a,b]:bad)cout<<" "<<a<<b;cout<<endl;}withsix++;fail[sum]++;}
 copy(old,old+6,w);
}
void gen(int p,int lo,int sum){
 if(sum+2*(7-p)<11)return;
 if(p==7){finish(sum);return;}
 for(int i=lo;i<(int)opts.size();i++){int m=opts[i];bool ok=true;for(int a=0;a<6;a++)if((m>>a&1)&&w[a]==5)ok=false;if(!ok)continue;for(int a=0;a<6;a++)w[a]+=m>>a&1;cols[p]=m;gen(p+1,i,sum+__builtin_popcount((unsigned)m));for(int a=0;a<6;a++)w[a]-=m>>a&1;}
}
int main(){for(int i=1;i<64;i++)if(__builtin_popcount((unsigned)i)<=2)opts.push_back(i);gen(0,0,0);cout<<"profiles "<<profiles<<" nopair "<<nopair<<" withsix "<<withsix<<" iso "<<iso<<" cap "<<cap<<" hard "<<hard<<" specialfail "<<specialfail<<endl;for(auto [s,n]:ct)cout<<s<<" "<<n<<" failed "<<fail[s]<<" mandatory "<<mandatory[s]<<endl;for(int i=0;i<16;i++)if(edgecount[i])cout<<"bad edges "<<i<<" "<<edgecount[i]<<endl;}
