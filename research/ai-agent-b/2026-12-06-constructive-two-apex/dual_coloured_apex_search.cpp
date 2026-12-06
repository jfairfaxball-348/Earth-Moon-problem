#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <string>
#include <vector>
using namespace std;
using B=uint64_t;
using Tri=array<int,3>;
int pop(B x){return __builtin_popcountll(x);}
int low(B x){return __builtin_ctzll(x);}
int type(Tri f){int m=0;for(int v:f)if(v<2)m|=1<<v;return m;}
struct Page{
 int n;vector<B>A;vector<Tri>F;vector<array<int,2>>inc;
 Page(int N):n(N),A(n),inc(n*n,{-1,-1}){}
 int k(int a,int b){if(a>b)swap(a,b);return n*a+b;}
 bool has(int a,int b)const{return (A[a]>>b)&1;}
 void e(int a,int b){A[a]|=B(1)<<b;A[b]|=B(1)<<a;}
 void de(int a,int b){A[a]&=~(B(1)<<b);A[b]&=~(B(1)<<a);}
 void facial(int i,Tri f,int sign){
   for(int j=0;j<3;j++){
     auto &v=inc[k(f[j],f[(j+1)%3])];
     if(sign==1){if(v[0]<0)v[0]=i;else v[1]=i;}
     else{if(v[0]==i)v[0]=-1;else if(v[1]==i)v[1]=-1;else throw 42;}
   }
 }
 void put(Tri f){
   int i=F.size();F.push_back(f);facial(i,f,1);
   for(int j=0;j<3;j++)e(f[j],f[(j+1)%3]);
 }
 void insert(int i,int v){
   auto f=F[i];facial(i,f,-1);
   Tri g={f[0],f[1],v};F[i]=g;facial(i,g,1);e(f[0],v);e(f[1],v);
   put({f[1],f[2],v});put({f[2],f[0],v});
 }
 struct Delta{int i,j,u,v,x,y;Tri f,g;};
 bool propose(Page &Q, mt19937_64 &rng, Delta &d){
   int i=rng()%F.size(),k0=rng()%3;auto t=F[i];int u=t[k0],v=t[(k0+1)%3],x=t[(k0+2)%3];
   if(min({u,v,x})<2)return false;
   auto w=inc[k(u,v)];if(w[0]!=i&&w[1]!=i)throw 43;
   int j=w[0]==i?w[1]:w[0];if(j<0)return false;
   auto z=F[j];int y=-1;for(int b:z)if(b!=u&&b!=v)y=b;
   if(y<2||x==y||has(x,y)||Q.has(x,y))return false;
   d={i,j,u,v,x,y,t,z};
   facial(i,t,-1);facial(j,z,-1);de(u,v);e(x,y);
   F[i]={x,y,u};F[j]={y,x,v};facial(i,F[i],1);facial(j,F[j],1);
   return true;
 }
 void undo(const Delta &d){
   facial(d.i,F[d.i],-1);facial(d.j,F[d.j],-1);de(d.x,d.y);e(d.u,d.v);
   F[d.i]=d.f;F[d.j]=d.g;facial(d.i,d.f,1);facial(d.j,d.g,1);
 }
};

struct Quality {int core;int lack;int imbalance;long score;B K;};
Quality score(Page &P,Page &Q){
 int n=P.n,D[64]={};B old=(~B(0)>>(64-n))&~B(3),work=0;int lack=0,imb=0;
 for(int v=2;v<n;v++){
    int d=pop((P.A[v]|Q.A[v])&old);D[v]=d;
    if(d<7){work|=B(1)<<v;lack+=7-d;}
    imb+=(d-8)*(d-8);
 }
 B live=old;
 while(work){
    int v=low(work);work&=work-1;if(!(live>>v&1))continue;live&=~(B(1)<<v);
    B A=(P.A[v]|Q.A[v])&live;
    while(A){int u=low(A);A&=A-1;if(--D[u]==6)work|=B(1)<<u;}
 }
 return {pop(live),lack,imb,90L*pop(live)-8L*lack-imb,live};
}

