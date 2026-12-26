#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define N 640
static float h3(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffffff)/16777215.f;}
static float ns(float x,float y,float z){int X=floorf(x),Y=floorf(y),Z=floorf(z);x-=X;y-=Y;z-=Z;x=x*x*(3-2*x);y=y*y*(3-2*y);z=z*z*(3-2*z);
#define L(a,b,t) ((a)+((b)-(a))*(t))
 return L(L(L(h3(X,Y,Z),h3(X+1,Y,Z),x),L(h3(X,Y+1,Z),h3(X+1,Y+1,Z),x),y),L(L(h3(X,Y,Z+1),h3(X+1,Y,Z+1),x),L(h3(X,Y+1,Z+1),h3(X+1,Y+1,Z+1),x),y),z);}
static float fb(float x,float y,float z,int o){float s=0,a=.5;for(int i=0;i<o;i++){s+=a*ns(x,y,z);x=x*2.03f+7;y=y*2.03f+3;z=z*2.03f+11;a*=.52f;}return s;}
static float B[24][4];static int nb;static float sd;
static float den(float x,float y,float z,int o){float d=-1;for(int i=0;i<nb;i++){float a=x-B[i][0],b=(y-B[i][1])*1.15f,c=z-B[i][2],v=1-sqrtf(a*a+b*b+c*c)/B[i][3];if(v>d)d=v;}
 if(d<-.35f)return 0;float base=(y+.42f)*5;if(base<0)return 0;if(base>1)base=1;d=d*1.15f+(fb(x*4.2f+sd,y*4.2f,z*4.2f,o)-.52f)*1.6f;return d>0?fminf(d*3.2f,1)*base:0;}
int main(int c,char**v){int s=atoi(v[1]);srand(s*77+5);sd=s*13.7f;nb=11+rand()%9;float w=.62f;for(int i=0;i<nb;i++){float u=(float)i/(nb-1)*2-1,r=(rand()%1000)/1000.f,q=(rand()%1000)/1000.f;B[i][0]=u*w;B[i][2]=(q-.5f)*.4f;B[i][3]=.16f+.2f*(1-u*u)*(.5f+r*.6f);B[i][1]=-.34f+B[i][3]*.6f+(1-u*u)*.32f*r;}
 float lx=-.55f,ly=.72f,lz=.42f;unsigned char*o=malloc(N*N*4);
 #pragma omp parallel for schedule(dynamic)
 for(int j=0;j<N;j++)for(int i=0;i<N;i++){float x=(i+.5f)/N*2-1,y=1-(j+.5f)/N*2;y*=.8f;float T=1,R=0,G=0,Bl=0;for(float z=.62f;z>-.62f&&T>.01f;z-=.02f){float d=den(x,y,z,5);if(d>.002f){float od=0;for(int k=1;k<8;k++){float t=k*k*.0085f;od+=den(x+lx*t,y+ly*t,z+lz*t,3)*(k*.017f);}
   float sun=expf(-od*15)*.80f+expf(-od*3.2f)*.30f,a=1-expf(-d*.02f*26);float amb=.42f+.40f*(y+.4f);float pw=1-.55f*expf(-d*5);R+=T*a*(sun*1.12f*pw+amb*.62f);G+=T*a*(sun*1.06f*pw+amb*.70f);Bl+=T*a*(sun*.96f*pw+amb*.84f);T*=1-a;}}
  float A=1-T;unsigned char*p=o+(j*N+i)*4;float k=A>.004f?1/A:0;
  #define P(q) (unsigned char)(255*powf(fminf(q*k*.80f,1),1/2.2f))
  p[0]=P(R);p[1]=P(G);p[2]=P(Bl);p[3]=255*A;}
 fwrite(o,1,N*N*4,stdout);}
