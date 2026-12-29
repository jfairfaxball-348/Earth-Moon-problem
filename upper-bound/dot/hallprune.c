// nauty geng PRUNE hook: every completion of a pruned partial Q has either
// an independent set of size 8 or a uniform Hall-safe matching partition.
// Compile into geng, see ORDER_19_PRUNED_SEARCH.md. Supports order of Q=11 or 12.
#include "gtools.h"
#include <stdint.h>
#include <stdio.h>
static uint64_t called[16],matched[16],has8[16];
static int pop(unsigned x){return __builtin_popcount(x);}
static int bitidx(unsigned x){return __builtin_ctz(x);}
static int vc(unsigned S,int k,const unsigned a[]){
 unsigned v=S;
 while(v){int i=bitidx(v);unsigned t=S&a[i];if(t){if(k==0)return 0;return vc(S^(1u<<i),k-1,a)||vc(S^(t&-t),k-1,a);}v&=v-1;}
 return 1;
}
static int match(unsigned S,int k,int skip,const unsigned a[]){
 if(k==0)return 1;
 if(pop(S)<2*k)return 0;
 int v=-1,best=99;
 for(unsigned z=S;z;z&=z-1){int i=bitidx(z),d=pop(a[i]&S);if(d<best){best=d;v=i;if(!d)break;}}
 unsigned R=S^(1u<<v);
 for(unsigned z=a[v]&R;z;z&=z-1)if(match(R^(z&-z),k-1,skip,a))return 1;
 return skip>0&&match(R,k,skip-1,a);
}
int hallprune(graph *g,int n,int maxn){
 called[n]++;
 if(maxn!=11&&maxn!=12)return 0;
 if(n<9)return 0;
 unsigned a[12]={0},b[12]={0},S=(1u<<n)-1;
 int d[12],w[12],r=maxn-n,e=0;
 for(int i=0;i<n;i++){
  for(int j=0;j<n;j++)if(ISELEMENT(&g[i],j))a[i]|=1u<<j;
  d[i]=pop(a[i]);e+=d[i];
 }
 e/=2;
 if(n>=8&&vc(S,n-8,a)){has8[n]++;return 1;}
 int k=maxn-7;
 if(n<2*k)return 0;
 // c_i <= min(6, d_Q(i) + 9 - maxn). Upper-bound future degrees by d+r.
 int oldbig=0;
 for(int i=0;i<n;i++){
  w[i]=d[i]+r+9-maxn;if(w[i]>6)w[i]=6;
  if(w[i]<0)return 0; // impossible valid degree, geng handles it
  if(w[i]>=6)oldbig++;
 }
 if(oldbig>1)return 0;
 // A new vertex with possible weight six has degree >= maxn-3.
 // t such new vertices need at least (maxn-3)*t - binom(t,2) new edges.
 int maxe=(maxn==12?29:22);
 int newbig=0;
 for(int t=1;t<=r;t++)if(e+(maxn-3)*t-t*(t-1)/2<=maxe)newbig=t;
 if(oldbig+newbig>1)return 0;
 for(int i=0;i<n;i++)for(unsigned z=a[i];z;z&=z-1){int j=bitidx(z);if(w[i]+w[j]<=5)b[i]|=1u<<j;}
 if(match(S,k,n-2*k,b)){matched[n]++;return 1;}
 return 0;
}
void hallsummary(nauty_counter nout,double cpu){
 for(int n=1;n<=12;n++)if(called[n])fprintf(stderr,"PRUNE n=%d calls=%llu matched=%llu K8S=%llu\n",n,(unsigned long long)called[n],(unsigned long long)matched[n],(unsigned long long)has8[n]);
}
