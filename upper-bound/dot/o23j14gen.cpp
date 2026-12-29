// Generate all admissible order23 J14 exterior missing graph/degree-flag profiles.
#include <bits/stdc++.h>
using namespace std;
using U=uint32_t;
int pc(U x){return __builtin_popcount(x);}
int main(int argc,char**argv){
 int mode=46;
 vector<pair<int,int>> E;int idx[9][9];
 memset(idx,-1,sizeof idx);for(int i=0;i<9;i++)for(int j=i+1;j<9;j++)if(i<5){idx[i][j]=idx[j][i]=E.size();E.emplace_back(i,j);}
 assert(E.size()==30);
 vector<array<int,9>> perms; vector<array<U,30>> maps;
 array<int,5>A={0,1,2,3,4};do{array<int,4>B={5,6,7,8};do{
  array<int,9> p;copy(A.begin(),A.end(),p.begin());copy(B.begin(),B.end(),p.begin()+5);
  perms.push_back(p);array<U,30> m;for(int k=0;k<30;k++)m[k]=1u<<idx[p[E[k].first]][p[E[k].second]];maps.push_back(m);
 }while(next_permutation(B.begin(),B.end()));}while(next_permutation(A.begin(),A.end()));
 vector<uint64_t> vis(1u<<24,0);long long graphs=0,raw=0,emitted=0,counts[10]{};
 int lo=0,hi=8;
 for(int r=lo;r<=hi;r++){
  long long gcount=0,ecount=0,rawcount=0,visited=0;U full=(1u<<30)-1;
  for(U R=(1u<<r)-1;;){
   if(!(vis[R>>6]>>(R&63)&1)){
    graphs++;gcount++;
    vector<int> aut;vector<int> bits;
    for(U Z=R;Z;Z&=Z-1)bits.push_back(__builtin_ctz(Z));
    for(int i=0;i<(int)perms.size();i++){
     U S=0;for(int k:bits)S|=maps[i][k];if(!(vis[S>>6]>>(S&63)&1)){vis[S>>6]|=1ull<<(S&63);visited++;}
     if(S==R)aut.push_back(i);
    }
    int m[9]{};int missing[9]{};int adj[9]{};
    for(int k=0;k<30;k++){auto [i,j]=E[k];if(R>>k&1){m[i]++;m[j]++;missing[i]|=1<<j;missing[j]|=1<<i;}else{adj[i]|=1<<j;adj[j]|=1<<i;}}
    vector<int> ind4;for(int H=0;H<512;H++)if(pc(H)==4){bool ok=true;for(int i=0;i<9;i++)if((H>>i&1)&&(adj[i]&H))ok=false;if(ok)ind4.push_back(H);}
    function<vector<int>(int)> comps=[&](int S){vector<int>V;while(S){int C=S&-S;for(int last=0;last!=C;){last=C;for(int u=0;u<9;u++)if(C>>u&1)C|=adj[u]&S;}V.push_back(C);S^=C;}return V;};
    function<bool(int)> gallai=[&](int S){
     if(pc(S)<=2)return true;auto V=comps(S);if(V.size()>1){for(int C:V)if(!gallai(C))return false;return true;}
     for(int u=0;u<9;u++)if(S>>u&1){V=comps(S^(1<<u));if(V.size()>1){for(int C:V)if(!gallai(C|(1<<u)))return false;return true;}}
     bool cl=true,cy=pc(S)%2;for(int u=0;u<9;u++)if(S>>u&1){int d=pc(adj[u]&S);cl&=d==pc(S)-1;cy&=d==2;}return cl||cy;
    };
    bool flagseen[512]{};
    for(int H=0;H<512;H++){
     if(flagseen[H])continue;
     for(int i:aut){int H2=0;for(int u=0;u<9;u++)if(H>>u&1)H2|=1<<perms[i][u];flagseen[H2]=true;}
     int g=pc(H>>5),h=pc(H);if(g==0)continue;
     bool ok=true;for(int u=0;u<5;u++)if(!(H>>u&1)&&m[u]==0)ok=false;if(!ok)continue;
     for(int S:ind4)if(pc(S&H)>g)ok=false;if(!ok)continue;
     int mh=0,ml=0;for(int t=5;t<9;t++)(H>>t&1?mh:ml)+=m[t];
     vector<tuple<int,int,int>> profiles;
     for(int EE=87;EE<=88;EE++){
      if(h<max(0,2*EE-175)||h>2*EE-161||2*EE-161-h>14)continue;
      for(int j=mode;j<=56;j++){
       int z=EE-33-j-r-h;if(z<0)continue;
       if(g<=3){
        if(2*(EE+j-132-2*g)+2*(r-mh-ml)+ml+2*z>0)continue;
        if(g==2&&EE+j==136)continue;
        if(g==3&&EE+j+r-mh+z>137)continue;
       }
       profiles.emplace_back(EE,j,z);
      }
     }
     if(profiles.empty()||!gallai(511^H))continue;
     raw++;rawcount++;
     // one row per exact orbit + flags, including all admissible E,j,z profiles
     cout<<r<<" "<<R<<" "<<H;
     for(auto [EE,j,z]:profiles)cout<<" "<<EE<<":"<<j<<":"<<z;
     cout<<"\n";emitted++;ecount++;
    }
   }
   if(r==0||R==((full>> (30-r))<<(30-r)))break;
   U x=R&-R,y=R+x;R=(((R&~y)/x)>>1)|y;
  }
  cerr<<"r="<<r<<" graphs="<<gcount<<" labelled="<<visited<<" flags="<<ecount<<"\n";
 }
 cerr<<"total graphs="<<graphs<<" flags="<<emitted<<"\n";
}
