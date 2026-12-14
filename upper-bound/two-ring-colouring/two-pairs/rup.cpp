// Check every addition by reverse unit propagation. Deletions are unnecessary.
// Input is nvars, ninitial, then the initial and proof clauses terminated by 0.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Assertions must be enabled
#endif
int n;
vector<vector<int>> formula, watched;
vector<int> values, units, trail;
int val(int lit) {return lit>0 ? values[lit] : -values[-lit];}
bool assignLiteral(int lit) {
    if (val(lit)) return val(lit)>0;
    values[abs(lit)] = lit>0 ? 1:-1;
    trail.push_back(lit);
    return true;
}
bool contradicts(const vector<int>& clause) {
    fill(values.begin(),values.end(),0);
    trail.clear();
    for(int x:units) if (!assignLiteral(x)) return true;
    for(int x:clause) if (!assignLiteral(-x)) return true;
    for(size_t head=0;head<trail.size();head++) {
        int f=-trail[head];
        auto &ids=watched[n+f];
        for(size_t k=0;k<ids.size();) {
            int id=ids[k];
            auto &c=formula[id];
            if(c[1]==f) swap(c[0],c[1]);
            assert(c[0]==f);
            if(val(c[1])>0){++k;continue;}
            size_t j=2;
            while(j<c.size() && val(c[j])<0) ++j;
            if(j<c.size()){
                swap(c[j],c[0]);
                watched[n+c[0]].push_back(id);
                ids[k]=ids.back();
                ids.pop_back();
            } else {
                if(!assignLiteral(c[1])) return true;
                ++k;
            }
        }
    }
    return false;
}
int main() {
    ios::sync_with_stdio(false);
    int initial;
    cin >> n >> initial;
    assert(cin && 0<n && n<10000 && initial>0);
    values.resize(n+1);
    watched.resize(2*n+1);
    vector<int> c;
    int count=0, lit;
    bool done=false;
    while(cin>>lit) {
        if(lit) {
            assert(-n<=lit && lit<=n);
            if(find(c.begin(),c.end(),lit)==c.end()) c.push_back(lit);
            continue;
        }
        if(count>=initial && !contradicts(c)) {
            cerr<<"Unverified clause at proof line "<<count+1-initial<<endl;
            return 1;
        }
        ++count;
        if(c.empty()) {assert(count>initial);done=true;break;}
        if(c.size()==1) units.push_back(c[0]);
        else {
            watched[n+c[0]].push_back(formula.size());
            watched[n+c[1]].push_back(formula.size());
            formula.push_back(c);
        }
        c.clear();
    }
    assert(done);
    cout<<"verified "<<count-initial<<" RUP additions through the empty clause"<<endl;
}
