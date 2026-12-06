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
int type(Tri f){int m=0;for(int v:f)if(v<1)m|=1<<v;return m;}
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
   if(min({u,v,x})<1)return false;
   auto w=inc[k(u,v)];if(w[0]!=i&&w[1]!=i)throw 43;
   int j=w[0]==i?w[1]:w[0];if(j<0)return false;
   auto z=F[j];int y=-1;for(int b:z)if(b!=u&&b!=v)y=b;
   if(y<1||x==y||has(x,y)||Q.has(x,y))return false;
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

void apply_delta(Page &P,const Page::Delta &d){
  P.facial(d.i,d.f,-1);P.facial(d.j,d.g,-1);P.de(d.u,d.v);P.e(d.x,d.y);
  P.F[d.i]={d.x,d.y,d.u};P.F[d.j]={d.y,d.x,d.v};
  P.facial(d.i,P.F[d.i],1);P.facial(d.j,P.F[d.j],1);
}
int third(Tri f,int a,int b){for(int v:f)if(v!=a&&v!=b)return v;return -1;}
bool transfer_spoke(Page&P,Page&Q,mt19937_64&r,Page::Delta &p,Page::Delta&q,Page::Delta&d){
   // Move old spoke 0u from P to Q via two simultaneous legal flips.
   // Net old change deletes xy and adds ab, possibly the same edge.
   int i=r()%Q.F.size();auto f=Q.F[i];if(type(f)!=1)return false;
   int x=-1,y=-1;for(int w:f)if(w){if(x<0)x=w;else y=w;}
   auto c=Q.inc[Q.k(x,y)];if(c[0]!=i&&c[1]!=i)throw 51;
   int j=c[0]==i?c[1]:c[0];if(j<0)return false;
   auto g=Q.F[j];int u=third(g,x,y);if(u<=0||Q.has(0,u)||!P.has(0,u))return false;
   auto h=P.inc[P.k(0,u)];int k=h[0],l=h[1];if(k<0||l<0||k==l)return false;
   auto a0=P.F[k];auto b0=P.F[l];
   int a=third(a0,0,u),b=third(b0,0,u);
   if(a<=0||b<=0||a==b||P.has(a,b))return false;
   if(Q.has(a,b)&&P.k(a,b)!=P.k(x,y))return false;
   p={k,l,0,u,a,b,a0,b0};q={i,j,x,y,0,u,f,g};d={-1,-1,x,y,a,b,{},{}};
   apply_delta(P,p);apply_delta(Q,q);return true;
}

struct Quality {int core;int lack;int imbalance;long score;B K;};
Quality score(Page &P,Page &Q){
 int n=P.n,D[64]={};B old=(~B(0)>>(64-n))&~B(1),work=0;int lack=0,imb=0;
 for(int v=1;v<n;v++){
    int d=pop((P.A[v]|Q.A[v])&old);D[v]=d;
    if(d<8){work|=B(1)<<v;lack+=8-d;}
    imb+=(d-8)*(d-8);
 }
 B live=old;
 while(work){
    int v=low(work);work&=work-1;if(!(live>>v&1))continue;live&=~(B(1)<<v);
    B A=(P.A[v]|Q.A[v])&live;
    while(A){int u=low(A);A&=A-1;if(--D[u]==7)work|=B(1)<<u;}
 }
 return {pop(live),lack,imb,90L*pop(live)-8L*lack-imb,live};
}

