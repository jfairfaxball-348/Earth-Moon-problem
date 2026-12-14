#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
using T=array<int,3>;
using U=uint32_t;
mt19937 R(107101);
int n,x,a,b,quiet,v0;
struct Map{
 vector<T> F;vector<U>A;
 Map():A(n,0){}
 void link(int a,int b){A[a]|=1u<<b;A[b]|=1u<<a;}
 void cut(int a,int b){A[a]^=1u<<b;A[b]^=1u<<a;}
 bool has(int a,int b){return (A[a]>>b)&1;}
 void add(T t){F.push_back(t);for(int j=0;j<3;j++)link(t[j],t[(j+1)%3]);}
 void put(int v,int i){auto t=F[i];F[i]={v,t[0],t[1]};add({v,t[1],t[2]});add({v,t[2],t[0]});link(v,t[0]);link(v,t[1]);}
};
int other(T t,int a,int b){int u=-1;for(int v:t)if(v!=a&&v!=b){if(u>=0)return -1;u=v;}return u;}
int score(Map&f,Map&g){
 U ALL=(1u<<n)-1;int s=0; U H[24];
 for(int i=0;i<n;i++)H[i]=ALL&~(f.A[i]|g.A[i]|(1u<<i));
 if((H[a]>>b)&1)s+=4;
 for(int i=0;i<n;i++){
  U A=H[i]&~((1u<<(i+1))-1);
  while(A){int j=__builtin_ctz(A);A&=A-1;s+=__builtin_popcount(A&H[j]);}
 }
 return s;
}
Map small(){
 Map f;vector<int>V;for(int i=0;i<n;i++)if(i!=quiet)V.push_back(i);
 shuffle(V.begin(),V.end(),R);
 int i=V.back();V.pop_back();int j=V.back();V.pop_back();int k=V.back();V.pop_back();
 f.add({i,j,k});f.add({i,k,j});
 for(int t:V)f.put(t,R()%f.F.size());return f;
}
Map star(){
 Map f;vector<int>V;for(int i=0;i<n;i++)if(i!=v0&&!(quiet==x&&(i==a||i==b)))V.push_back(i);
 shuffle(V.begin(),V.end(),R);
 for(int i=0;i<(int)V.size();i++)f.add({v0,V[i],V[(i+1)%V.size()]});
 for(int i=1;i<(int)V.size()-1;i++)f.add({V[0],V[i],V[i+1]});
 if(quiet==x){int s=V.size();f.put(a,s+R()%(f.F.size()-s));f.put(b,s+R()%(f.F.size()-s));}
 return f;
}
void emit(Map*f,int sc){
 ofstream o("B-switch-rings/native-geometry.json");o<<"{\"n\":"<<n<<",\"x\":"<<x<<",\"anchors\":["<<a<<","<<b<<"],\"quiet\":"<<quiet<<",\"independent_triples_score\":"<<sc<<",\"pages\":[";
 for(int h=0;h<2;h++){if(h)o<<",";o<<"[";bool sep=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(f[h].has(i,j)&&(!h||!f[0].has(i,j))){if(sep)o<<",";sep=1;o<<"["<<i<<","<<j<<"]";}
 o<<"]";}o<<"]}\n";
}
int main(int argc,char**argv){
 n=atoi(argv[1]);x=n-1;a=n-2;b=n-3;int secs=atoi(argv[2]);quiet=atoi(argv[3])?a:x;v0=quiet;
 if(quiet!=x)return 1;
 auto t=chrono::steady_clock::now();int best=100000;
 for(long rep=0;;rep++){
  Map F[]={small(),star()};int c=score(F[0],F[1]);
  for(int it=0;it<300000;it++){
   if(!(it%5000)&&chrono::duration<double>(chrono::steady_clock::now()-t).count()>secs){cerr<<"end best "<<best<<endl;return 0;}
   if(c<best){best=c;cerr<<rep<<" "<<it<<" best "<<best<<endl;emit(F,c);if(!best)return 0;}
   int h=R()%2;Map&g=F[h];
   int i=R()%g.F.size(),j=R()%3,l=g.F[i][j],m=g.F[i][(j+1)%3],p=g.F[i][(j+2)%3],k=-1,q=-1;
   if(h&&(l==x||m==x))continue;
   for(int ii=0;ii<(int)g.F.size();ii++)if(ii!=i){int v=other(g.F[ii],l,m);if(v>=0&&find(g.F[ii].begin(),g.F[ii].end(),l)!=g.F[ii].end()&&find(g.F[ii].begin(),g.F[ii].end(),m)!=g.F[ii].end()){k=ii;q=v;break;}}
   if(k<0||p==q||g.has(p,q))continue;
   if(h&&((p==x&&(q==a||q==b))||(q==x&&(p==a||p==b))))continue;
   g.cut(l,m);g.link(p,q);
   int nc=score(F[0],F[1]);
   double phase=(it%50000)/50000.0;double temp=1.9*pow(.12,phase);
   if(nc<=c||generate_canonical<double,32>(R)<exp(double(c-nc)/temp)){
    g.F[i]={p,q,l};g.F[k]={p,q,m};c=nc;
   }else{g.cut(p,q);g.link(l,m);}
  }
 }
}
