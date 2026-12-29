#include<bits/stdc++.h>
using namespace std;using U=uint64_t;int pc[256],dz[8],w[8],base[4],xtra[3],cb;set<array<int,4>>flags;set<array<int,7>>profiles;
void rec(int a,int sum,int five){
 if(sum>cb||sum+2*(8-a)+3*(8-a)<cb)return;
 if(a==8){if(sum!=cb)return;array<int,7>v;copy(base,base+4,v.begin());copy(xtra,xtra+3,v.begin()+4);sort(v.begin(),v.end());profiles.insert(v);return;}
 int old[3];copy(xtra,xtra+3,old);int s=0;for(int b:base)s+=b>>a&1;
 for(int m=0;m<8;m++){int W=s+pc[m];if(W>5||five+(W==5)>1||W+dz[a]>8)continue;bool ok=true;
 for(int j=0;j<3;j++)if(m>>j&1){if(pc[old[j]]==2)ok=false;if(j<2&&old[j]==old[j+1]&&!(m>>(j+1)&1))ok=false;}
 if(!ok)continue;for(int j=0;j<3;j++)xtra[j]=old[j]|(((m>>j)&1)<<a);sort(xtra,xtra+3);rec(a+1,sum+W,five+(W==5));}
 copy(old,old+3,xtra);
}
int main(){for(int i=0;i<256;i++)pc[i]=__builtin_popcount((unsigned)i);unsigned g;int n;long long nt=0,nj=0;while(cin>>g>>n){flags.clear();profiles.clear();fill(dz,dz+8,0);int k=0;cb=24-__builtin_popcount(g);for(int a=0;a<8;a++)for(int b=a+1;b<8;b++,k++)if(g>>k&1){dz[a]++;dz[b]++;}
 for(int i=0;i<n;i++){array<int,4>q;for(int&v:q)cin>>v;flags.insert(q);}
 for(auto q:flags){copy(q.begin(),q.end(),base);fill(xtra,xtra+3,0);rec(0,0,0);}
 long long jobs=0;for(auto v:profiles){bool safe=false;for(int P=0;P<128;P++)if(pc[P]==4){array<int,4>q;int a=0;for(int j=0;j<7;j++)if(P>>j&1)q[a++]=v[j];if(flags.count(q))continue;bool ok=true;for(int y=0;y<8;y++){int k=0;for(int t:q)k+=t>>y&1;if(k>2)ok=false;}if(ok){safe=true;break;}}if(!safe){jobs++;cout<<"JOB "<<g<<" "<<cb;for(int x:v)cout<<" "<<x;cout<<'\n';}}
 cout<<"GRAPH "<<g<<" cb "<<cb<<" risk "<<flags.size()<<" profiles "<<profiles.size()<<" jobs "<<jobs<<endl;nt+=profiles.size();nj+=jobs;
 }cout<<"TOTAL "<<nt<<" "<<nj<<endl;}