struct DS {
 B N[64];unsigned char used[64]{};int colour[64];long nodes=0,cap=17000;
 int search(B live,int types){
   if(!live)return 1;
   if(++nodes>cap)return -1;
   int v=-1,best=-1;
   for(B A=live;A;A&=A-1){int u=low(A),d=pop(used[u]);if(d==7)return 0;int w=64*d+pop(N[u]&live);if(w>best){best=w;v=u;}}
   B L=live&~(B(1)<<v);
   for(int c=0;c<min(7,types+1);c++){
      if((used[v]>>c)&1)continue;
      B X=N[v]&L,Y=X;uint64_t changed=0;
      while(Y){int u=low(Y);Y&=Y-1;if(!(used[u]>>c&1)){used[u]|=1<<c;changed|=B(1)<<u;}}
      colour[v]=c;
      int z=search(L,max(c+1,types));
      if(z!=0)return z;
      while(changed){int u=low(changed);changed&=changed-1;used[u]^=1<<c;}
   }
   return 0;
 }
};
struct Pressure {
    vector<array<int,64>> colour;
    vector<int>conf;
    int blocked=0;
    int change(const Page::Delta& d,bool commit=false){
       int shift=0;
       for(int i=0;i<(int)colour.size();i++){
          const auto& c=colour[i];int z=conf[i]+int(c[d.x]==c[d.y])-int(c[d.u]==c[d.v]);
          if(z<0)throw 45;
          shift+=int(z>0)-int(conf[i]>0);if(commit)conf[i]=z;
       }
       if(commit)blocked+=shift;
       return shift;
    }
    void add(const DS& cert,Page &P,Page &Q,B K){
       int n=P.n;array<int,64>p; p.fill(-1);
       B free=(~B(0)>>(64-n))&~B(3);
       for(B W=K;W;W&=W-1){int u=low(W);p[u]=cert.colour[u];}
       vector<int> order;B W=free;
       while(W!=K){
          B U=W&~K;int u=-1;
          while(U){int v=low(U);U&=U-1;if(pop((P.A[v]|Q.A[v])&W)<7){u=v;break;}}
          if(u<0)throw 46; order.push_back(u);W&=~(B(1)<<u);
       }
       for(auto it=order.rbegin();it!=order.rend();++it){
          int v=*it;int forbid=0;
          for(B A=(P.A[v]|Q.A[v])&free;A;A&=A-1){int u=low(A);if(p[u]>=0)forbid|=1<<p[u];}
          auto allowed=unsigned(~forbid)&127u;if(!allowed)throw 47;p[v]=__builtin_ctz(allowed);
       }
       vector<int> canonical(7,-1);int ct=0;
       for(int u=2;u<n;u++){if(canonical[p[u]]<0)canonical[p[u]]=ct++;p[u]=canonical[p[u]];}
       if(find(colour.begin(),colour.end(),p)!=colour.end())return;
       for(int u=2;u<n;u++)for(int v=u+1;v<n;v++)if((P.has(u,v)||Q.has(u,v))&&p[u]==p[v])throw 48;
       if(colour.size()>=72){
          int v=0;for(int i=1;i<(int)conf.size();i++)if(conf[i]>conf[v])v=i;
          blocked-=conf[v]>0;colour[v]=p;conf[v]=0;
       }else{colour.push_back(p);conf.push_back(0);}
    }
};
int greedy(Page &P,Page &Q,B K,mt19937_64 &r){
 int m=0;unsigned short col[64]={};B live=K;
 while(live){
   int v=-1,best=-1;for(B a=live;a;a&=a-1){
      int w=low(a);int s=16*pop(col[w])+pop((P.A[w]|Q.A[w])&live)+(r()%5);
      if(s>best){best=s;v=w;}
   }
   int c=0;while(col[v]>>c&1)c++;
   if(c>=12)return 12;
   m=max(c+1,m);live&=~(B(1)<<v);
   for(B a=(P.A[v]|Q.A[v])&live;a;a&=a-1)col[low(a)]|=1<<c;
 }
 return m;
}
bool build(Page &P,Page &Q,mt19937_64 &r,int style){
 int n=P.n;vector<int> pos;for(int v=2;v<n;v++)pos.push_back(v);shuffle(pos.begin(),pos.end(),r);
 P.put({0,1,pos[0]});P.put({0,1,pos[0]});
 int t0=n/4+int(r()%(max(1,n/3)));int counts[4]={0,0,0,1};
 for(int j=1;j<(int)pos.size();j++){
   vector<int> view[4];for(int i=0;i<(int)P.F.size();i++)view[type(P.F[i])].push_back(i);
   int weight[4]={style==0?19:12,17,17,style==2?12:5};
   if(counts[0]<t0)weight[0]+=8;
   if(counts[0]>=t0)weight[0]=1;
   if(counts[1]>counts[2]+3)weight[1]/=2;
   if(counts[2]>counts[1]+3)weight[2]/=2;
   int W=0;for(int i=0;i<4;i++)if(!view[i].empty())W+=weight[i];
   int k0=r()%W,t1=0;
   for(;t1<4;t1++){if(view[t1].empty())continue;if(k0<weight[t1])break;k0-=weight[t1];}
   int face=view[t1][r()%view[t1].size()];P.insert(face,pos[j]);counts[t1]++;
 }
 vector<int> pool,need;
 for(int v=2;v<n;v++){if(!P.has(v,0)&&!P.has(v,1))pool.push_back(v);else need.push_back(v);}
 if(pool.size()<3)return false;
 bool cycle=false;for(int a=0;a<42;a++){
    shuffle(pool.begin(),pool.end(),r);bool ok=true;
    for(int i=0;i<(int)pool.size();i++)if(P.has(pool[i],pool[(i+1)%pool.size()])){ok=false;break;}
    if(ok){cycle=true;break;}
 }
 if(!cycle)return false;
 for(int i=0;i<(int)pool.size();i++){
    int v=pool[i],w=pool[(i+1)%pool.size()];Q.put({0,v,w});Q.put({1,v,w});
 }
 while(!need.empty()){
    int w0=r()%need.size(),where=-1,face=-1;
    for(int off=0;off<(int)need.size()&&where<0;off++){
       int j=(w0+off)%need.size(),v=need[j],vis=3^(int(P.has(v,0))|int(P.has(v,1))*2);
       int k0=r()%Q.F.size();
       for(int a=0;a<(int)Q.F.size();a++){
          int k=(k0+a)%Q.F.size();auto f=Q.F[k];
          if(type(f)==vis&&!P.has(v,f[0])&&!P.has(v,f[1])&&!P.has(v,f[2])){
             where=j;face=k;break;
          }
       }
    }
    if(where<0)return false;
    Q.insert(face,need[where]);need[where]=need.back();need.pop_back();
 }
 for(int v=0;v<n;v++)if(P.A[v]&Q.A[v])throw 44;
 return true;
}

