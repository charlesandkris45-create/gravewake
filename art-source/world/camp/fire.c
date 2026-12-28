/* a small gas simulation of a log fire. Writes heat pictures. gcc -O3 -march=native -ffast-math -fopenmp fire.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define W 224
#define H 336
#define I(x,y) ((y)*W+(x))
static float u[W*H],v[W*H],T[W*H],F[W*H],a[W*H],b[W*H],c[W*H],d[W*H],p[W*H],dv[W*H],cu[W*H];
static float S(float*q,float x,float y){if(x<0)x=0;if(y<0)y=0;if(x>W-1.01f)x=W-1.01f;if(y>H-1.01f)y=H-1.01f;int i=x,j=y;x-=i;y-=j;float*r=q+I(i,j);return (r[0]*(1-x)+r[1]*x)*(1-y)+(r[W]*(1-x)+r[W+1]*x)*y;}
static float hs(int n){n=(n<<13)^n;return 1-((n*(n*n*15731+789221)+1376312589)&0x7fffffff)/1073741824.f;}
static float ns(float x,float y){int i=floorf(x),j=floorf(y);x-=i;y-=j;x=x*x*(3-2*x);y=y*y*(3-2*y);
#define G(a,b) hs((a)+(b)*157)
return (G(i,j)*(1-x)+G(i+1,j)*x)*(1-y)+(G(i,j+1)*(1-x)+G(i+1,j+1)*x)*y;}
int main(int n,char**av){int fr=atoi(av[1]),warm=140;FILE*o=fopen(av[2],"wb");float dt=1;
for(int f=0;f<fr+warm;f++){for(int s=0;s<3;s++){float t=(f*3+s)*.05f;
 for(int y=4;y<44;y++)for(int x=0;x<W;x++){float k=(x-W/2)/50.f,h=(y-10)/(y<10?6.f:30.f),e=1-k*k-h*h;if(e<=0)continue;float q=.62f+.75f*ns(x*.055f+7,t*1.3f+y*.05f)+.35f*ns(x*.14f,t*2.6f);q*=powf(e,.55f);if(q>0){T[I(x,y)]=fmaxf(T[I(x,y)],fminf(1.15f,q*1.25f));F[I(x,y)]=1;v[I(x,y)]+=.10f*q;}u[I(x,y)]+=k*.03f;}
 #pragma omp parallel for
 for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++)cu[I(x,y)]=(v[I(x+1,y)]-v[I(x-1,y)]-u[I(x,y+1)]+u[I(x,y-1)])*.5f;
 #pragma omp parallel for
 for(int y=2;y<H-2;y++)for(int x=2;x<W-2;x++){int i=I(x,y);float gx=(fabsf(cu[i+1])-fabsf(cu[i-1]))*.5f,gy=(fabsf(cu[i+W])-fabsf(cu[i-W]))*.5f,l=sqrtf(gx*gx+gy*gy)+1e-4f;u[i]+=.20f*gy/l*cu[i];v[i]-=.20f*gx/l*cu[i];v[i]+=.062f*T[i];u[i]+=.022f*ns(x*.03f+50,y*.03f-t*1.6f)*T[i];}
 #pragma omp parallel for
 for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++)dv[I(x,y)]=-.5f*(u[I(x+1,y)]-u[I(x-1,y)]+v[I(x,y+1)]-v[I(x,y-1)])+.030f*(T[I(x,y)]>.7f);
 for(int k=0;k<46;k++){for(int c2=0;c2<2;c2++){
 #pragma omp parallel for
 for(int y=1;y<H-1;y++)for(int x=1+((y+c2)&1);x<W-1;x+=2){int i=I(x,y);p[i]+=1.6f*((p[i+1]+p[i-1]+p[i+W]+p[i-W]+dv[i])*.25f-p[i]);}}for(int x=0;x<W;x++){p[I(x,0)]=p[I(x,1)];p[I(x,H-1)]=0;}for(int y=0;y<H;y++)p[I(0,y)]=p[I(W-1,y)]=0;}
 #pragma omp parallel for
 for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){int i=I(x,y);u[i]-=.5f*(p[i+1]-p[i-1]);v[i]-=.5f*(p[i+W]-p[i-W]);}
 #pragma omp parallel for
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){int i=I(x,y);float X=x-u[i]*dt*.5f,Y=y-v[i]*dt*.5f;float U=S(u,X,Y),V=S(v,X,Y);X=x-U*dt;Y=y-V*dt;a[i]=S(u,X,Y)*.997f;b[i]=S(v,X,Y)*.995f;c[i]=S(T,X,Y);d[i]=S(F,X,Y);}
 memcpy(u,a,sizeof u);memcpy(v,b,sizeof v);
 #pragma omp parallel for
 for(int i=0;i<W*H;i++){float q=c[i];q-=.0060f+.0115f*(1.15f-q)*(q<1);T[i]=q>0?q:0;F[i]=d[i]*.99f;}
 }
 if(f>=warm){static unsigned char B[W*H];for(int y=0;y<H;y++)for(int x=0;x<W;x++){float q=T[I(x,H-1-y)]/1.2f;B[I(x,y)]=(q>1?1:q)*255;}fwrite(B,1,W*H,o);}}
fclose(o);}
