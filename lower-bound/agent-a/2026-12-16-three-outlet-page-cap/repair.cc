#include <algorithm>
#include <chrono>
#include <fstream>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
extern "C" bool fast_planar(int,int,int*);
struct Edge{int u,v,allow;};
int n,m; vector<Edge>E; vector<int>C;
mt19937 R(314159);
bool ok(int p){
 int z[800],k=0;
 for(int i=0;i<m;++i)if(C[i]==p){z[k++]=E[i].u;z[k++]=E[i].v;}
 return fast_planar(n,k/2,z);
}
bool legal(int j,int p){return (E[j].allow>>p)&1;}
int count0(){return count(C.begin(),C.end(),2);}
vector<int> pool(int p){
 vector<int> r;for(int i=0;i<m;++i)if(C[i]==p)r.push_back(i);
 shuffle(r.begin(),r.end(),R);return r;
}
int main(int argc,char**argv){
 if(argc<4)return 2;
 ifstream in(argv[1]);in>>n>>m;E.resize(m);C.resize(m);
 for(int i=0;i<m;i++)in>>E[i].u>>E[i].v>>E[i].allow>>C[i];
 if(!ok(0)||!ok(1))return 3;
 int best=count0();auto save=C,seed=C;auto end=chrono::steady_clock::now()+chrono::seconds(stoi(argv[3]));
 auto write=[&](){ofstream f(argv[2]);for(int x:save)f<<x<<" ";f<<"\n";};
 write();
 for(int step=0;chrono::steady_clock::now()<end&&best;step++){
  if(step%3500==0 && step){C=(R()%5?save:seed); auto a=pool(R()%2); if(!a.empty())C[a[0]]=2;}
  auto prev=C;int old=count0();
  if (R()%100<67 && old){
   auto A=pool(2);int a=A[0],p=R()%2;if(!legal(a,p))p=1-p;
   auto B=pool(p);C[a]=p;
   if(!ok(p)){
    bool changed=false;
    for(int b:B){C[b]=2;if(!ok(p)){C[b]=p;continue;}
     changed=true;
     if(legal(b,1-p)){C[b]=1-p;if(!ok(1-p))C[b]=2;}
     break;
    }
    if(!changed){
     C=prev;
     if(old<=best+1&&B.size()&&R()%35==0)C[B[0]]=2;
    }
   }
  }else{
   int p=R()%2;auto A=pool(p),B=pool(1-p);
   if(A.empty())continue;
   int a=A[0]; if(!legal(a,1-p))continue;
   C[a]=1-p;
   if(!ok(1-p)){
    bool changed=false;
    for(int b:B){if(!legal(b,p))continue;C[b]=p;
     if(ok(1-p)&&ok(p)){changed=true;break;}C[b]=1-p;
    }
    if(!changed)C=prev;
   }
  }
  int holes=count0();
  if(holes>best+2){C=prev;continue;}
  if(holes<best){best=holes;save=C;write();cerr<<"step "<<step<<" missing "<<best<<"\n";}
 }
 cerr<<"final missing "<<best<<"\n";
}
