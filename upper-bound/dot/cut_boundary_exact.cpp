#include<bits/stdc++.h>
using namespace std;using U=uint64_t;int r,n,nD,nO,W,bud,w[11],eid[11][11],ea[55],eb[55],adj[11],deg[11],AA[11],row[11],mw[2048];U B,All,inc[11]; vector<int> dmin[8];vector<U> constraints;long long total,eligible,safe,failed,nodes,limits;int task;
int pc(int m){return __builtin_popcount((unsigned)m);}int pu(U m){return __builtin_popcountll(m);}
void parts(int x,int hi,vector<int>&v,vector<vector<int>>&out){if(!x){out.push_back(v);return;}for(int a=min(x,hi);a>=1;a--){v.push_back(a);parts(x-a,a,v,out);v.pop_back();}}
bool hazard(U A){
 int es[5],k=0;for(U q=A;q;q&=q-1)es[k++]=__builtin_ctzll(q);
 for(int z=1;z<(1<<k);z++)if(pc(z)>=2){int P=0;for(int i=0;i<k;i++)if(z>>i&1){P|=1<<ea[es[i]];P|=1<<eb[es[i]];}if(pc(P)>8)continue;bool ok=true;
 for(int q=P;q;q&=q-1){int a=__builtin_ctz((unsigned)q);if(pc((adj[a]|AA[a])&P)!=pc(P)-1||pc(AA[a]&P)<w[a]-1){ok=false;break;}}if(ok)return true;}
 return false;
}
long long jobnodes;bool limit;
bool solve(U A,int nb){nodes++;jobnodes++;if(jobnodes>200000){limit=true;return false;}if(nb>=2&&hazard(A))return false;
 U best=0,avail=All&~(B|A);for(int a=0;a<n;a++)if(deg[a]>=w[a])avail&=~inc[a];
 int s=100;bool any=false;for(U c:constraints)if(!(c&A)){any=true;U d=c&avail;int k=pu(d);if(!k)return false;if(k<s){s=k;best=d;if(s==1)break;}}
 if(!any)return true;if(nb==bud)return false;
 // prefer edges within D; then higher coverage.
 vector<pair<int,int>> order;for(U q=best;q;q&=q-1){int e=__builtin_ctzll(q),score=(ea[e]<nD&&eb[e]<nD)?4:0;for(U c:constraints)if(!(c&A)&&(c>>e&1))score++;order.push_back({-score,e});}sort(order.begin(),order.end());
 for(auto [sc,e]:order){int a=ea[e],b=eb[e];deg[a]++;deg[b]++;AA[a]|=1<<b;AA[b]|=1<<a;bool ok=solve(A|(U(1)<<e),nb+1);AA[a]^=1<<b;AA[b]^=1<<a;deg[a]--;deg[b]--;if(ok)return true;if(limit)return false;}return false;
}
bool indep(int mask){for(int q=mask;q;q&=q-1)if(adj[__builtin_ctz((unsigned)q)]&mask)return false;return true;}
void check(){total++;vector<pair<int,int>> independentOutside;for(int rr=0;rr<(1<<nO);rr++){int R=rr<<nD;if(!indep(R))continue;int Nbr=0;for(int q=R;q;q&=q-1)Nbr|=adj[__builtin_ctz((unsigned)q)];Nbr&=(1<<nD)-1;if(mw[Nbr]<mw[R])return;independentOutside.push_back({R,Nbr});}
 eligible++;constraints.clear();for(auto [R,Nbr]:independentOutside){int th=7-mw[R];if(th<1)th=1;if(th>7)continue;for(int I:dmin[th])if(!(I&Nbr)){int P=R|I;U e=0;for(int q=P;q;q&=q-1){int a=__builtin_ctz((unsigned)q);for(int z=q&(q-1);z;z&=z-1)e|=U(1)<<eid[a][__builtin_ctz((unsigned)z)];}constraints.push_back(e);}}
 // Remove redundant supersets of edge constraints.
 sort(constraints.begin(),constraints.end(),[](U a,U b){int x=pu(a),y=pu(b);return x!=y?x<y:a<b;});vector<U>C;for(U c:constraints){bool ok=true;for(U d:C)if((c&d)==d){ok=false;break;}if(ok)C.push_back(c);}constraints=move(C);
 fill(deg,deg+n,0);fill(AA,AA+n,0);limit=false;jobnodes=0;bool ok=solve(0,0);if(ok)safe++;else if(limit)limits++;else{failed++;if(failed<=10){cout<<"RES "<<task<<" n "<<n<<" W "<<W<<" weights";for(int i=0;i<n;i++)cout<<" "<<w[i];cout<<" B "<<B<<" nodes "<<jobnodes<<endl;}}
}
void rows(int i,int lo){if(i==nD){check();return;}for(int mask=lo;mask<(1<<nO);mask++){row[i]=mask;U diff=0;for(int z=mask;z;z&=z-1){int b=nD+__builtin_ctz((unsigned)z);adj[i]|=1<<b;adj[b]|=1<<i;diff|=U(1)<<eid[i][b];}B|=diff;rows(i+1,i+1<nD&&w[i+1]==w[i]?mask:0);B^=diff;for(int z=mask;z;z&=z-1){int b=nD+__builtin_ctz((unsigned)z);adj[i]^=1<<b;adj[b]^=1<<i;}}}
void run(int rr,const vector<int>&D,const vector<int>&O){r=rr;bud=r-6;nD=D.size();nO=O.size();n=nD+nO;W=accumulate(D.begin(),D.end(),0);copy(D.begin(),D.end(),w);copy(O.begin(),O.end(),w+nD);total=eligible=safe=failed=nodes=limits=0;
 int e=0;fill(inc,inc+n,0);for(int a=0;a<n;a++)for(int b=a+1;b<n;b++,e++){eid[a][b]=eid[b][a]=e;ea[e]=a;eb[e]=b;inc[a]|=U(1)<<e;inc[b]|=U(1)<<e;}All=(U(1)<<e)-1;
 mw[0]=0;for(int m=1;m<(1<<n);m++)mw[m]=mw[m&(m-1)]+w[__builtin_ctz((unsigned)m)];
 for(auto &v:dmin)v.clear();for(int t=1;t<=7;t++)for(int I=1;I<(1<<nD);I++)if(mw[I]>=t){bool ok=true;for(int q=I;q;q&=q-1)if(mw[I]-w[__builtin_ctz((unsigned)q)]>=t)ok=false;if(ok)dmin[t].push_back(I);}
 vector<pair<int,int>> oe;for(int a=nD;a<n;a++)for(int b=a+1;b<n;b++)oe.emplace_back(a,b);
 // enumerate one canonical outside graph under permutations preserving weights.
 for(int m=0;m<(1<<(int)oe.size());m++){int perm[4];iota(perm,perm+nO,0);bool canon=true;do{bool eq=true;for(int a=0;a<nO;a++)if(O[a]!=O[perm[a]])eq=false;if(!eq)continue;int z=0;for(int j=0;j<(int)oe.size();j++)if(m>>j&1){int a=nD+perm[oe[j].first-nD],b=nD+perm[oe[j].second-nD];if(a>b)swap(a,b);for(int k=0;k<(int)oe.size();k++)if(oe[k]==make_pair(a,b))z|=1<<k;}if(z<m){canon=false;break;}}while(next_permutation(perm,perm+nO));if(!canon)continue;B=0;fill(adj,adj+n,0);for(int j=0;j<(int)oe.size();j++)if(m>>j&1){auto[a,b]=oe[j];B|=U(1)<<eid[a][b];adj[a]|=1<<b;adj[b]|=1<<a;}rows(0,0);}
 cout<<"TASK "<<task<<" r "<<r<<" W "<<W<<" D ";for(int x:D)cout<<x;cout<<" O ";for(int x:O)cout<<x;cout<<" total "<<total<<" eligible "<<eligible<<" safe "<<safe<<" FAIL "<<failed<<" limit "<<limits<<" nodes "<<nodes<<endl;
}
int main(int argc,char**argv){int lo=argc>1?atoi(argv[1]):0,hi=argc>2?atoi(argv[2]):INT_MAX;task=0;
 for(int r:{10,11})for(int W=7;W<=r;W++){vector<vector<int>> D,O;vector<int>v;parts(W,(r+1)/2,v,D);parts(r-W,(r+1)/2,v,O);for(auto d:D)for(auto o:O){bool weighted=false;for(int x:d)weighted|=x>1;for(int x:o)weighted|=x>1;if(!weighted)continue;task++;if(task>=lo&&task<=hi)run(r,d,o);}}cerr<<"tasks "<<task<<endl;}
