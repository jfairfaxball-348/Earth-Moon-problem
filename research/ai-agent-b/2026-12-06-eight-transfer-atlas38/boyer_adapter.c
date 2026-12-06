#include "graphLib.h"
int em_planar_bool(int n,int m,const int *uv,int witness,int *out) {
    graphP g=gp_New();
    if(!g)return -2;
    int z=-2;
    if(gp_EnsureVertexCapacity(g,n)==OK){
        for(int i=0;i<m;i++)if(gp_DynamicAddEdge(g,uv[2*i]+1,0,uv[2*i+1]+1,0)!=OK)goto finish;
        if(gp_ExtendWith_Planarity(g)==OK){
           int r=gp_Embed(g,EMBEDFLAGS_PLANAR);
           z=r==OK?1:r==NONEMBEDDABLE?0:-2;
        }
    }
finish:
    gp_Free(&g);
    return z;
}
