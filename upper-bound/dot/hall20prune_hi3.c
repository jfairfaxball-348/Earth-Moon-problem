// Stronger safe partial clique packing, Q order13 q=36..37, F order20 e76.
// Every selected part has upper capacity <=6. Two possible six-capacity
// parts cannot coexist if the lower capacity of all remaining old vertices >2.
#include "gtools.h"
#include <stdint.h>
#include <stdio.h>
static uint64_t calls[14],safe[14],k8[14];
static int pc(unsigned x){return __builtin_popcount(x);}
static int ix(unsigned x){return __builtin_ctz(x);}
static int vc(unsigned S,int k,const unsigned a[]){
 for(unsigned z=S;z;z&=z-1){int i=ix(z);unsigned t=a[i]&S;if(t){if(!k)return 0;return vc(S^(1u<<i),k-1,a)||vc(S^(t&-t),k-1,a);}}return 1;
}
static int nold,nnew,eold,W[13],L[13],Lsum;
static unsigned groups[7]; 
static int sum(const int w[],unsigned S){int x=0;for(unsigned z=S;z;z&=z-1)x+=w[ix(z)];return x;}
static int safe_partition(unsigned left,int ng){
 unsigned big[7];int b=0;
 for(int j=0;j<ng;j++)if(sum(W,groups[j])>=6)big[b++]=groups[j];
 for(unsigned z=left;z;z&=z-1)if(W[ix(z)]>=6)big[b++]=z&-z;
 // Treat each future singleton as having upper weight six if its
 // degree can be >=10. Future vertices have lower weight zero.
 if(nnew&&eold+10<=37)for(int i=0;i<nnew;i++)big[b++]=1u<<(nold+i);
 for(int i=0;i<b;i++)for(int j=i+1;j<b;j++){
  unsigned U=big[i]|big[j],future=U>>nold;
  if(pc(future)==2&&eold+19>37)continue;
  if(Lsum-sum(L,U&((1u<<nold)-1))>2)continue;
  return 0;
 }
 return 1;
}
static int match(unsigned S,int k,int ng,const unsigned a[]){
 if(!k)return safe_partition(S,ng);
 if(pc(S)<2*k)return 0;
 int v=-1,best=99;for(unsigned z=S;z;z&=z-1){int i=ix(z),d=pc(a[i]&S);if(d<best){best=d;v=i;if(!d)break;}}
 unsigned R=S^(1u<<v);
 for(unsigned z=a[v]&R;z;z&=z-1){groups[ng]=(1u<<v)|(z&-z);if(match(R^(z&-z),k-1,ng+1,a))return 1;}
 // A skipped vertex is a singleton. Retain it as a group!
 if(pc(S)>2*k){groups[ng]=1u<<v;return match(R,k,ng+1,a);}
 return 0;
}
int hall20prune(graph *g,int n,int maxn){
 if(maxn!=13||n<9)return 0;
 calls[n]++;unsigned a[13]={0},b[13]={0},S=(1u<<n)-1;int d[13],e=0;
 nold=n;nnew=13-n;Lsum=0;
 for(int i=0;i<n;i++){for(int j=0;j<n;j++)if(ISELEMENT(&g[i],j))a[i]|=1u<<j;d[i]=pc(a[i]);e+=d[i];W[i]=d[i]+9-n;if(W[i]>6)W[i]=6;if(W[i]<0)return 0;L[i]=d[i]>5?d[i]-5:0;Lsum+=L[i];}
 eold=e/2;
 if(n<=10&&vc(S,n-8,a)){k8[n]++;return 1;}
 for(int i=0;i<n;i++)for(unsigned z=a[i];z;z&=z-1){int j=ix(z);if(W[i]+W[j]<=6)b[i]|=1u<<j;}
 if(n>=12&&match(S,6,0,b)){safe[n]++;return 1;}
 unsigned tri[286];int nt=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(a[i]>>j&1)
 for(int k=j+1;k<n;k++)if((a[i]>>k&1)&&(a[j]>>k&1)&&W[i]+W[j]+W[k]<=6){
  unsigned R=(1u<<i)|(1u<<j)|(1u<<k);tri[nt++]=R;
  groups[0]=R;if(n>=11&&match(S^R,4,1,b)){safe[n]++;return 1;}
 }
 for(int i=0;i<nt;i++)for(int j=i+1;j<nt;j++)if(!(tri[i]&tri[j])){
  unsigned R=tri[i]|tri[j];groups[0]=tri[i];groups[1]=tri[j];
  if(n>=10&&match(S^R,2,2,b)){safe[n]++;return 1;}
  for(int k=j+1;k<nt;k++)if(!(tri[k]&R)){groups[2]=tri[k];if(safe_partition(S^(R|tri[k]),3)){safe[n]++;return 1;}}
 }
 if(n>=10)for(int i=0;i<nt;i++){
  unsigned R=tri[i],v=R;int wsum=0,common=S;
  for(;v;v&=v-1){int j=ix(v);wsum+=W[j];common&=a[j];}
  for(unsigned z=common;z;z&=z-1)if(wsum+W[ix(z)]<=6){unsigned G=R|(z&-z);groups[0]=G;if(match(S^G,3,1,b)){safe[n]++;return 1;}}
 }
 return 0;
}
void hall20summary(nauty_counter nout,double cpu){for(int n=9;n<=13;n++)fprintf(stderr,"PRUNE n=%d calls=%llu matched=%llu K8S=%llu\n",n,(unsigned long long)calls[n],(unsigned long long)safe[n],(unsigned long long)k8[n]);}
