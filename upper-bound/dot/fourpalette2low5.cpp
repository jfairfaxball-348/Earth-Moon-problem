#include <bits/stdc++.h>
using namespace std;
vector<int> masks,P;int w[7],minP[15];long long countS[15],badS[15];vector<int> path;long long small=0,low4bad=0,low4count=0,badshape=0;int MINLOW=999;
void test(int s){
 int n=0;for(int p:P){bool ok=true;for(int x:path)if(__builtin_popcount((unsigned)(p&x))>=3){ok=false;break;}n+=ok;}
 if(s<=9){bool cap=true;for(int x:path)if(__builtin_popcount((unsigned)x)==5)cap=false;for(int j=0;j<5;j++)if(w[j]>1)cap=false;if(cap){low4count++;int z=0;for(int p:P){if((p&96)==96)continue;bool ok=true;for(int x:path)if(__builtin_popcount((unsigned)(p&x))>=3)ok=false;z+=ok;}MINLOW=min(MINLOW,z);low4bad+=z==0;}}
 countS[s]++;minP[s]=min(minP[s],n);if(!n){badS[s]++; vector<int> d;for(auto x:path)d.push_back(__builtin_popcount((unsigned)x));sort(d.begin(),d.end());badshape+=d!=vector<int>{4,4,5};if(small++<6){cout<<"BAD "<<s;for(int x:path)cout<<" "<<x;cout<<endl;}}
}
void rec(int lo,int s,int five){
 test(s);
 for(int i=lo;i<(int)masks.size();i++){int x=masks[i],a=__builtin_popcount((unsigned)x);if(s+a>14||(five&&a==5))continue;bool ok=true;for(int j=0;j<7;j++)if((x>>j&1)&&w[j]==2)ok=false;if(!ok)continue;for(int j=0;j<7;j++)w[j]+=x>>j&1;path.push_back(x);rec(i,s+a,five+(a==5));path.pop_back();for(int j=0;j<7;j++)w[j]-=x>>j&1;}
}
int main(){for(int x=0;x<128;x++){int h=__builtin_popcount((unsigned)x);if(h>=3&&h<=5)masks.push_back(x);if(h==4)P.push_back(x);}fill(minP,minP+15,999);rec(0,0,0);for(int s=0;s<=14;s++)if(countS[s])cout<<s<<" "<<countS[s]<<" min "<<minP[s]<<" bad "<<badS[s]<<endl;cout<<"low4 "<<low4count<<" min "<<MINLOW<<" bad "<<low4bad<<" badshape "<<badshape<<endl;}

