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
 int d[9]{},a[9]{},p[9]{},q[9]{},tot[9]{},ord[9]{};
 int num=0,r,ep,hp,hq,hr,EE;string g;vector<pair<int,int>>ed;vector<array<int,7>>parts;
 G(string s):g(s){for(int j=1,k=0;j<9;j++)for(int i=0;i<j;i++,k++)if((s[1+k/6]-63)>>(5-k%6)&1){a[i]|=1<<j;a[j]|=1<<i;d[i]++;d[j]++;num++;ed.push_back({i,j});}
 for(int i=0;i<9;i++)ord[i]=i;sort(ord,ord+9,[&](int u,int v){return d[u]>d[v];});
 for(auto[u,v]:ed)for(auto[x,y]:ed)if(make_pair(u,v)<make_pair(x,y)&&u!=x&&u!=y&&v!=x&&v!=y){array<int,7>P{(1<<u)|(1<<v),(1<<x)|(1<<y)};int k=2;for(int i=0;i<9;i++)if(!((P[0]|P[1])>>i&1))P[k++]=1<<i;parts.push_back(P);}
 for(int u=0;u<9;u++)for(int v=u+1;v<9;v++)for(int w=v+1;w<9;w++)if((a[u]>>v&1)&&(a[u]>>w&1)&&(a[v]>>w&1)){array<int,7>P{(1<<u)|(1<<v)|(1<<w)};int k=1;for(int i=0;i<9;i++)if(!(P[0]>>i&1))P[k++]=1<<i;parts.push_back(P);}
 }
 bool gallai(int S){
  int disc[9]{},low[9]{},clk=0;vector<pair<int,int>>st;bool ok=true;
  function<void(int,int)>dfs=[&](int u,int par){disc[u]=low[u]=++clk;for(int v=0;v<9;v++)if(v!=u&&v!=par&&(S>>v&1)&&!(a[u]>>v&1)){
   if(!disc[v]){st.push_back({u,v});dfs(v,u);low[u]=min(low[u],low[v]);if(low[v]>=disc[u]){
    int d[9]{},M=0,e=0;while(true){auto[x,y]=st.back();st.pop_back();d[x]++;d[y]++;M|=(1<<x)|(1<<y);e++;if(x==u&&y==v)break;}
    int k=pc(M);bool cl=2*e==k*(k-1),cy=k%2;for(int w=0;w<9;w++)if(M>>w&1)cy&=d[w]==2;ok&=cl||cy;
   }}else if(disc[v]<disc[u]){st.push_back({u,v});low[u]=min(low[u],disc[v]);}
  }};
  for(int u=0;u<9;u++)if((S>>u&1)&&!disc[u])dfs(u,-1);return ok;
 }
 bool fast(int S){
  if(r>2)return false;
  for(auto P:parts){int n=pc(P[0]);int lim=(r==0?6:5)-(n==2);bool ok=true;
   for(int M:P)if(pc(M)>1){if((M&S)!=M){ok=false;break;}int x=0,y=0;for(int v=0;v<9;v++)if(M>>v&1){x+=p[v];y+=q[v];}ok&=x<=lim&&y<=lim;}if(ok)return true;}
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
