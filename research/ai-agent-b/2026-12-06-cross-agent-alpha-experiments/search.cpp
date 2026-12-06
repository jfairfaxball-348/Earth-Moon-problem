#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <string>
#include <vector>
using namespace std;
using B=uint64_t;
int pop(B b){return __builtin_popcountll(b);}
int low(B b){return __builtin_ctzll(b);}
B bit(int u){return B(1)<<u;}
struct D{int n;array<B,64> a{},b{};};
struct H{int n;B U;array<B,64> a{},b{},w{};};
B swapbits(B z,int u,int v){if(bool(z&bit(u))!=bool(z&bit(v)))z^=bit(u)|bit(v);return z;}
void update(H &h,int u,int v){
 swap(h.b[u],h.b[v]);
 for(int i=0;i<h.n;i++){
  h.b[i]=swapbits(h.b[i],u,v);h.w[i]=h.U&~(h.a[i]|h.b[i]|bit(i));
 }
}
int paircount(const H&h,B S){
 int k=0;while(S){int u=low(S);S^=bit(u);k+=pop(S&h.w[u]);}return k;
}
int per(const H&h,int u){
 if(!(h.U&bit(u)))return 0;
 int d=0;B S=h.w[u];
 while(S){int v=low(S);S^=bit(v);d+=paircount(h,S&h.w[v]);}
 return d;
}
int affected(const H&h,int u,int v){
 return per(h,u)+per(h,v)-((h.U&bit(u))&&(h.U&bit(v))&&(h.w[u]&bit(v))?paircount(h,h.w[u]&h.w[v]):0);
}
int total(const H&h){
 int k=0;B S=h.U;while(S){int u=low(S);S^=bit(u);B T=S&h.w[u];while(T){int v=low(T);T^=bit(v);k+=paircount(h,T&h.w[v]);}}return k;
}
H start(const D &d,const vector<int>&p,B U){
 H h;h.n=d.n;h.a=d.a;h.U=U;
 for(int u=0;u<d.n;u++)for(B X=d.b[u];X;X&=X-1)h.b[p[u]]|=bit(p[low(X)]);
 for(int i=0;i<h.n;i++)h.w[i]=h.U&~(h.a[i]|h.b[i]|bit(i));
 return h;
}
void save(const H&h,int pair,int score,const vector<int>&p,const string&out,bool candidate=false,int anchor=-1){
 string file=out+(candidate?"/alpha-three-reserve.json":"/pair-"+to_string(pair)+"-order-"+to_string(pop(h.U))+".json");
 ofstream f(file);f<<R"({"n":)"<<pop(h.U)<<R"(,"independent_four_sets":)"<<score<<R"(,"input_pair":)"<<pair<<R"(,"old_labels":[)";
 vector<int> L,inv(h.n,-1);for(int i=0;i<h.n;i++)if(h.U&bit(i)){inv[i]=L.size();L.push_back(i);}
 for(size_t i=0;i<L.size();i++)f<<(i?",":"")<<L[i];f<<R"(],"perm":[)";
 for(size_t i=0;i<p.size();i++)f<<(i?",":"")<<p[i];f<<"],";
 if(anchor>=0)f<<R"("anchor":)"<<inv[anchor]<<R"(,"anchor_independent_triples":)"<<paircount(h,h.w[anchor])<<",";
 for(int j=0;j<2;j++){
  auto &A=(j?h.b:h.a);f<<"\"edges_part"<<(j+1)<<"\":[";bool any=false;
  for(int u:L)for(int v:L)if(u<v&&(A[u]&bit(v))&&(!j||!(h.a[u]&bit(v)))){
   f<<(any?",":"")<<"["<<inv[u]<<","<<inv[v]<<"]";any=true;
  }
  f<<"]"<<(j?"}":",");
 }
 f<<"\n";
}
struct W{int cost=100000000;B U=0;vector<int> p;int anchor=-1;};
int main(int argc,char**argv){
 if(argc!=5)return 2;
 ifstream f(argv[1]);int N;if(!(f>>N)||N<1)return 3;
 vector<D> deck(N);for(D &d:deck){
  int m[2];f>>d.n>>m[0]>>m[1];if(d.n<27||d.n>62)return 4;
  for(int j=0;j<2;j++)for(int i=0,u,v;i<m[j];i++){f>>u>>v;if(u<0||u>=v||v>=d.n)return 5;auto &A=j?d.b:d.a;A[u]|=bit(v);A[v]|=bit(u);}
 }
 double seconds=atof(argv[4]);auto T=chrono::steady_clock::now();
 auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-T).count();};
 string out=argv[2];mt19937_64 R(stoull(argv[3]));uniform_real_distribution<double> U01(0.,1.);
 vector<array<W,2>> best(N);uint64_t turns=0,hops=0;int global=100000000;
 for(int visit=0;elapsed()<seconds;visit++){
  int j=visit<N?visit:R()%N;const auto &d=deck[j];bool reduce=d.n>28&&(R()%3==0);int target=reduce?28:d.n;W &w=best[j][reduce];
  vector<int> p(d.n),a(d.n),b(d.n),inv(d.n);iota(p.begin(),p.end(),0);
  bool resume=w.U && R()%5!=0;
  if(resume)p=w.p;
  else if(visit>=N&&R()%3){
   iota(a.begin(),a.end(),0);b=a;
   shuffle(a.begin(),a.end(),R);shuffle(b.begin(),b.end(),R);sort(a.begin(),a.end(),[&](int u,int v){return pop(d.a[u])<pop(d.a[v]);});sort(b.begin(),b.end(),[&](int u,int v){return pop(d.b[u])<pop(d.b[v]);});
   if(R()%4==0)reverse(b.begin(),b.end());
   for(int i=0;i<d.n;i++)p[b[i]]=a[i];
  }else if(visit>=N)shuffle(p.begin(),p.end(),R);
  for(int u=0;u<d.n;u++)inv[p[u]]=u;
  B U=resume?w.U:bit(d.n)-1;
  if(reduce&&!resume){
   auto h=start(d,p,U);
   for(int z=0;z<d.n-target;z++){
    vector<int> q;for(int u=0;u<d.n;u++)if(U&bit(u))q.push_back(u);
    sort(q.begin(),q.end(),[&](int u,int v){return per(h,u)>per(h,v);});
    int u=q[R()%min<int>(q.size(),4)];U^=bit(u);
   }
  }
  auto h=start(d,p,U);int score=total(h);int anchor=-1;
  if(target==27){
   if(resume&&w.anchor>=0)anchor=w.anchor;
   else{
    vector<int> q(d.n);iota(q.begin(),q.end(),0);
    sort(q.begin(),q.end(),[&](int u,int v){return paircount(h,h.w[u])<paircount(h,h.w[v]);});
    anchor=q[R()%min<int>(7,d.n)];
   }
  }
  auto penalty=[&](){return anchor<0?0:paircount(h,h.w[anchor]);};
  auto objective=[&](){return anchor<0?score:4*score+penalty();};
  for(int spin=0;spin<26000;spin++){
   if((spin&1023)==0){assert(score==total(h));if(elapsed()>=seconds)break;}
   int obj=objective();
   if(obj<w.cost){
    w={obj,U,p,anchor};save(h,j,score,p,out,false,anchor);
    if(obj<global){global=obj;cout<<"best objective "<<obj<<" independent4 "<<score<<" order "<<target<<" pair "<<j<<" turns "<<turns<<"\n"<<flush;}
    if(score==0&&(target>=28||(anchor>=0&&penalty()==0))){
     save(h,j,score,p,out,true,anchor);cout<<"potential exact no-nine structure\n"<<flush;return 0;
    }
   }
   int u=R()%d.n,v=R()%d.n;if(u==v)continue;
   int before=affected(h,u,v), oldpen=penalty();update(h,u,v);int delta=affected(h,u,v)-before;
   int costdelta=anchor<0?delta:4*delta+penalty()-oldpen;
   double t=.70+((visit%3==0)?6.:3.2)*(1.-double(spin)/26000.);
   ++turns;
   if(costdelta<=0||U01(R)<exp(-costdelta/t)){
    score+=delta;swap(p[inv[u]],p[inv[v]]);swap(inv[u],inv[v]);++hops;
   } else update(h,u,v);
  }
 }
 cout<<"draws "<<turns<<" accepted "<<hops<<" best "<<global<<"\n";
}
