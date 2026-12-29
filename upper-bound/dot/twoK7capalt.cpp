// Capacity-only sufficient colouring filter for two disjoint K7s in order22.
// R has8 vertices. Q is complement on R, each vertex cP+cQ=d_Q+epsilon.
#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
int pc(int x){return __builtin_popcount((unsigned)x);}
struct Key{U colors;int r,bp,bq;bool operator==(const Key&o)const{return colors==o.colors&&r==o.r&&bp==o.bp&&bq==o.bq;}};
struct Hash{size_t operator()(const Key&k)const{return k.colors*0x9e3779b97f4a7c15ull + (k.r*64+k.bp*8+k.bq);}};
unordered_map<Key,bool,Hash> cache;
vector<int> hists(int r){vector<int>b;for(int t=0;t<=7;t++)if(r-2*t>=0&&7-r+t>=0)b.push_back(t);return b;}
bool one(const array<pair<int,int>,7>&C,int r,int b2){
 int b[3]={7-r+b2,r-2*b2,b2};
 for(int ex=-1;ex<7;ex++){
  int t[7],a[7];bool ok=true;
  for(int j=0;j<7;j++){a[j]=C[j].first;t[j]=5+(j==ex)-C[j].second;if(t[j]<0)ok=false;t[j]=min(2,t[j]);}
  if(!ok)continue;
  bool bad=false;
  for(int J=1;J<128&&!bad;J++){
   int k=8-pc(J),need=k,s[3]{};
   // Row types admissible only if required R forbiddances fit remaining slots.
   // Prefer highest b: this minimizes simultaneously every prefix s0+...+s_t.
   for(int btype=2;btype>=0;btype--){
    int c=0;for(int j=0;j<7;j++)if((J>>j&1)&&t[j]>=btype)c++;
    if(c<=2-btype){s[btype]=min(need,b[btype]);need-=s[btype];}
   }
   if(need)continue;
   bool fit=true;for(int j=0;j<7;j++)if(J>>j&1){int z=0;for(int i=0;i<=t[j];i++)z+=s[i];if(z>a[j])fit=false;}
   if(fit)bad=true;
  }
  if(!bad)return true;
 }
 return false;
}
bool can(const array<pair<int,int>,7>&C,int r,int bp,int bq){
 array<int,7> s;for(int i=0;i<7;i++)s[i]=(C[i].first<<4)|C[i].second;sort(s.begin(),s.end());U key=0;for(int v:s)key=(key<<8)|v;
 Key k{key,r,bp,bq};auto it=cache.find(k);if(it!=cache.end())return it->second;
 bool ok=one(C,r,bp);if(!ok){array<pair<int,int>,7>D;for(int i=0;i<7;i++)D[i]={C[i].second,C[i].first};ok=one(D,r,bq);}
 if(cache.size()>1500000)cache.clear();cache.emplace(k,ok);return ok;
}
long long graphs=0,configs=0,leaves=0,early=0,safe=0,bad=0;
struct G{
 int d[8]{},a[8]{},p[8]{},q[8]{},tot[8]{},ord[8]{};
 int num=0,r,ep,hp,hq,hr,EE;string g;vector<pair<int,int>> ed;
 G(string s):g(s){for(int j=1,k=0;j<8;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1){a[i]|=1<<j;a[j]|=1<<i;d[i]++;d[j]++;num++;ed.push_back({i,j});}
 for(int i=0;i<8;i++)ord[i]=i;sort(ord,ord+8,[&](int u,int v){return d[u]>d[v];});}
 bool leaf(){
  leaves++;
  for(int bp:hists(r))for(int bq:hists(r)){
   bool ok=false;
   for(auto [i,j]:ed){
    if(p[i]+p[j]>6||q[i]+q[j]>6)continue;
    array<pair<int,int>,7>C;C[0]={p[i]+p[j],q[i]+q[j]};int z=1;for(int t=0;t<8;t++)if(t!=i&&t!=j)C[z++]={p[t],q[t]};
    if(can(C,r,bp,bq)){ok=true;break;}
   }
   if(!ok){bad++;if(bad<=10000){
    cout<<g<<" "<<EE<<" "<<hp<<" "<<hq<<" "<<ep<<" "<<r<<" "<<bp<<" "<<bq;
    for(int i=0;i<8;i++)cout<<" "<<p[i]<<":"<<q[i];cout<<"\n";}
    return false;}
  }
  safe++;return true;
 }
 void split(int k,int remain){
  if(k==8){if(remain==0)leaf();return;}
  int v=ord[k],lo=max(0,tot[v]-5),hi=min(5,tot[v]);
  int minrest=0,maxrest=0;for(int i=k+1;i<8;i++){int u=ord[i];minrest+=max(0,tot[u]-5);maxrest+=min(5,tot[u]);}
  lo=max(lo,remain-maxrest);hi=min(hi,remain-minrest);
  for(p[v]=lo;p[v]<=hi;p[v]++){
   q[v]=tot[v]-p[v];bool ok=true;
   if(r<=2){for(int i=0;i<k;i++){int u=ord[i];if((a[v]>>u&1)&&p[v]+p[u]<=(r==0?6:5)&&q[v]+q[u]<=(r==0?6:5)){ok=false;break;}}}
   if(ok)split(k+1,remain-p[v]);else early++;
  }
 }
 void run(){
  // no third K7: Q has no independent seven-set.
  for(int v=0;v<8;v++){bool zero=true;for(auto[u,w]:ed)if(u!=v&&w!=v){zero=false;break;}if(zero)return;}
  for(EE=83;EE<=88;EE++)for(hp=6;hp<=7;hp++)for(hq=hp;hq<=7;hq++){
   hr=2*EE-154-hp-hq;if(hr<0||hr>8)continue;r=EE-70-hr-num;if(r<0||r>min(7+hp,7+hq))continue;
   for(ep=0;ep<256;ep++)if(pc(ep)==hr){
    for(int i=0;i<8;i++)tot[i]=d[i]+(ep>>i&1);
    if(accumulate(tot,tot+8,0)!=14+hp+hq-2*r)abort();
    configs++;split(0,7+hp-r);
   }
  }
 }
};
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);string s;while(cin>>s){graphs++;G(s).run();if(graphs%100==0)cerr<<"at "<<graphs<<" configs "<<configs<<" leaves "<<leaves<<" early "<<early<<" safe "<<safe<<" bad "<<bad<<" cache "<<cache.size()<<"\n";}
 cerr<<"FINAL graphs "<<graphs<<" configs "<<configs<<" leaves "<<leaves<<" early "<<early<<" safe "<<safe<<" bad "<<bad<<" cache "<<cache.size()<<"\n";}
