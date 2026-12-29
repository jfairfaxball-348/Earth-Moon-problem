#include<bits/stdc++.h>
using namespace std;
int k,s,cols[7],w[6],F[6],mate[6],rowdeg[6],countS=0,fail=0,no3=0;
int pa[6];
bool triple(int P){
 vector<pair<int,int>> comp;vector<vector<pair<int,int>>> options;
 for(int a=0;a<6;a++){int b=mate[a];if(b>=0&&b<a)continue;comp.emplace_back(a,b);vector<pair<int,int>> v;
 for(int p=0;p<7;p++)if((P>>p&1)&&!(F[a]>>p&1)){if(b<0)v.emplace_back(p,-1);else for(int q=0;q<7;q++)if(q!=p&&(P>>q&1)&&!(F[b]>>q&1))v.emplace_back(p,q);}
 if(v.empty())return false;options.push_back(move(v));}
 // For a selected p minimize total low coverage independently per matching component.
 for(int p=0;p<7;p++)if(P>>p&1){
 int sm=2-__builtin_popcount((unsigned)cols[p]);
 for(int i=0;i<(int)comp.size();i++){auto [a,b]=comp[i];int m=99;for(auto [x,y]:options[i]){int z=(x==p?rowdeg[a]:0)+(b>=0&&y==p?rowdeg[b]:0);m=min(m,z);}sm+=m;}
 if(sm<=4)return true;}
 return false;
}
void test(int sum){
 if(sum!=s)return;countS++;for(int a=0;a<6;a++){F[a]=0;for(int p=0;p<7;p++)if(cols[p]>>a&1)F[a]|=1<<p;rowdeg[a]=8-w[a]-(mate[a]>=0);}
 for(int P=0;P<128;P++)if(__builtin_popcount((unsigned)P)==3&&triple(P))return;
 fail++;cout<<"FAIL";for(int x:cols)cout<<" "<<x;cout<<endl;
}
void row(int a,int sum,int five){
 if(sum+5*(6-a)<s||sum>s)return;if(a==6){test(sum);return;}
 int old[7];copy(cols,cols+7,old);for(int m=0;m<128;m++){int d=__builtin_popcount((unsigned)m);if(d>5||(d==5&&five)||sum+d>s)continue;bool ok=true;for(int i=0;i<7;i++)if(m>>i&1){if(__builtin_popcount((unsigned)old[i])==2)ok=false;if(i<6&&old[i]==old[i+1]&&!(m>>(i+1)&1))ok=false;}if(!ok)continue;for(int i=0;i<7;i++)cols[i]=old[i]|(((m>>i)&1)<<a);sort(cols,cols+7);w[a]=d;row(a+1,sum+d,five+(d==5));}copy(old,old+7,cols);
}
int main(int argc,char**argv){k=atoi(argv[1]);s=16-k;for(int a=0;a<6;a++)mate[a]=a<2*k?a^1:-1;row(0,0,0);cout<<k<<" "<<s<<" profiles "<<countS<<" fail "<<fail<<endl;}
