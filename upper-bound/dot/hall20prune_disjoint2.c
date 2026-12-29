// Exploratory hereditary Hall clique packing for Q order 13, F order20 e76.
// Disjoint K7 lemma implies c_i<=5; at most one nonsingleton group cap six.
// In each partial graph upper c_i=min(5,d_i+13-n-4). Find disjoint
// edge/triangle/K4 cliques of total savings 6. Remaining vertices are singles.
#include "gtools.h"
#include <stdint.h>
#include <stdio.h>
static uint64_t calls[14],safe[14],k8[14];
static int pc(unsigned x){return __builtin_popcount(x);}
static int ix(unsigned x){return __builtin_ctz(x);}
static int vc(unsigned S,int k,const unsigned a[]){
 for(unsigned z=S;z;z&=z-1){int i=ix(z);unsigned t=a[i]&S;if(t){if(!k)return 0;return vc(S^(1u<<i),k-1,a)||vc(S^(t&-t),k-1,a);}}return 1;
}
static int Wglobal[13];
static int match(unsigned S,int k,int big,const unsigned a[]){
 if(!k)return 1;if(pc(S)<2*k)return 0;
 int v=-1,best=99;for(unsigned z=S;z;z&=z-1){int i=ix(z),d=pc(a[i]&S);if(d<best){best=d;v=i;if(!d)break;}}
 unsigned R=S^(1u<<v);
 for(unsigned z=a[v]&R;z;z&=z-1)if(big+(Wglobal[v]+Wglobal[ix(z)]==6)<=1&&match(R^(z&-z),k-1,big+(Wglobal[v]+Wglobal[ix(z)]==6),a))return 1;
 return pc(S)>2*k&&match(R,k,big,a);
}
int hall20prune(graph *g,int n,int maxn){
 if(maxn!=13||n<9)return 0;
 calls[n]++;unsigned a[13]={0},b[13]={0},S=(1u<<n)-1;int w[13],d[13],e=0;
 for(int i=0;i<n;i++){for(int j=0;j<n;j++)if(ISELEMENT(&g[i],j))a[i]|=1u<<j;d[i]=pc(a[i]);e+=d[i];w[i]=d[i]+9-n;if(w[i]>5)w[i]=5;if(w[i]<0)return 0;}
 e/=2;
 // Keep the K8 check at final filter; cheap at n=9/10 only.
 if(n<=10&&vc(S,n-8,a)){k8[n]++;return 1;}
 // This version is sound through Csum=14 using at most one cap-six part.
 int cap=6;for(int i=0;i<n;i++)Wglobal[i]=w[i];
 for(int i=0;i<n;i++)for(unsigned z=a[i];z;z&=z-1){int j=ix(z);if(w[i]+w[j]<=cap)b[i]|=1u<<j;}
 if(n>=12&&match(S,6,0,b)){safe[n]++;return 1;}
 unsigned tri[286];int bigtri[286];int nt=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(a[i]>>j&1)
 for(int k=j+1;k<n;k++)if((a[i]>>k&1)&&(a[j]>>k&1)&&w[i]+w[j]+w[k]<=cap){
  unsigned R=(1u<<i)|(1u<<j)|(1u<<k);tri[nt]=R;bigtri[nt++]=(w[i]+w[j]+w[k]==6);
  if(n>=11&&match(S^R,4,bigtri[nt-1],b)){safe[n]++;return 1;}
 }
 // two triangles + two disjoint edges, or three triangles
 for(int i=0;i<nt;i++)for(int j=i+1;j<nt;j++)if(!(tri[i]&tri[j])){
  unsigned R=tri[i]|tri[j];int big=bigtri[i]+bigtri[j];if(big>1)continue;if(n>=10&&match(S^R,2,big,b)){safe[n]++;return 1;}
  for(int k=j+1;k<nt;k++)if(!(tri[k]&R)&&big+bigtri[k]<=1){safe[n]++;return 1;}
 }
 // K4 + three disjoint edges; also two K4s, not needed for pruning.
 if(n>=10)for(int i=0;i<nt;i++){
  unsigned R=tri[i],v=R;int wsum=0,common=S;
  for(;v;v&=v-1){int j=ix(v);wsum+=w[j];common&=a[j];}
  for(unsigned z=common;z;z&=z-1)if(wsum+w[ix(z)]<=cap&&match(S^(R|(z&-z)),3,(wsum+w[ix(z)]==6),b)){safe[n]++;return 1;}
 }
 return 0;
}
void hall20summary(nauty_counter nout,double cpu){for(int n=9;n<=13;n++)fprintf(stderr,"PRUNE n=%d calls=%llu matched=%llu K8S=%llu\n",n,(unsigned long long)calls[n],(unsigned long long)safe[n],(unsigned long long)k8[n]);}
