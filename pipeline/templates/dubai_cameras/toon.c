// toon.c : small ink-and-paint 3D renderer. gcc -O3 -march=native -ffast-math -shared -fPIC toon.c -o toon.so -lm
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdio.h>
#define MIN(a,b) ((a)<(b)?(a):(b))
#define MAX(a,b) ((a)>(b)?(a):(b))
typedef struct { int nv,nf,closed; float *v; int *f; uint8_t *m; float *cn; int *sg; } Mesh;
typedef struct { int n,lv; uint8_t *px[13]; } Tex;
typedef struct { float r,g,b,kind,tex,tscale,tstr,spec,gloss,rim,line,lr,lg,lb,alpha,shade,recv,cast,glow,wob,pad0,pad1,pad2,pad3; } Mat;
typedef struct { int mesh,obj,flags,mat; float M[12]; float tint[4]; float bias; int pad[3]; } Inst;
typedef struct {
  float R[3],U[3],F[3],E[3]; float foc,cx,cy,near_;
  float L[3],Lc[3],sky[3],gnd[3]; float sc[3],sh; // shadow centre, half size
  float fogc[3],fog0,fog1; float p1[3],p1c[3],p1r; float p2[3],p2c[3],p2r;
  float aor,aos; float s0[3],s1[3]; float lw_out,lw_in; float gap; float bright; float spare[8];
} Par;
static Mesh *ms=0; static int nm=0,cm=0; static Tex tx[64]; static Mat mt[256];
static int W,H,SS,SW,SH,SMS; static float *iz,*iz2,*sm; static int *id,*id2; static uint8_t *ed,*ed2,*tmp; static float *ao,*z4;
static float **vv=0; static int *tinst=0,*tface=0; static int ctri=0,ntri=0; static int capi=0;
static float dot3(const float*a,const float*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static void cross3(const float*a,const float*b,float*c){c[0]=a[1]*b[2]-a[2]*b[1];c[1]=a[2]*b[0]-a[0]*b[2];c[2]=a[0]*b[1]-a[1]*b[0];}
static float ss_(float a,float b,float x){float t=(x-a)/(b-a); t=t<0?0:t>1?1:t; return t*t*(3-2*t);}
void tn_init(int w,int h,int ss,int smsize){
  W=w;H=h;SS=ss;SW=w*ss;SH=h*ss;SMS=smsize;
  iz=aligned_alloc(64,(size_t)SW*SH*4+64); iz2=aligned_alloc(64,(size_t)SW*SH*4+64); id=aligned_alloc(64,(size_t)SW*SH*4+64); id2=aligned_alloc(64,(size_t)SW*SH*4+64);
  ed=malloc((size_t)SW*SH+64); ed2=malloc((size_t)SW*SH+64); tmp=malloc((size_t)SW*SH+64); sm=aligned_alloc(64,(size_t)SMS*SMS*4+64);
  ao=malloc((size_t)(SW/4+2)*(SH/4+2)*4*2); z4=malloc((size_t)(SW/4+2)*(SH/4+2)*4);
}
// ---------------------------------------------------------------- meshes: corner normals and smoothing groups
static int uf(int*p,int a){while(p[a]!=a){p[a]=p[p[a]];a=p[a];}return a;}
typedef struct {int a,b,f;} Ed; static int edc(const void*x,const void*y){const Ed*p=x,*q=y; if(p->a!=q->a)return p->a<q->a?-1:1; if(p->b!=q->b)return p->b<q->b?-1:1; return p->f-q->f;}
static void build(Mesh*m,float cosc){
  int nf=m->nf,nv=m->nv; float*fn=malloc(nf*12),*fu=malloc(nf*12); m->cn=realloc(m->cn,nf*36); m->sg=realloc(m->sg,nf*4);
  for(int i=0;i<nf;i++){const int*f=m->f+3*i; float e1[3],e2[3]; for(int k=0;k<3;k++){e1[k]=m->v[3*f[1]+k]-m->v[3*f[0]+k]; e2[k]=m->v[3*f[2]+k]-m->v[3*f[0]+k];} cross3(e1,e2,fn+3*i); float l=sqrtf(dot3(fn+3*i,fn+3*i))+1e-20f; for(int k=0;k<3;k++)fu[3*i+k]=fn[3*i+k]/l;}
  int*cnt=calloc(nv+1,4); for(int i=0;i<3*nf;i++)cnt[m->f[i]+1]++; for(int i=0;i<nv;i++)cnt[i+1]+=cnt[i]; int*lst=malloc(nf*12+4),*pos=malloc(nv*4+4); memcpy(pos,cnt,nv*4); for(int i=0;i<nf;i++)for(int k=0;k<3;k++)lst[pos[m->f[3*i+k]]++]=i;
  for(int i=0;i<nf;i++)for(int k=0;k<3;k++){int v=m->f[3*i+k]; float n[3]={0,0,0}; for(int j=cnt[v];j<cnt[v+1];j++){int g=lst[j]; if(dot3(fu+3*i,fu+3*g)>cosc||g==i){ // angle weighted
        const int*gf=m->f+3*g; int a=gf[0]==v?0:gf[1]==v?1:2; const float*p=m->v+3*v,*q=m->v+3*gf[(a+1)%3],*r=m->v+3*gf[(a+2)%3]; float d1[3]={q[0]-p[0],q[1]-p[1],q[2]-p[2]},d2[3]={r[0]-p[0],r[1]-p[1],r[2]-p[2]}; float c=dot3(d1,d2)/(sqrtf(dot3(d1,d1)*dot3(d2,d2))+1e-20f); c=c>1?1:c<-1?-1:c; float w=acosf(c); for(int q_=0;q_<3;q_++)n[q_]+=fu[3*g+q_]*w;}}
    float l=sqrtf(dot3(n,n)); if(l<1e-8f){for(int q=0;q<3;q++)n[q]=fu[3*i+q];l=1;} for(int q=0;q<3;q++)m->cn[9*i+3*k+q]=n[q]/l;}
  Ed*e=malloc(nf*3*sizeof(Ed)); int*p=malloc(nf*4+4); for(int i=0;i<nf;i++){p[i]=i; for(int k=0;k<3;k++){int a=m->f[3*i+k],b=m->f[3*i+(k+1)%3]; e[3*i+k].a=MIN(a,b);e[3*i+k].b=MAX(a,b);e[3*i+k].f=i;}}
  qsort(e,nf*3,sizeof(Ed),edc); for(int i=0;i+1<nf*3;i++)if(e[i].a==e[i+1].a&&e[i].b==e[i+1].b){int f=e[i].f,g=e[i+1].f; if(dot3(fu+3*f,fu+3*g)>cosc&&m->m[f]==m->m[g]){int x=uf(p,f),y=uf(p,g); if(x!=y)p[x]=y;}}
  for(int i=0;i<nf;i++)m->sg[i]=uf(p,i);
  free(fn);free(fu);free(cnt);free(lst);free(pos);free(e);free(p);
}
int tn_mesh(int slot,int nv,const float*v,int nf,const int*f,const uint8_t*mat,float cosc,int closed){
  if(slot<0){ if(nm==cm){cm=cm?cm*2:256; ms=realloc(ms,cm*sizeof(Mesh));} slot=nm++; memset(ms+slot,0,sizeof(Mesh)); }
  Mesh*m=ms+slot; m->nv=nv;m->nf=nf;m->closed=closed; m->v=realloc(m->v,nv*12+12); m->f=realloc(m->f,nf*12+12); m->m=realloc(m->m,nf+4); memcpy(m->v,v,nv*12);memcpy(m->f,f,nf*12);memcpy(m->m,mat,nf); build(m,cosc); return slot;
}
void tn_tex(int i,int n,const uint8_t*rgb){ Tex*t=tx+i; t->n=n; int l=0; for(int s=n;s>=1;s>>=1,l++){ t->px[l]=realloc(t->px[l],s*s*3+16); if(l==0)memcpy(t->px[0],rgb,n*n*3); else {int o=s*2; uint8_t*a=t->px[l-1],*b=t->px[l]; for(int y=0;y<s;y++)for(int x=0;x<s;x++)for(int c=0;c<3;c++)b[(y*s+x)*3+c]=(a[((2*y)*o+2*x)*3+c]+a[((2*y)*o+2*x+1)*3+c]+a[((2*y+1)*o+2*x)*3+c]+a[((2*y+1)*o+2*x+1)*3+c]+2)>>2;} } t->lv=l; }
void tn_mats(int n,const float*m){memcpy(mt,m,n*sizeof(Mat));}
// ---------------------------------------------------------------- raster
static inline void span(float*restrict z,int*restrict d,int n,float w,float dw,int t){ for(int x=0;x<n;x++){float ww=w+x*dw; int c=ww>z[x]; z[x]=c?ww:z[x]; d[x]=c?t:d[x];} }
static inline void spanz(float*restrict z,int n,float w,float dw){ for(int x=0;x<n;x++){float ww=w+x*dw; z[x]=ww>z[x]?ww:z[x];} }
static inline void spang(float*restrict z,int*restrict d,const float*restrict g,int n,float w,float dw,int t){ for(int x=0;x<n;x++){float ww=w+x*dw; int c=(ww>z[x])&(ww>g[x]); z[x]=c?ww:z[x]; d[x]=c?t:d[x];} }
static void tri(float*z,int*d,const float*g,int w_,int h_,const float*a,const float*b,const float*c,int t){
  float ar=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]); if(fabsf(ar)<1e-7f)return;
  float y0=MIN(a[1],MIN(b[1],c[1])),y1=MAX(a[1],MAX(b[1],c[1])); if(y1<0||y0>h_)return; float x0=MIN(a[0],MIN(b[0],c[0])),x1=MAX(a[0],MAX(b[0],c[0])); if(x1<0||x0>w_)return;
  int ya=MAX(0,(int)ceilf(y0-.5f)),yb=MIN(h_-1,(int)ceilf(y1-.5f)-1); if(ya>yb)return;
  float iv=1/ar,dwx=((b[2]-a[2])*(c[1]-a[1])-(c[2]-a[2])*(b[1]-a[1]))*iv,dwy=((c[2]-a[2])*(b[0]-a[0])-(b[2]-a[2])*(c[0]-a[0]))*iv;
  const float*E[3][2]={{a,b},{b,c},{c,a}}; float sl[3]; for(int k=0;k<3;k++){ if(E[k][0][1]>E[k][1][1]||(E[k][0][1]==E[k][1][1]&&E[k][0][0]>E[k][1][0])){const float*q=E[k][0];E[k][0]=E[k][1];E[k][1]=q;} float dy=E[k][1][1]-E[k][0][1]; sl[k]=dy>1e-12f?(E[k][1][0]-E[k][0][0])/dy:0; }
  for(int y=ya;y<=yb;y++){ float yc=y+.5f,xl=1e30f,xr=-1e30f; for(int k=0;k<3;k++)if(yc>=E[k][0][1]&&yc<E[k][1][1]){float x=E[k][0][0]+(yc-E[k][0][1])*sl[k]; if(x<xl)xl=x; if(x>xr)xr=x;}
    if(xr<=xl)continue; if(xl<-1e6f)xl=-1e6f; if(xr>1e6f)xr=1e6f; int xa=MAX(0,(int)ceilf(xl-.5f)),xb=MIN(w_-1,(int)ceilf(xr-.5f)-1); if(xa>xb)continue;
    float w=a[2]+(yc-a[1])*dwy+(xa+.5f-a[0])*dwx; size_t o=(size_t)y*w_+xa;
    if(!d)spanz(z+o,xb-xa+1,w,dwx); else if(g)spang(z+o,d+o,g+o,xb-xa+1,w,dwx,t); else span(z+o,d+o,xb-xa+1,w,dwx,t); }
}
// ---------------------------------------------------------------- texture
static inline void bil(const uint8_t*p,int n,float u,float v,float*o){ u=u*n-.5f; v=v*n-.5f; int x=(int)floorf(u),y=(int)floorf(v); float fx=u-x,fy=v-y; int m=n-1; int x0=x&m,x1=(x+1)&m,y0=(y&m)*n,y1=((y+1)&m)*n; const uint8_t*a=p+(y0+x0)*3,*b=p+(y0+x1)*3,*c=p+(y1+x0)*3,*d=p+(y1+x1)*3; float w0=(1-fx)*(1-fy),w1=fx*(1-fy),w2=(1-fx)*fy,w3=fx*fy; for(int k=0;k<3;k++)o[k]=(a[k]*w0+b[k]*w1+c[k]*w2+d[k]*w3)*(1/255.f); }
static void texf(const Tex*t,float u,float v,float lod,float*o){ if(lod<0)lod=0; int l=(int)lod; float f=lod-l; if(l>=t->lv-1){l=t->lv-1;f=0;} bil(t->px[l],t->n>>l,u,v,o); if(f>.02f&&l+1<t->lv){float q[3]; bil(t->px[l+1],t->n>>(l+1),u,v,q); for(int k=0;k<3;k++)o[k]+=(q[k]-o[k])*f;} }
// ---------------------------------------------------------------- shading
static const Par*P; static const Inst*I; static float sR[3],sU[3],sF[3]; static float (*NMx)[9];
typedef struct {int t; float r0[3],r1[3],r2[3],rs[3],det;} Tc;
static inline void tcache(Tc*c,int t){ if(c->t==t)return; c->t=t; const Mesh*m=ms+I[tinst[t]].mesh; const int*f=m->f+3*tface[t]; const float*vw=vv[tinst[t]]; const float*a=vw+3*f[0],*b=vw+3*f[1],*d=vw+3*f[2]; cross3(b,d,c->r0);cross3(d,a,c->r1);cross3(a,b,c->r2); for(int k=0;k<3;k++)c->rs[k]=c->r0[k]+c->r1[k]+c->r2[k]; c->det=dot3(a,c->r0); }
static float shadow(const float*p,const float*n,float ndl){ float q[3]={p[0]-P->sc[0],p[1]-P->sc[1],p[2]-P->sc[2]}; float ob=.012f+.03f*(1-ndl); for(int k=0;k<3;k++)q[k]+=n[k]*ob; float s=SMS*.5f/P->sh; float u=dot3(q,sR)*s+SMS*.5f,v=dot3(q,sU)*s+SMS*.5f,d=-dot3(q,sF); if(u<2||v<2||u>SMS-3||v>SMS-3)return 1; d+=.004f; float a=0; static const float o[5][2]={{0,0},{.9f,.4f},{-.4f,.9f},{-.9f,-.4f},{.4f,-.9f}}; for(int k=0;k<5;k++){float uu=u+o[k][0]*1.1f-.5f,vv_=v+o[k][1]*1.1f-.5f; int x=(int)uu,y=(int)vv_; float fx=uu-x,fy=vv_-y; const float*z=sm+(size_t)y*SMS+x; float w=(z[0]<=d)*(1-fx)*(1-fy)+(z[1]<=d)*fx*(1-fy)+(z[SMS]<=d)*(1-fx)*fy+(z[SMS+1]<=d)*fx*fy; a+=w;} return ss_(.3f,.7f,a*.2f); }
static void skyc(const float*d,float*o){ float t=ss_(-.05f,.55f,d[1]); for(int k=0;k<3;k++)o[k]=P->s1[k]+(P->s0[k]-P->s1[k])*t; }
static float shade(float px,float py,int t,Tc*c,float*o){ // returns alpha
  float d[3]={(px-P->cx)/P->foc,-(py-P->cy)/P->foc,1}; float dw[3]; for(int k=0;k<3;k++)dw[k]=P->R[k]*d[0]+P->U[k]*d[1]+P->F[k]; float dl=sqrtf(dot3(dw,dw)); 
  if(t<0){float q[3]={dw[0]/dl,dw[1]/dl,dw[2]/dl}; skyc(q,o); return 1;}
  tcache(c,t); float s=dot3(c->rs,d); float is=1/s; float l0=dot3(c->r0,d)*is,l1=dot3(c->r1,d)*is,l2=1-l0-l1; float z=c->det*is;
  const Inst*in=I+tinst[t]; const Mesh*m=ms+in->mesh; int fi=tface[t]; const int*f=m->f+3*fi; const float*a=m->v+3*f[0],*b=m->v+3*f[1],*e=m->v+3*f[2]; const float*cn=m->cn+9*fi; const Mat*M=mt+(in->mat>=0?in->mat:m->m[fi]);
  float po[3],no[3],n[3],p[3]; for(int k=0;k<3;k++){po[k]=a[k]*l0+b[k]*l1+e[k]*l2; no[k]=cn[k]*l0+cn[3+k]*l1+cn[6+k]*l2; p[k]=P->E[k]+dw[k]*z;}
  const float*N=NMx[tinst[t]]; for(int k=0;k<3;k++)n[k]=N[3*k]*no[0]+N[3*k+1]*no[1]+N[3*k+2]*no[2]; float nl=1/sqrtf(dot3(n,n)+1e-20f); for(int k=0;k<3;k++)n[k]*=nl;
  float V[3]={-dw[0]/dl,-dw[1]/dl,-dw[2]/dl}; float nv=dot3(n,V); if(nv<0){nv=-nv; for(int k=0;k<3;k++)n[k]=-n[k];}
  float base[3]={M->r*in->tint[0],M->g*in->tint[1],M->b*in->tint[2]}; float wob=0;
  if(M->tex>=0){ float ax=fabsf(no[0]),ay=fabsf(no[1]),az=fabsf(no[2]); float u,v; if(ax>=ay&&ax>=az){u=po[2];v=-po[1];}else if(ay>=az){u=po[0];v=po[2];}else{u=po[0];v=-po[1];} const Tex*T=tx+(int)M->tex; float sc=M->tscale; float fp=z/P->foc*SS*sc*T->n/MAX(nv,.25f); float lod=fp>1?log2f(fp):0; float tc[3]; texf(T,u*sc,v*sc,lod,tc); float g=(tc[0]+tc[1]+tc[2])*.3333f; wob=g; for(int k=0;k<3;k++)base[k]*=1+(tc[k]-1)*M->tstr; }
  int kind=(int)M->kind; float heat=in->tint[3];
  if(kind==2){ float g=M->rim>0?1-M->rim*(1-nv)*(1-nv):1; for(int k=0;k<3;k++)o[k]=base[k]*g; return M->alpha; }
  if(kind==3){ // fire: tint[3]=age 0 white hot .. 1 dark smoke
    float q=nv+.22f*(sinf(po[0]*5.1f+po[1]*3.3f)*sinf(po[1]*4.7f+po[2]*3.9f)); float h=q*1.05f-heat*1.15f; static const float cl[5][3]={{.42f,.34f,.36f},{.86f,.24f,.10f},{1.f,.55f,.10f},{1.f,.83f,.25f},{1.f,.98f,.82f}}; float lv=ss_(-.42f,-.36f,h)+ss_(-.02f,.04f,h)+ss_(.36f,.42f,h)+ss_(.70f,.76f,h); int i=(int)lv; if(i>3)i=3; float w=lv-i; for(int k=0;k<3;k++)o[k]=(cl[i][k]+(cl[i+1][k]-cl[i][k])*w)*in->tint[k]; return M->alpha; }
  float ndl=dot3(n,P->L)+(wob-.5f)*M->wob; float sh=(M->recv>0&&ndl>0)?shadow(p,n,MAX(ndl,0)):1; float lit=ss_(.02f,.11f,ndl)*sh; float hi=ss_(.60f,.68f,ndl)*sh;
  float A=1; { float u=px*.25f-.5f,v=py*.25f-.5f; int aw=SW/4,ah=SH/4; u=u<0?0:u>aw-1.01f?aw-1.01f:u; v=v<0?0:v>ah-1.01f?ah-1.01f:v; int x=(int)u,y=(int)v; float fx=u-x,fy=v-y; const float*q=ao+(size_t)y*aw+x; A=(q[0]*(1-fx)+q[1]*fx)*(1-fy)+(q[aw]*(1-fx)+q[aw+1]*fx)*fy; }
  float up=n[1]*.5f+.5f; float amb[3]; for(int k=0;k<3;k++)amb[k]=(P->gnd[k]+(P->sky[k]-P->gnd[k])*up)*M->shade;
  float lt[3]; float al=1-(1-A)*.55f; for(int k=0;k<3;k++)lt[k]=(amb[k]*A)*(1-lit)+P->Lc[k]*lit*al*(1+.10f*hi);
  if(kind==1){ float r[3]; for(int k=0;k<3;k++)r[k]=2*nv*n[k]-V[k]; float y=r[1]+.10f*sinf(po[0]*3.f+po[2]*2.f); float e_=.60f+(.36f-.60f)*ss_(-.22f,-.14f,y); e_+=(.98f-e_)*ss_(.04f,.10f,y); e_+=(1.18f-e_)*ss_(.42f,.50f,y); e_+=(.92f-e_)*ss_(.80f,.86f,y); float w=M->gloss; for(int k=0;k<3;k++)lt[k]=lt[k]*(1-w)+w*e_*(lt[k]*.55f+.45f*(k==2?1.03f:1.f)*(.55f+.45f*A)); }
  for(int k=0;k<3;k++)o[k]=base[k]*lt[k];
  if(M->spec>0){ float h[3]={P->L[0]+V[0],P->L[1]+V[1],P->L[2]+V[2]}; float hl=1/sqrtf(dot3(h,h)); float q=dot3(n,h)*hl; float g=ss_(M->spec,M->spec+(1-M->spec)*.35f,q)*(.25f+.75f*lit)*(kind==1?.75f:.45f); for(int k=0;k<3;k++)o[k]+=(1-o[k])*g; }
  if(M->rim>0){ float q=ss_(.62f,.74f,1-nv)*M->rim*(.4f+.6f*up)*A; for(int k=0;k<3;k++)o[k]+=(P->sky[k]*1.1f-o[k]*.4f)*q*.5f; }
  for(int j=0;j<2;j++){ const float*q=j?P->p2:P->p1,*cc=j?P->p2c:P->p1c; float R=j?P->p2r:P->p1r; if(R<=0)continue; float w[3]={q[0]-p[0],q[1]-p[1],q[2]-p[2]}; float r2=dot3(w,w),r=sqrtf(r2)+1e-6f; if(r>R*3)continue; float nd=(dot3(n,w)/r+.15f)/1.15f; float at=1/(1+4*r2/(R*R)); at*=ss_(3*R,1.5f*R,r); float g=ss_(0,.12f,nd)*at; for(int k=0;k<3;k++)o[k]+=(base[k]*.85f+.15f)*cc[k]*g; }
  if(heat>0&&kind!=3){ float q=heat*(.75f+.25f*nv); float hc[3]={1.f,.18f+.62f*heat*heat*(.6f+.4f*nv),.05f+.35f*heat*heat*heat}; float w=ss_(.0f,.8f,q); for(int k=0;k<3;k++)o[k]+=(hc[k]-o[k])*w; }
  if(M->glow>0)for(int k=0;k<3;k++)o[k]+=(base[k]-o[k])*M->glow;
  if(P->fog1>P->fog0){ float q=ss_(P->fog0,P->fog1,z*dl); for(int k=0;k<3;k++)o[k]+=(P->fogc[k]-o[k])*q; }
  return M->alpha*(kind==4?1:1);
}
// ---------------------------------------------------------------- frame
static void dil(uint8_t*a,uint8_t*b,int r){ // round-ish max filter radius r (in place)
  for(int it=0;it<r;it++){ int diag=(it&1); for(int y=0;y<SH;y++){ const uint8_t*p=a+(size_t)y*SW,*u=y?p-SW:p,*d=y<SH-1?p+SW:p; uint8_t*q=b+(size_t)y*SW; q[0]=p[0]; q[SW-1]=p[SW-1]; if(diag)for(int x=1;x<SW-1;x++){uint8_t m=MAX(p[x],MAX(p[x-1],p[x+1])); uint8_t n=MAX(MAX(u[x-1],u[x]),u[x+1]),o=MAX(MAX(d[x-1],d[x]),d[x+1]); q[x]=MAX(m,MAX(n,o));} else for(int x=1;x<SW-1;x++){uint8_t m=MAX(p[x],MAX(p[x-1],p[x+1])); q[x]=MAX(m,MAX(u[x],d[x]));} } memcpy(a,b,(size_t)SW*SH); }
}
static inline void eset(int t,int z,uint8_t*e,int hard){}
int tn_frame(const Par*p,int ni,const Inst*in,uint8_t*out){
  P=p; I=in; if(ni>capi){vv=realloc(vv,ni*sizeof(float*)); for(int i=capi;i<ni;i++)vv[i]=0; NMx=realloc(NMx,ni*sizeof(float[9])); capi=ni;}
  size_t np=(size_t)SW*SH; for(size_t i=0;i<np;i++){iz[i]=0;id[i]=-1;} int anyt=0; ntri=0;
  // light basis
  { float f[3]={-p->L[0],-p->L[1],-p->L[2]}; float up[3]={0,1,0}; if(fabsf(f[1])>.95f){up[0]=1;up[1]=0;} float r[3],u[3]; cross3(f,up,r); float l=1/sqrtf(dot3(r,r)); for(int k=0;k<3;k++)r[k]*=l; cross3(r,f,u); for(int k=0;k<3;k++){sR[k]=r[k];sU[k]=u[k];sF[k]=f[k];} }
  for(size_t i=0;i<(size_t)SMS*SMS;i++)sm[i]=-1e9f;
  static float*sx=0; static int csx=0; float ssc=SMS*.5f/p->sh;
  for(int pass=0;pass<2;pass++){ if(pass==1){ if(!anyt)break; for(size_t i=0;i<np;i++){iz2[i]=0;id2[i]=-1;} }
   for(int q=0;q<ni;q++){ const Inst*n=in+q; int tr=(n->flags&2)!=0; if(tr)anyt=1; if(tr!=pass)continue; const Mesh*m=ms+n->mesh; if(m->nv+8>csx){csx=m->nv*2+64; sx=realloc(sx,csx*12);} vv[q]=realloc(vv[q],m->nv*12+12); float*vw=vv[q]; const float*M=n->M; float det=M[0]*(M[5]*M[10]-M[6]*M[9])-M[1]*(M[4]*M[10]-M[6]*M[8])+M[2]*(M[4]*M[9]-M[5]*M[8]);
    { float*N=NMx[q]; float s=det<0?-1:1; N[0]=s*(M[5]*M[10]-M[6]*M[9]);N[1]=s*(M[6]*M[8]-M[4]*M[10]);N[2]=s*(M[4]*M[9]-M[5]*M[8]);N[3]=s*(M[2]*M[9]-M[1]*M[10]);N[4]=s*(M[0]*M[10]-M[2]*M[8]);N[5]=s*(M[1]*M[8]-M[0]*M[9]);N[6]=s*(M[1]*M[6]-M[2]*M[5]);N[7]=s*(M[2]*M[4]-M[0]*M[6]);N[8]=s*(M[0]*M[5]-M[1]*M[4]); }
    float C[12]; for(int c=0;c<4;c++){ float w[3]={M[c],M[4+c],M[8+c]}; if(c==3)for(int k=0;k<3;k++)w[k]-=p->E[k]; C[c]=dot3(p->R,w);C[4+c]=dot3(p->U,w);C[8+c]=dot3(p->F,w); }
    float S[12]; for(int c=0;c<4;c++){ float w[3]={M[c],M[4+c],M[8+c]}; if(c==3)for(int k=0;k<3;k++)w[k]-=p->sc[k]; S[c]=dot3(sR,w)*ssc;S[4+c]=dot3(sU,w)*ssc;S[8+c]=-dot3(sF,w);} S[3]+=SMS*.5f;S[7]+=SMS*.5f;
    float mn[3]={1e9,1e9,1e9},mx[3]={-1e9,-1e9,-1e9}; const float*v=m->v; for(int i=0;i<m->nv;i++){float x=v[3*i],y=v[3*i+1],z=v[3*i+2]; for(int k=0;k<3;k++){float w=C[4*k]*x+C[4*k+1]*y+C[4*k+2]*z+C[4*k+3]; vw[3*i+k]=w; if(w<mn[k])mn[k]=w; if(w>mx[k])mx[k]=w;}}
    // shadow pass
    if(!tr&&!(n->flags&1)){ for(int i=0;i<m->nv;i++){float x=v[3*i],y=v[3*i+1],z=v[3*i+2]; for(int k=0;k<3;k++)sx[3*i+k]=S[4*k]*x+S[4*k+1]*y+S[4*k+2]*z+S[4*k+3];} for(int f=0;f<m->nf;f++){const int*t=m->f+3*f; const Mat*mm=mt+(n->mat>=0?n->mat:m->m[f]); if(mm->cast<=0)continue; tri(sm,0,0,SMS,SMS,sx+3*t[0],sx+3*t[1],sx+3*t[2],0);} }
    if(mx[2]<p->near_)continue; // behind
    { float zf=MAX(mn[2],p->near_); (void)zf; if(mn[2]>p->near_){ // quick frustum test with the box corners
        int l=1,r=1,u=1,d=1; for(int k=0;k<8;k++){float X=(k&1?mx:mn)[0],Y=(k&2?mx:mn)[1],Z=(k&4?mx:mn)[2]; float a=p->cx+p->foc*X/Z,b=p->cy-p->foc*Y/Z; if(a>=0)l=0; if(a<=SW)r=0; if(b>=0)u=0; if(b<=SH)d=0;} if(l||r||u||d)continue; } }
    if(ntri+m->nf>ctri){ctri=(ntri+m->nf)*2; tinst=realloc(tinst,ctri*4); tface=realloc(tface,ctri*4);}
    float bi=1+n->bias; for(int i=0;i<m->nv;i++){float z=vw[3*i+2]; if(z>p->near_){float w=1/z; sx[3*i]=p->cx+p->foc*vw[3*i]*w; sx[3*i+1]=p->cy-p->foc*vw[3*i+1]*w; sx[3*i+2]=w*bi;}else sx[3*i+2]=-1;}
    int cull=m->closed&&!(n->flags&4); float cs=det<0?-1:1;
    for(int f=0;f<m->nf;f++){ const int*t=m->f+3*f; const float*a=sx+3*t[0],*b=sx+3*t[1],*c=sx+3*t[2]; int k=(a[2]>0)+(b[2]>0)+(c[2]>0); if(!k)continue; int T=ntri; 
      if(k==3){ float ar=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]); if(cull&&ar*cs>0)continue; tinst[T]=q;tface[T]=f;ntri++; if(tr)tri(iz2,id2,iz,SW,SH,a,b,c,T); else tri(iz,id,0,SW,SH,a,b,c,T); }
      else { float pl[6][3]; int np_=0; for(int e=0;e<3;e++){const float*A=vw+3*t[e],*B=vw+3*t[(e+1)%3]; int ia=A[2]>p->near_,ib=B[2]>p->near_; if(ia){for(int g=0;g<3;g++)pl[np_][g]=A[g];np_++;} if(ia!=ib){float s=(p->near_-A[2])/(B[2]-A[2]); for(int g=0;g<3;g++)pl[np_][g]=A[g]+(B[g]-A[g])*s; np_++;}}
        for(int e=0;e<np_;e++){float w=1/pl[e][2]; pl[e][0]=p->cx+p->foc*pl[e][0]*w; pl[e][1]=p->cy-p->foc*pl[e][1]*w; pl[e][2]=w*bi;} if(np_<3)continue; float ar=(pl[1][0]-pl[0][0])*(pl[2][1]-pl[0][1])-(pl[2][0]-pl[0][0])*(pl[1][1]-pl[0][1]); if(cull&&ar*cs>0)continue; tinst[T]=q;tface[T]=f;ntri++; for(int e=1;e+1<np_;e++){ if(tr)tri(iz2,id2,iz,SW,SH,pl[0],pl[e],pl[e+1],T); else tri(iz,id,0,SW,SH,pl[0],pl[e],pl[e+1],T);} } }
   } }
  // ---- ink: thick outside, thin inside
  memset(ed,0,np); memset(ed2,0,np);
  #define OBJ(t) ((t)<0?-1:in[tinst[t]].obj)
  #define MATI(t) (in[tinst[t]].mat>=0?in[tinst[t]].mat:ms[in[tinst[t]].mesh].m[tface[t]])
  for(int y=1;y<SH-1;y++){ size_t o=(size_t)y*SW; for(int x=1;x<SW-1;x++){ size_t i=o+x; int t=id[i]; for(int k=0;k<2;k++){ size_t j=k?i+SW:i+1; int u=id[j]; if(u==t)continue; 
        int fr=iz[i]>=iz[j]?t:u; float a=iz[i],b=iz[j]; if(t>=0&&u>=0){ int it=tinst[t],iu=tinst[u]; int same=it==iu; int so=in[it].obj==in[iu].obj;
          size_t st=k?SW:1; float d2=fabsf(iz[i]-iz[j])-1.5f*MIN(fabsf(iz[i]-iz[i-st]),(x<SW-2&&y<SH-2)?fabsf(iz[j]-iz[j+st]):1e9f); float rel=d2/MAX(a,b);
          if(same&&ms[in[it].mesh].sg[tface[t]]==ms[in[it].mesh].sg[tface[u]]&&rel<p->gap*.5f)continue;
          if(same&&rel<p->gap*.5f){const Mesh*mm=ms+in[it].mesh; int fa=tface[t],fb=tface[u]; if(mm->m[fa]==mm->m[fb]&&fabsf(dot3(mm->cn+9*fa,mm->cn+9*fb))>.997f)continue;}
          int mi=MATI(fr); if(mt[mi].line<=0)continue; if(rel>p->gap&&mt[mi].line>1.5f)ed[i]=mi+1; else if(so&&same&&rel<p->gap*.5f&&mt[mi].line<.75f)continue; else ed2[i]=mi+1; }
        else { int mi=MATI(fr); if(mt[mi].line<=0)continue; if(mt[mi].line>1.5f)ed[i]=mi+1; else ed2[i]=mi+1; } } } }
  dil(ed,tmp,(int)p->lw_out); dil(ed2,tmp,(int)p->lw_in);
  for(size_t i=0;i<np;i++)ed[i]=ed[i]?ed[i]:ed2[i];
  // ---- ambient occlusion at quarter size
  { int aw=SW/4,ah=SH/4; for(int y=0;y<ah;y++)for(int x=0;x<aw;x++){float w=iz[(size_t)(y*4+2)*SW+x*4+2]; z4[y*aw+x]=w>0?1/w:1e6f;} float*raw=ao+(size_t)(aw+2)*(ah+2); float f4=p->foc/4,cx=p->cx/4,cy=p->cy/4; float R=p->aor,R2=R*R;
    static const float sp[11][2]={{.10f,.03f},{-.09f,.18f},{-.20f,-.18f},{.16f,-.31f},{.45f,.03f},{.13f,.53f},{-.52f,.36f},{-.62f,-.36f},{.02f,-.81f},{.79f,-.44f},{.68f,.68f}};
    for(int y=0;y<ah;y++)for(int x=0;x<aw;x++){ float z=z4[y*aw+x]; if(z>1e5f||p->aos<=0){raw[y*aw+x]=1;continue;} float px=(x+.5f-cx)/f4*z,py=-(y+.5f-cy)/f4*z; 
      int xl=x>0?x-1:x,xr=x<aw-1?x+1:x,yu=y>0?y-1:y,yd=y<ah-1?y+1:y; float zl=z4[y*aw+xl],zr=z4[y*aw+xr],zu=z4[yu*aw+x],zd=z4[yd*aw+x]; float dx[3],dy[3]; if((fabsf(zl-z)<fabsf(zr-z)&&xl!=x)||xr==x){dx[0]=px-(xl+.5f-cx)/f4*zl;dx[1]=py+(y+.5f-cy)/f4*zl;dx[2]=z-zl;}else{dx[0]=(xr+.5f-cx)/f4*zr-px;dx[1]=-(y+.5f-cy)/f4*zr-py;dx[2]=zr-z;} if((fabsf(zu-z)<fabsf(zd-z)&&yu!=y)||yd==y){dy[0]=(x+.5f-cx)/f4*zu-px;dy[1]=-(yu+.5f-cy)/f4*zu-py;dy[2]=zu-z;}else{dy[0]=px-(x+.5f-cx)/f4*zd;dy[1]=py+(yd+.5f-cy)/f4*zd;dy[2]=z-zd;}
      float n[3]; cross3(dy,dx,n); float l=1/sqrtf(dot3(n,n)+1e-20f); n[0]*=l;n[1]*=l;n[2]*=l; if(n[0]*px+n[1]*py+n[2]*z>0){n[0]=-n[0];n[1]=-n[1];n[2]=-n[2];}
      float rr=R*f4/z; if(rr>90)rr=90; float an=((x*7+y*13)&15)*.3927f; float ca=cosf(an)*rr,sa=sinf(an)*rr; float s=0; for(int k=0;k<11;k++){int qx=x+(int)lrintf(sp[k][0]*ca-sp[k][1]*sa),qy=y+(int)lrintf(sp[k][0]*sa+sp[k][1]*ca); if(qx<0||qy<0||qx>=aw||qy>=ah)continue; float qz=z4[qy*aw+qx]; float v0=(qx+.5f-cx)/f4*qz-px,v1=-(qy+.5f-cy)/f4*qz-py,v2=qz-z; float d2=v0*v0+v1*v1+v2*v2; float vn=v0*n[0]+v1*n[1]+v2*n[2]-.004f*z; float g=1-d2/R2; if(g>0&&vn>0)s+=g*vn/sqrtf(d2+1e-6f);} float a=1-p->aos*s/11*2.2f; raw[y*aw+x]=a<.15f?.15f:a; }
    for(int y=0;y<ah;y++)for(int x=0;x<aw;x++){ float z=z4[y*aw+x],s=0,w=0; for(int j=-2;j<=2;j++)for(int k=-2;k<=2;k++){int X=x+k,Y=y+j; if(X<0||Y<0||X>=aw||Y>=ah)continue; float g=fabsf(z4[Y*aw+X]-z)<.03f*z?1:.02f; s+=raw[Y*aw+X]*g;w+=g;} ao[y*aw+x]=s/w; } }
  // ---- resolve
  Tc c1={-1},c2={-1}; float inv=1.f/(SS*SS);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){ float acc[3]={0,0,0}; size_t b=(size_t)y*SS*SW+x*SS; int t0=id[b]; int t2=anyt?id2[b]:-1; int uni=1; for(int j=0;j<SS&&uni;j++)for(int k=0;k<SS;k++){size_t i=b+j*SW+k; if(ed[i]||id[i]!=t0||(anyt&&id2[i]!=t2)){uni=0;break;}}
    if(uni){ shade((x+.5f)*SS,(y+.5f)*SS,t0,&c1,acc); if(t2>=0){float q[3]; float a=shade((x+.5f)*SS,(y+.5f)*SS,t2,&c2,q); for(int k=0;k<3;k++)acc[k]+=(q[k]-acc[k])*a;} }
    else { int lt=-2,lt2=-2; float lc[3]={0,0,0}; for(int j=0;j<SS;j++)for(int k=0;k<SS;k++){ size_t i=b+j*SW+k; float q[3]; int t=id[i]; int u=anyt?id2[i]:-1; if(ed[i]){const Mat*m=mt+ed[i]-1; q[0]=m->lr;q[1]=m->lg;q[2]=m->lb; if(u>=0){float r[3]; float a=shade(x*SS+k+.5f,y*SS+j+.5f,u,&c2,r); for(int e=0;e<3;e++)q[e]+=(r[e]-q[e])*a;} }
          else { if(t==lt&&u==lt2){q[0]=lc[0];q[1]=lc[1];q[2]=lc[2];} else { shade(x*SS+k+.5f,y*SS+j+.5f,t,&c1,q); if(u>=0){float r[3]; float a=shade(x*SS+k+.5f,y*SS+j+.5f,u,&c2,r); for(int e=0;e<3;e++)q[e]+=(r[e]-q[e])*a;} lt=t;lt2=u;lc[0]=q[0];lc[1]=q[1];lc[2]=q[2]; } }
          for(int e=0;e<3;e++)acc[e]+=(q[e]>1?1:q[e])*inv; } }
    uint8_t*o=out+((size_t)y*W+x)*3; for(int k=0;k<3;k++){float v=acc[k]*p->bright; o[k]=v<=0?0:v>=1?255:(uint8_t)(v*255+.5f);} }
  return ntri;
}
void tn_depth(float*out){ for(int y=0;y<H;y++)for(int x=0;x<W;x++){float w=iz[(size_t)(y*SS+SS/2)*SW+x*SS+SS/2]; out[(size_t)y*W+x]=w>0?1/w:1e6f;} }