struct DS {
 B N[64];unsigned char used[64]{};int colour[64];long nodes=0,cap=17000;
 int search(B live,int types){
   if(!live)return 1;
   if(++nodes>cap)return -1;
   int v=-1,best=-1;
   for(B A=live;A;A&=A-1){int u=low(A),d=pop(used[u]);if(d==8)return 0;int w=64*d+pop(N[u]&live);if(w>best){best=w;v=u;}}
   B L=live&~(B(1)<<v);
   for(int c=0;c<min(8,types+1);c++){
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
       B free=(~B(0)>>(64-n))&~B(1);
       for(B W=K;W;W&=W-1){int u=low(W);p[u]=cert.colour[u];}
       vector<int> order;B W=free;
       while(W!=K){
          B U=W&~K;int u=-1;
          while(U){int v=low(U);U&=U-1;if(pop((P.A[v]|Q.A[v])&W)<8){u=v;break;}}
          if(u<0)throw 46; order.push_back(u);W&=~(B(1)<<u);
       }
       for(auto it=order.rbegin();it!=order.rend();++it){
          int v=*it;int forbid=0;
          for(B A=(P.A[v]|Q.A[v])&free;A;A&=A-1){int u=low(A);if(p[u]>=0)forbid|=1<<p[u];}
          auto allowed=unsigned(~forbid)&255u;if(!allowed)throw 47;p[v]=__builtin_ctz(allowed);
       }
       vector<int> canonical(8,-1);int ct=0;
       for(int u=1;u<n;u++){if(canonical[p[u]]<0)canonical[p[u]]=ct++;p[u]=canonical[p[u]];}
       if(find(colour.begin(),colour.end(),p)!=colour.end())return;
       for(int u=1;u<n;u++)for(int v=u+1;v<n;v++)if((P.has(u,v)||Q.has(u,v))&&p[u]==p[v])throw 48;
       if(colour.size()>=72){
          int v=0;for(int i=1;i<(int)conf.size();i++)if(conf[i]>conf[v])v=i;
          blocked-=conf[v]>0;colour[v]=p;conf[v]=0;
       }else{colour.push_back(p);conf.push_back(0);}
    }
};
int smallclique(Page &P,Page &Q,B W,int k,int a,int b){
 if(k<=0)return 1;
 if(pop(W)<k)return 0;
 if(k==1)return pop(W);
 int ans=0;
 while(pop(W)>=k){
    int u=low(W);W&=W-1;B q=(P.A[u]|Q.A[u]);
    if(u==a)q&=~(B(1)<<b);if(u==b)q&=~(B(1)<<a);
    ans+=smallclique(P,Q,W&q,k-1,a,b);
 }
 return ans;
}
int clique_pressure_delta(Page &P,Page &Q,const Page::Delta &d){
 B G=((P.A[d.x]|Q.A[d.x])&(P.A[d.y]|Q.A[d.y]))&~B(1);
 B L=((P.A[d.u]|Q.A[d.u])&(P.A[d.v]|Q.A[d.v]))&~B(1);
 int weights[]={0,0,3,13,57,145};int z=0;
 for(int k=2;k<=5;k++)
   z+=weights[k]*(smallclique(P,Q,G,k,-1,-1)-smallclique(P,Q,L,k,d.x,d.y));
 return z;
}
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
 int n=P.n;vector<int> order;
 for(int u=1;u<n;u++)order.push_back(u);
 shuffle(order.begin(),order.end(),r);
 int d=3+r()%(n-6);
 vector<int> groups[2]={{order.begin(),order.begin()+d},{order.begin()+d,order.end()}};
 auto make=[&](Page &A,vector<int> apex,vector<int> old){
    shuffle(apex.begin(),apex.end(),r);shuffle(old.begin(),old.end(),r);
    int k=apex.size();
    for(int i=0;i<k;i++)A.put({0,apex[i],apex[(i+1)%k]});
    for(int i=1;i+1<k;i++)A.put({apex[0],apex[i+1],apex[i]});
    for(int v:old){
       vector<int> W;
       for(int i=0;i<int(A.F.size());i++)if(!type(A.F[i]))W.push_back(i);
       A.insert(W[r()%W.size()],v);
    }
 };
 Page B0(n),empty(n);make(P,groups[0],groups[1]);make(B0,groups[1],groups[0]);
 for(int i=0;i<6*n;i++){Page::Delta tmp;P.propose(empty,r,tmp);B0.propose(empty,r,tmp);}
 int p[64];vector<int> active;
 for(int j=0;j<2;j++)if(groups[j].size()>=2)active.push_back(j);
 if(active.empty())return false;
 for(int retry=0;retry<4;retry++){
   p[0]=0;
   for(int j=0;j<2;j++){
      auto image=groups[j];shuffle(image.begin(),image.end(),r);
      for(int i=0;i<(int)image.size();i++)p[groups[j][i]]=image[i];
   }
   int cost=0;
   for(int i=1;i<n;i++)for(int j=i+1;j<n;j++)if(B0.has(i,j)&&P.has(p[i],p[j]))cost++;
   int rounds=80*n;
   for(int k=0;k<rounds&&cost>0;k++){
      auto &g=groups[active[r()%active.size()]];int i=g[r()%g.size()],j=g[r()%g.size()];if(i==j)continue;
      int a=p[i],b=p[j],delta=0;
      for(B W=B0.A[i]&~B(1)&~(B(1)<<j);W;W&=W-1){int v=p[low(W)];delta+=int(P.has(b,v))-int(P.has(a,v));}
      for(B W=B0.A[j]&~B(1)&~(B(1)<<i);W;W&=W-1){int v=p[low(W)];delta+=int(P.has(a,v))-int(P.has(b,v));}
      if(delta<=0||(delta==1&&k<rounds*4/5&&r()%13==0)||
          (delta==2&&k<rounds/3&&r()%45==0)){
         swap(p[i],p[j]);cost+=delta;if(cost<0)throw 50;
      }
   }
   if(cost)continue;
   for(auto t:B0.F)Q.put({p[t[0]],p[t[1]],p[t[2]]});
   for(int u=0;u<n;u++)if(P.A[u]&Q.A[u])throw 51;
   return true;
 }
 return false;
}
void snapshot(const string&path,Page&P,Page&Q,int core,int nodes){
 ofstream f(path);f<<"{\n\"n\":"<<P.n<<",\"core8\":"<<core<<",\"screen_nodes\":"<<nodes;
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
struct FoldStats{long offered=0,constructed=0,eligible=0,screened=0,sat=0,unknown=0;int best=0;};
vector<vector<pair<int,int>>> alternate(Page &P,Page &Q){
 vector<vector<pair<int,int>>> W(P.n*P.n);
 for(int x=1;x<P.n;x++)for(B T=P.A[x]&(~B(0)<<(x+1));T;T&=T-1){
    int y=low(T);auto L=P.inc[P.k(x,y)];if(L[0]<0||L[1]<0)continue;
    int a=third(P.F[L[0]],x,y),b=third(P.F[L[1]],x,y);
    if(a<=0||b<=0||a==b||P.has(a,b)||Q.has(a,b))continue;
    W[P.k(a,b)].emplace_back(x,y);
 }
 return W;
}

bool folds(Page &P,Page &Q,mt19937_64 &r,const string& output,FoldStats& S){
 auto A=alternate(P,Q),B0=alternate(Q,P);
 vector<int> f;
 for(int i=0;i<int(A.size());i++)if(!A[i].empty()&&!B0[i].empty())f.push_back(i);
 S.offered+=f.size();shuffle(f.begin(),f.end(),r);
 if(f.size()>3)f.resize(3);
 for(int x:f){
    int a=x/P.n,b=x%P.n;
    auto u=A[x][r()%A[x].size()],v=B0[x][r()%B0[x].size()];
    Page H(P.n-1),J(P.n-1);
    auto map=[&](int z){return z==b?a:z-(z>b);};
    auto add=[&](Page &src,Page &dst,pair<int,int> dec){
       for(int i=0;i<src.n;i++)for(B T=src.A[i]&(~B(0)<<(i+1));T;T&=T-1){
          int j=low(T);
          if(i==dec.first&&j==dec.second)continue;
          int u0=map(i),v0=map(j);
          if(u0!=v0)dst.e(u0,v0);
       }
    };
    add(P,H,u);add(Q,J,v);
    for(int i=0;i<H.n;i++)for(B e=(H.A[i]&J.A[i])&(~B(0)<<(i+1));e;e&=e-1)J.de(i,low(e));
    for(int i=1;i<H.n;i++)if(!H.has(0,i)&&!J.has(0,i))throw 59;
    ++S.constructed;
    const auto D=score(H,J);
    if(D.core<19)continue;
    ++S.eligible;
    if(D.core>S.best){
       S.best=D.core;snapshot(output+"/fold-control.json",H,J,D.core,0);
    }
    if(greedy(H,J,D.K,r)<=8)continue;
    DS q;q.cap=58000;
    for(int i=0;i<H.n;i++)q.N[i]=(H.A[i]|J.A[i])&D.K;
    int p=q.search(D.K,0);++S.screened;
    if(p==0){
       snapshot(output+"/planar-non9-reserve.json",H,J,D.core,q.nodes);
       ofstream c(output+"/fold-construction.txt");
       c<<P.n<<" "<<a<<" "<<b<<" "<<u.first<<" "<<u.second<<" "<<v.first<<" "<<v.second<<"\n";
       return true;
    }
    if(p<0){
       if(++S.unknown<=40)snapshot(output+"/fold-unknown-"+to_string(S.unknown)+".json",H,J,D.core,q.nodes);
    }else ++S.sat;
 }
 return false;
}

int main(int argc,char**argv){
 if(argc<5)return 1;
 double sec=stod(argv[1]);uint64_t seed=stoull(argv[2]);string out=argv[3];int style=stoi(argv[4]);
 mt19937_64 r(seed);using C=chrono::steady_clock;auto begin=C::now();
 auto elapsed=[&](){return chrono::duration<double>(C::now()-begin).count();};
 FoldStats fold;
 long tries=0,starts=0,swaps=0,accepted=0,spokes=0,eligible=0,screened=0,unknown=0,sat8=0,plateau=0;
 int maxK=0;long top=-1000000;double next=2;array<long,64> orders{},posorders{};set<uint64_t> cache;
 auto report=[&](const string&state){
    ofstream f(out+"/status.json");f<<"{\"state\":\""<<state<<"\",\"seconds\":"<<elapsed()<<",\"attempts\":"<<tries<<",\"constructed\":"<<starts
      <<",\"valid_flips\":"<<swaps<<",\"accepted\":"<<accepted<<",\"spoke_transfers\":"<<spokes<<",\"eligible\":"<<eligible<<",\"sat8\":"<<sat8
      <<",\"fold_shared_choices\":"<<fold.offered<<",\"fold_built\":"<<fold.constructed<<",\"fold_eligible\":"<<fold.eligible<<",\"fold_screened\":"<<fold.screened<<",\"fold_sat8\":"<<fold.sat<<",\"fold_unknown\":"<<fold.unknown<<",\"unknown\":"<<unknown<<",\"palette_frontier\":"<<plateau<<",\"screened\":"<<screened<<",\"maximum_core\":"<<maxK<<",\"orders\":{";
    bool z=true;for(int i=0;i<64;i++)if(orders[i]){if(!z)f<<",";z=false;f<<"\""<<i<<"\":"<<orders[i];}
    f<<"},\"core_orders\":{";z=true;for(int i=0;i<64;i++)if(posorders[i]){if(!z)f<<",";z=false;f<<"\""<<i<<"\":"<<posorders[i];}
    f<<"}}\n";
 };
 while(elapsed()<sec-.17){
    int m=(r()%3==0?20+r()%14:20+r()%40);int n=m+1;tries++;
    Page P(n),Q(n);if(!build(P,Q,r,style))continue;
    starts++;orders[m]++;
    Quality q=score(P,Q);Pressure bank;int attempts=1450+60*m;
    for(int t=0;t<attempts;t++){
       if((t&63)==0&&elapsed()>=sec-.16)break;
       if(t>=1){
          Page &A=(r()&1)?P:Q,&B0=(&A==&P)?Q:P;
          Page::Delta d,p1,q1;
          bool coupled=(r()%12==0)&&transfer_spoke(A,B0,r,p1,q1,d);
          if(!coupled&&!A.propose(B0,r,d))continue;swaps++;
          auto s=score(P,Q);
          bool neutral=coupled&&P.k(d.u,d.v)==P.k(d.x,d.y);
          int E=s.score-q.score+24*bank.change(d)+(style>=2&&!neutral?clique_pressure_delta(P,Q,d):0);
          int temp=3+int(12.0*(attempts-t)/attempts);
          if(E>=0 || (E>=-temp && (r()%unsigned(2-E))==0)){
             q=s;bank.change(d,true);++accepted;if(coupled)++spokes;
          }
          else{
             if(coupled){A.undo(p1);B0.undo(q1);}else A.undo(d);
             continue;
          }

       }
       if(q.score>top && (q.core>=maxK||maxK==0)){
          top=q.score;maxK=max(maxK,q.core);snapshot(out+"/best-planar.json",P,Q,q.core,0);
       }
       if(q.core>=19 && (t==0 || t%127==0)){
          if(folds(P,Q,r,out,fold)){report("fold-planar-non9-reserve");return 0;}
       }
       if(q.core>=20){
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
                }else{sat8++;bank.add(x,P,Q,q.K);}
             }
          }
       }
    }
    if(elapsed()>next){report("running");next=elapsed()+2;}
 }
 report("complete");
 cout<<tries<<" attempts, "<<starts<<" started, "<<accepted<<" accepted, "<<maxK<<" max core\n";
}