void snapshot(const string&path,Page&P,Page&Q,int core,int nodes){
 ofstream f(path);f<<"{\n\"n\":"<<P.n<<",\"core7\":"<<core<<",\"screen_nodes\":"<<nodes;
 for(int s=0;s<2;s++){
    Page&W=s==0?P:Q;f<<",\"edges_part"<<1+s<<"\":[";
    bool first=true;
    for(int i=0;i<W.n;i++)for(int j=i+1;j<W.n;j++)if(W.has(i,j)){
       if(!first)f<<",";first=false;f<<"["<<i<<","<<j<<"]";
    }
    f<<"]";
 }
 f<<"}\n";
}
int main(int argc,char**argv){
 if(argc<5)return 1;
 double sec=stod(argv[1]);uint64_t seed=stoull(argv[2]);string out=argv[3];int style=stoi(argv[4]);
 mt19937_64 r(seed);using C=chrono::steady_clock;auto begin=C::now();
 auto elapsed=[&](){return chrono::duration<double>(C::now()-begin).count();};
 long tries=0,starts=0,swaps=0,accepted=0,eligible=0,screened=0,unknown=0,sat7=0,plateau=0;
 int maxK=0;long top=-1000000;double next=2;array<long,64> orders{},posorders{};set<uint64_t> cache;
 auto report=[&](const string&state){
    ofstream f(out+"/status.json");f<<"{\"state\":\""<<state<<"\",\"seconds\":"<<elapsed()<<",\"attempts\":"<<tries<<",\"constructed\":"<<starts
      <<",\"valid_flips\":"<<swaps<<",\"accepted\":"<<accepted<<",\"eligible\":"<<eligible<<",\"sat7\":"<<sat7
      <<",\"unknown\":"<<unknown<<",\"palette_frontier\":"<<plateau<<",\"screened\":"<<screened<<",\"maximum_core\":"<<maxK<<",\"orders\":{";
    bool z=true;for(int i=0;i<64;i++)if(orders[i]){if(!z)f<<",";z=false;f<<"\""<<i<<"\":"<<orders[i];}
    f<<"},\"core_orders\":{";z=true;for(int i=0;i<64;i++)if(posorders[i]){if(!z)f<<",";z=false;f<<"\""<<i<<"\":"<<posorders[i];}
    f<<"}}\n";
 };
 while(elapsed()<sec-.17){
    int m=(r()%3==0?19+r()%13:19+r()%40);int n=m+2;tries++;
    Page P(n),Q(n);if(!build(P,Q,r,style))continue;
    starts++;orders[m]++;
    Quality q=score(P,Q);Pressure bank;int attempts=1450+60*m;
    for(int t=0;t<attempts;t++){
       if((t&63)==0&&elapsed()>=sec-.16)break;
       if(t>=1){
          Page &A=(r()&1)?P:Q,&B0=(&A==&P)?Q:P;
          Page::Delta d;
          if(!A.propose(B0,r,d))continue;swaps++;
          auto s=score(P,Q);int E=s.score-q.score+24*bank.change(d);
          int temp=3+int(12.0*(attempts-t)/attempts);
          if(E>=0 || (E>=-temp && (r()%unsigned(2-E))==0)){q=s;bank.change(d,true);++accepted;}
          else{A.undo(d);continue;}
       }
       if(q.score>top && (q.core>=maxK||maxK==0)){
          top=q.score;maxK=max(maxK,q.core);snapshot(out+"/best-planar.json",P,Q,q.core,0);
       }
       if(q.core>=19){
          ++eligible;posorders[m]++;
          if(bank.conf.size()==size_t(bank.blocked) && (eligible%5==0 || bank.colour.empty())){
             plateau++;
             uint64_t h=q.K;for(B w=q.K;w;w&=w-1){int u=low(w);h=(h^((P.A[u]|Q.A[u])&q.K))*uint64_t(11400714819323198485ULL);}
             if(cache.insert(h).second){
                DS x;for(int i=0;i<n;i++)x.N[i]=(P.A[i]|Q.A[i])&q.K;
                int z=x.search(q.K,0);screened++;
                if(z==0){snapshot(out+"/planar-non9-reserve.json",P,Q,q.core,x.nodes);report("planar-non9-reserve");return 0;}
                if(z<0){
                   unknown++;
                   if(unknown<=20)snapshot(out+"/colour-unknown-"+to_string(unknown)+".json",P,Q,q.core,x.nodes);
                }else{sat7++;bank.add(x,P,Q,q.K);}
             }
          }
       }
    }
    if(elapsed()>next){report("running");next=elapsed()+2;}
 }
 report("complete");
 cout<<tries<<" attempts, "<<starts<<" started, "<<accepted<<" accepted, "<<maxK<<" max core\n";
}
