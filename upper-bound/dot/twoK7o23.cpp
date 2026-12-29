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
  bool fail=false;
  for(int u=0;u<=b[0]&&!fail;u++)for(int v=0;v<=b[1]&&!fail;v++)for(int w=0;w<=b[2]&&!fail;w++){
   int k=u+v+w;if(!k)continue;
   int need=8-k;
   if(u&&need>2)continue;
   int cnt[3]{};
   for(int j=0;j<7;j++){int req=u+(t[j]>=1?v:0)+(t[j]>=2?w:0);if(req<=a[j])cnt[t[j]]++;}
   int high=cnt[1]+(w?0:cnt[2]);if(v)high=min(high,1);
   int m=cnt[0]+high;if(u)m=min(m,2);
   if(m>=need)fail=true;
  }
  if(!fail)return true;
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
 int d[9]{},a[9]{},p[9]{},q[9]{},tot[9]{},ord[9]{};
 int num=0,r,ep,hp,hq,hr,EE;string g;vector<pair<int,int>>ed;vector<array<int,7>>parts;
 G(string s):g(s){for(int j=1,k=0;j<9;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1){a[i]|=1<<j;a[j]|=1<<i;d[i]++;d[j]++;num++;ed.push_back({i,j});}
 for(int i=0;i<9;i++)ord[i]=i;sort(ord,ord+9,[&](int u,int v){return d[u]>d[v];});
 for(auto[u,v]:ed)for(auto[x,y]:ed)if(make_pair(u,v)<make_pair(x,y)&&u!=x&&u!=y&&v!=x&&v!=y){array<int,7>P{(1<<u)|(1<<v),(1<<x)|(1<<y)};int k=2;for(int i=0;i<9;i++)if(!((P[0]|P[1])>>i&1))P[k++]=1<<i;parts.push_back(P);}
 for(int u=0;u<9;u++)for(int v=u+1;v<9;v++)for(int w=v+1;w<9;w++)if((a[u]>>v&1)&&(a[u]>>w&1)&&(a[v]>>w&1)){array<int,7>P{(1<<u)|(1<<v)|(1<<w)};int k=1;for(int i=0;i<9;i++)if(!(P[0]>>i&1))P[k++]=1<<i;parts.push_back(P);}
 }
 vector<int> comps(int S){vector<int>V;while(S){int R=S&-S;for(int prev=0;prev!=R;){prev=R;for(int i=0;i<9;i++)if(R>>i&1)R|=(511^a[i]^(1<<i))&S;}V.push_back(R);S^=R;}return V;}
 bool gallai(int S){
  if(pc(S)<=2)return true;auto V=comps(S);if(V.size()>1){for(int x:V)if(!gallai(x))return false;return true;}
  for(int u=0;u<9;u++)if(S>>u&1){V=comps(S^(1<<u));if(V.size()>1){for(int x:V)if(!gallai(x|(1<<u)))return false;return true;}}
  bool cl=true,cy=pc(S)%2;for(int u=0;u<9;u++)if(S>>u&1){int v=pc((511^a[u]^(1<<u))&S);cl&=v==pc(S)-1;cy&=v==2;}return cl||cy;
 }
 bool fast(int S){
  if(r>2)return false;int cap1=r==0?6:5,cap2=r==0?5:4;
  // only inspect fully assigned nontrivial parts.
  int goodpair[36],n=0;for(auto[u,v]:ed)if((S>>u&1)&&(S>>v&1)&&p[u]+p[v]<=cap2&&q[u]+q[v]<=cap2){int M=(1<<u)|(1<<v);for(int i=0;i<n;i++)if(!(M&goodpair[i]))return true;goodpair[n++]=M;}
  for(int u=0;u<9;u++)if(S>>u&1)for(int v=u+1;v<9;v++)if((S>>v&1)&&(a[u]>>v&1))for(int w=v+1;w<9;w++)if((S>>w&1)&&(a[u]>>w&1)&&(a[v]>>w&1)&&p[u]+p[v]+p[w]<=cap1&&q[u]+q[v]+q[w]<=cap1)return true;
  return false;
 }
 bool leaf(){
  leaves++;
  vector<array<pair<int,int>,7>> C;
  for(auto P:parts){array<pair<int,int>,7>K{};bool ok=true;for(int j=0;j<7;j++){for(int v=0;v<9;v++)if(P[j]>>v&1){K[j].first+=p[v];K[j].second+=q[v];}if(K[j].first>6||K[j].second>6)ok=false;}if(ok)C.push_back(K);}
  for(int bp:hists(r))for(int bq:hists(r)){
   bool ok=false;for(auto &D:C)if(can(D,r,bp,bq)){ok=true;break;}
   if(!ok){bad++;if(bad<=10000){cout<<g<<" "<<EE<<" "<<hp<<" "<<hq<<" "<<ep<<" "<<r<<" "<<bp<<" "<<bq;for(int i=0;i<9;i++)cout<<" "<<p[i]<<":"<<q[i];cout<<"\n";}return false;}
  }
  safe++;return true;
 }
 void split(int k,int remain,int S){
  if(k==9){if(!remain)leaf();return;}
  int v=ord[k],lo=max(0,tot[v]-5),hi=min(5,tot[v]),minrest=0,maxrest=0;
  for(int i=k+1;i<9;i++){int u=ord[i];minrest+=max(0,tot[u]-5);maxrest+=min(5,tot[u]);}
  lo=max(lo,remain-maxrest);hi=min(hi,remain-minrest);
  for(p[v]=lo;p[v]<=hi;p[v]++){q[v]=tot[v]-p[v];if(fast(S|(1<<v)))early++;else split(k+1,remain-p[v],S|(1<<v));}
 }
 void run(){
  for(int S=0;S<512;S++)if(pc(S)==7){bool ok=true;for(int u=0;u<9;u++)if((S>>u&1)&&(a[u]&S)){ok=false;break;}if(ok)return;}
  if(parts.empty())return;
  for(EE=87;EE<=88;EE++)for(hp=6;hp<=7;hp++)for(hq=hp;hq<=7;hq++){
   hr=2*EE-161-hp-hq;if(hr<0||hr>9)continue;r=EE-69-hr-num;if(r<0||r>min(7+hp,7+hq))continue;
   for(ep=0;ep<512;ep++)if(pc(ep)==hr&&gallai(511^ep)){
    bool ok=true;for(int i=0;i<9;i++){tot[i]=d[i]-1+(ep>>i&1);if(tot[i]<0||tot[i]>10)ok=false;}if(!ok)continue;
    if(accumulate(tot,tot+9,0)!=14+hp+hq-2*r)abort();
    configs++;split(0,7+hp-r,0);
   }
  }
 }
};
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);string s;while(cin>>s){graphs++;G(s).run();if(graphs%100==0)cerr<<"at "<<graphs<<" configs "<<configs<<" leaves "<<leaves<<" early "<<early<<" safe "<<safe<<" bad "<<bad<<" cache "<<cache.size()<<"\n";}
 cerr<<"FINAL graphs "<<graphs<<" configs "<<configs<<" leaves "<<leaves<<" early "<<early<<" safe "<<safe<<" bad "<<bad<<" cache "<<cache.size()<<"\n";}
