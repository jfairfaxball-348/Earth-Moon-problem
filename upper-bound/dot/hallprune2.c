// Independent maxn=12 geng hook. Only orders 11 and 12 are pruned.
#include "gtools.h"
#include <stdint.h>
#include <stdio.h>
static uint64_t calls[13],safe[13],k8[13];
static int pc(unsigned x){return __builtin_popcount(x);}
static unsigned edges[66];static int ne;
static int disjoint(int first,unsigned used,int need){
 if(!need)return 1;
 for(int i=first;i<ne;i++)if(!(edges[i]&used)&&disjoint(i+1,used|edges[i],need-1))return 1;
 return 0;
}
int hallprune2(graph *g,int n,int maxn){
 if(maxn!=12||n<11)return 0;
 calls[n]++;
 unsigned a[12]={0};int d[12],E=0,base=1<<n;
 for(int i=0;i<n;i++){for(int j=0;j<n;j++)if(ISELEMENT(&g[i],j))a[i]|=1<<j;d[i]=pc(a[i]);E+=d[i];}
 E/=2;
 // Independent version deliberately leaves all independent-8 checks to the final filter.
 int W[12],big=0;
 for(int i=0;i<n;i++){W[i]=d[i]+12-n-3;if(W[i]>6)W[i]=6;if(W[i]<0)return 0;big+=W[i]>=6;}
 if(n==11&&E+9<=29)big++; // future vertex could have degree at least nine
 if(big>1)return 0;
 ne=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if((a[i]>>j&1)&&W[i]+W[j]<=5)edges[ne++]=(1<<i)|(1<<j);
 if(disjoint(0,0,5)){safe[n]++;return 1;}
 return 0;
}
void hallsummary2(nauty_counter nout,double cpu){for(int n=11;n<=12;n++)fprintf(stderr,"CHECK_PRUNE n=%d calls=%llu matched=%llu K8S=%llu\n",n,(unsigned long long)calls[n],(unsigned long long)safe[n],(unsigned long long)k8[n]);}
