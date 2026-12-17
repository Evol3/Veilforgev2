// The game's music, played by instruments made here from scratch: no samples, so nothing to licence.
// music <track> <out.wav>   Every note wraps around the loop, so the end runs into the beginning without a seam.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define SR 44100
#define TAU 6.2831853f
static int N;static float*L,*R,*SL,*SR_;static unsigned rs=12345;
static float rn(){rs=rs*1664525u+1013904223u;return (rs>>8)/8388608.f-1;}
static float hz(float m){return 440*powf(2,(m-69)/12);}
static void put(int i,float v,float pan,float send){i%=N;if(i<0)i+=N;float l=v*sqrtf(.5f*(1-pan)),r=v*sqrtf(.5f*(1+pan));L[i]+=l;R[i]+=r;SL[i]+=l*send;SR_[i]+=r*send;}
// koto: a plucked string (Karplus-Strong) with a soft pick and a wooden body
static void pluck(float t,float m,float g,float pan,float br,float dec){float f=hz(m);int n=(int)(SR/f-.5f);float fr=SR/f-.5f-n;static float b[4096];float lp=0;for(int i=0;i<n;i++){lp+=(rn()-lp)*br;b[i]=lp;}for(int i=0;i<n;i++)b[i]-=.6f*b[(i+n*7/8)%n];int len=dec*SR,p=0,s=t*SR;float y1=0,k=powf(.001f,1/(f*dec)),body=0,dc=0,a0=0;
 for(int i=0;i<len;i++){int q=(p+1)%n;float x=b[p]*(1-fr)+b[q]*fr,y=(x*.6f+y1*.4f)*k;y1=x;b[p]=y;p=q;body+=(x-body)*.18f;dc+=(x-dc)*.002f;a0=i<60?i/60.f:1;float e=i>len-2000?(len-i)/2000.f:1;put(s+i,(x*.55f+body*.8f-dc)*g*a0*e,pan,.38f);}}
// a small bell: two partials that ring past each other
static void bell(float t,float m,float g,float pan,float d){float f=hz(m);int len=d*SR,s=t*SR;for(int i=0;i<len;i++){float q=(float)i/SR,e=expf(-q*4.2f/d*1.2f)*(i<90?i/90.f:1);float v=sinf(TAU*f*q+.9f*expf(-q*7)*sinf(TAU*f*3.01f*q))+.28f*sinf(TAU*f*2.76f*q)*expf(-q*5);put(s+i,v*g*e,pan,.7f);}}
// strings: seven slightly different players, a slow bow, a filter that opens with the note
static void strs(float t,float m,float d,float g,float pan,float bright,float att){float rel=att*1.2f+.25f;int len=(d+rel)*SR,s=t*SR;float ph[7],dt[7],lp1[2]={0},lp2[2]={0},vr[7];for(int k=0;k<7;k++){ph[k]=(rn()+1)/2;dt[k]=powf(2,(k-3)*.052f/12+rn()*.02f/12);vr[k]=rn()*3;}float f=hz(m);
 for(int i=0;i<len;i++){float q=(float)i/SR,e=q<att?sinf(q/att*1.5708f):q>d?powf(1-(q-d)/rel,2):1;float o[2]={0,0};for(int k=0;k<7;k++){float ff=f*dt[k]*(1+.0035f*sinf(TAU*(4.8f+k*.13f)*q+vr[k])*fminf(1,q*1.5f));float dp=ff/SR;ph[k]+=dp;if(ph[k]>=1)ph[k]-=1;float p=ph[k],v=2*p-1;if(p<dp){float z=p/dp;v-=z+z-z*z-1;}else if(p>1-dp){float z=(p-1)/dp;v-=z*z+z+z+1;}o[k&1]+=v;}
  float c=1-expf(-TAU*(f*1.6f+bright*(.45f+.55f*e))/SR);for(int z=0;z<2;z++){lp1[z]+=(o[z]-lp1[z])*c;lp2[z]+=(lp1[z]-lp2[z])*c;}float a=g*e*.22f;put(s+i,lp2[0]*a,pan-.45f<-1?-1:pan-.45f,.5f);put(s+i,lp2[1]*a,pan+.45f>1?1:pan+.45f,.5f);}}
// bamboo flute: breath first, then the note, with a slow shake that arrives late
static float fph=0;static void flute(float t,float m,float d,float g,float pan,float from){float rel=.16f;int len=(d+rel)*SR,s=t*SR;float f=hz(m),f0=from?hz(from):f*.97f,n1=0,n2=0;fph=0;for(int i=0;i<len;i++){float q=(float)i/SR,e=q<.07f?q/.07f:q>d?1-(q-d)/rel:1;e*=e*(3-2*e);float gl=1-expf(-q*22),ff=(f0+(f-f0)*gl)*(1+.0065f*sinf(TAU*5.1f*q)*fminf(1,fmaxf(0,(q-.22f)*2.4f)));fph+=ff/SR;if(fph>1)fph-=1;float w=TAU*fph;float v=sinf(w)+.34f*sinf(2*w+.4f)*(.5f+.5f*e)+.13f*sinf(3*w)+.05f*sinf(4*w);float c=1-expf(-TAU*ff*2.2f/SR);n1+=(rn()-n1)*c;n2+=(n1-n2)*.04f;float br=(n1-n2)*(.10f+.5f*expf(-q*26));put(s+i,(v*(.92f+.08f*sinf(TAU*5.1f*q))+br)*g*e,pan,.6f);}}
// low plucked bass
static void bass(float t,float m,float d,float g,float gr){float f=hz(m);int len=(d+.08f)*SR,s=t*SR;float lp=0,ph=0;for(int i=0;i<len;i++){float q=(float)i/SR,e=(q<.006f?q/.006f:q>d?1-(q-d)/.08f:1)*(.45f+.55f*expf(-q*5));ph+=f/SR;if(ph>1)ph-=1;float v=sinf(TAU*ph)+.45f*sinf(2*TAU*ph)+gr*(2*ph-1);lp+=(v-lp)*(1-expf(-TAU*(260+900*expf(-q*12))/SR));put(s+i,tanhf(lp*1.5f)*g*e,0,.05f);}}
// war drum: a falling skin tone, a second mode and the slap of the stick
static void taiko(float t,float f,float g,float pan,float d){int len=d*SR*1.6f,s=t*SR;float p1=0,p2=0,lp=0;for(int i=0;i<len;i++){float q=(float)i/SR,ff=f*(1+.9f*expf(-q*34));p1+=ff/SR;p2+=ff*1.59f/SR;lp+=(rn()-lp)*.16f;float v=sinf(TAU*p1)*expf(-q*4.6f/d)+.35f*sinf(TAU*p2)*expf(-q*9/d)+lp*1.3f*expf(-q*60);put(s+i,tanhf(v*1.3f)*g*(i<40?i/40.f:1),pan,.3f);}}
static void clack(float t,float f,float g,float pan){int len=.09f*SR,s=t*SR;for(int i=0;i<len;i++){float q=(float)i/SR;put(s+i,(sinf(TAU*f*q)+.6f*sinf(TAU*f*2.41f*q))*expf(-q*70)*g,pan,.35f);}}
static void shake(float t,float g,float pan,float d){int len=d*SR*3,s=t*SR;float a=0,b=0;for(int i=0;i<len;i++){float x=rn(),q=(float)i/SR;a+=(x-a)*.72f;b+=(a-b)*.5f;put(s+i,(x-a+(a-b)*.4f)*g*expf(-q/d*2.4f)*(i<120?i/120.f:1),pan,.12f);}}
static void snare(float t,float g){int len=.2f*SR,s=t*SR;float a=0,h=0;for(int i=0;i<len;i++){float x=rn(),q=(float)i/SR;a+=(x-a)*.45f;h+=(a-h)*.05f;put(s+i,((a-h)*expf(-q*24)*1.1f+sinf(TAU*190*q)*expf(-q*30)*.6f)*g,.08f,.28f);}}
static void swell(float t,float d,float g){int len=d*SR,s=(t-d)*SR;float a=0,b=0;for(int i=0;i<len;i++){float q=(float)i/len,x=rn();a+=(x-a)*(.1f+.5f*q);b+=(a-b)*.08f;put(s+i,(a-b)*g*q*q*q,sinf(q*4)*.4f,.5f);}}
// a hall: eight delay lines that feed each other (wraps, so the tail of the last bar is heard in the first)
static void hall(float wet,float size,float damp){static const int D0[8]={1423,1777,2029,2389,2713,3001,3407,3863};int D[8];float*b[8];int p[8]={0};float lp[8]={0};for(int k=0;k<8;k++){D[k]=D0[k]*size;b[k]=calloc(D[k],4);}int pre=.022f*SR;for(int pass=0;pass<2;pass++)for(int i=0;i<N;i++){int j=(i-pre+N)%N;float o[8],s=0;for(int k=0;k<8;k++){o[k]=b[k][p[k]];s+=o[k];}s*=.25f;float a=0,c=0;for(int k=0;k<8;k++){float v=o[k]-s;lp[k]+=(v-lp[k])*damp;float in=(k&1?SR_[j]:SL[j])*.5f;b[k][p[k]]=in+lp[k]*.86f;if(++p[k]>=D[k])p[k]=0;(k&1)?(c+=o[k]):(a+=o[k]);}if(pass){L[i]+=a*wet;R[i]+=c*wet;}}}
typedef struct{int r;int t[4];}Ch;
int main(int c,char**v){const char*T=v[1];float bpm;int bars;int calm=0;
 if(!strcmp(T,"menu")){bpm=76;bars=16;calm=1;}else if(!strcmp(T,"story")){bpm=66;bars=12;calm=1;}else if(!strcmp(T,"fight")){bpm=132;bars=24;}else{bpm=146;bars=28;}
 float B=60/bpm,M=B*4;N=bars*M*SR;L=calloc(N,4);R=calloc(N,4);SL=calloc(N,4);SR_=calloc(N,4);
 #define H ((rn())*.006f)
 if(!strcmp(T,"menu")){// D major leaning to B minor: Gmaj9 A F#m7 Bm | Gmaj9 A D D, then Em9 F#m G A | Bm A G A
  static const Ch ch[16]={{43,{59,62,66,69}},{45,{57,61,64,69}},{42,{57,61,64,66}},{47,{59,62,66,69}},{43,{59,62,66,69}},{45,{57,61,64,71}},{38,{57,62,66,69}},{38,{57,62,64,69}},{40,{55,59,62,66}},{42,{57,61,64,66}},{43,{59,62,66,67}},{45,{57,62,64,69}},{47,{59,62,66,69}},{45,{57,61,64,69}},{43,{59,62,66,69}},{45,{57,62,64,69}}};
  static const int pt[8]={0,2,1,3,2,1,3,2};for(int b=0;b<16;b++){const Ch*q=ch+b;float t=b*M;for(int k=0;k<4;k++)strs(t,q->t[k],M*.98f,.085f,(k-1.5f)*.35f,700+(b>7?500:0),.9f);strs(t,q->r,M*.98f,.11f,0,260,.7f);bass(t,q->r,B*1.8f,.26f,.06f);bass(t+B*2.5f,q->r+(b%4==3?12:7),B*1.3f,.17f,.06f);
   for(int k=0;k<8;k++){if((b%4==3&&k>5)||(b<1&&k<2))continue;pluck(t+k*B/2+H+.004f,q->t[pt[k]]+12-(k==0?12:0),(k%4?.2f:.28f)*(1+rn()*.12f),(k&1)?.38f:-.32f,.34f+(b>7?.1f:0),2.1f);}
   if(b%2==0)bell(t+B*3,q->t[3]+12,.05f,.55f,2.6f);if(b>7){shake(t+B,.05f,.3f,.05f);shake(t+B*3,.06f,.3f,.05f);shake(t+B*3.5f,.03f,-.3f,.04f);taiko(t,62,.2f,0,.5f);taiko(t+B*2.5f,62,.11f,0,.4f);}}
  // the tune: {beat, note, length}. Four calls and four answers
  static const float m[][3]={{0,78,1.5},{1.5,76,.5},{2,74,1},{3,69,1},{4,73,1.5},{5.5,74,.5},{6,76,2},{8,78,1},{9,81,1.5},{10.5,78,.5},{11,76,1},{12,74,3},{16,78,1.5},{17.5,76,.5},{18,74,1},{19,78,1},{20,81,1.5},{21.5,83,.5},{22,81,1},{23,76,1},{24,78,4.5},{32,79,1.5},{33.5,78,.5},{34,74,1},{35,71,1},{36,73,1},{37,76,1},{38,81,2},{40,83,1.5},{41.5,81,.5},{42,78,1},{43,74,1},{44,76,3},{48,86,1.5},{49.5,85,.5},{50,83,1},{51,78,1},{52,81,1.5},{53.5,78,.5},{54,76,2},{56,74,1},{57,78,1},{58,83,1.5},{59.5,81,.5},{60,76,3}};
  for(unsigned i=0;i<sizeof m/sizeof*m;i++)flute(m[i][0]*B+.01f,m[i][1],m[i][2]*B*.94f,.105f,-.08f,i&&m[i][0]-m[i-1][0]-m[i-1][2]<.1f?m[i-1][1]:0);}
 else if(!strcmp(T,"story")){// B minor, sparse: Bm G D A | Em Bm F#sus F# | G A Bm Bm
  static const Ch ch[12]={{35,{59,62,66,71}},{43,{59,62,67,71}},{38,{57,62,66,69}},{45,{57,61,64,69}},{40,{55,59,64,67}},{47,{59,62,66,71}},{42,{54,59,61,66}},{42,{54,58,61,66}},{43,{59,62,66,71}},{45,{57,61,64,69}},{47,{59,62,66,74}},{47,{59,61,66,69}}};
  for(int b=0;b<12;b++){const Ch*q=ch+b;float t=b*M;for(int k=0;k<4;k++)strs(t,q->t[k],M,.08f,(k-1.5f)*.4f,480,1.3f);strs(t,q->r,M,.12f,0,220,1.1f);
   static const int pt[6]={0,1,2,3,2,1};for(int k=0;k<6;k++)pluck(t+k*B*.5f+H+.01f,q->t[pt[k]]+(k==3?12:0),(k?.2f:.27f)*(1+rn()*.15f),(k-2.5f)*.16f,.24f,3);bell(t+B*3.5f,q->t[2]+24,.03f,(b&1)?.6f:-.6f,3);}
  static const float m[][3]={{2,78,1},{3,76,1},{4,74,3},{10,73,1},{11,74,1},{12,76,3},{16,79,2},{18,78,1},{19,76,1},{20,74,3},{24,73,2},{26,71,2},{28,70,3.5},{33,74,1},{34,78,2},{36,76,2},{38,73,2},{40,71,6}};
  for(unsigned i=0;i<sizeof m/sizeof*m;i++)flute(m[i][0]*B+.01f,m[i][1],m[i][2]*B*.95f,.085f,.06f,0);}
 else{int boss=!strcmp(T,"boss");// D minor drive, or C minor with the flat second for bosses
  static const Ch f8[8]={{38,{62,65,69,74}},{34,{62,65,70,74}},{36,{60,64,67,72}},{33,{61,64,69,73}},{38,{62,65,69,74}},{41,{60,65,69,72}},{34,{62,65,70,74}},{33,{61,64,69,76}}};
  static const Ch b8[8]={{36,{60,63,67,72}},{37,{61,65,68,73}},{32,{60,63,68,72}},{31,{59,62,67,71}},{36,{60,63,67,72}},{39,{58,63,67,70}},{37,{61,65,68,73}},{31,{59,62,65,71}}};
  const Ch*ch=boss?b8:f8;int brk=boss?12:8;
  static const int ac[8]={1,0,0,1,0,0,1,0};
  for(int b=0;b<bars;b++){const Ch*q=ch+b%8;float t=b*M;int quiet=b>=brk&&b<brk+4,lift=b>=bars-8,last=b%4==3;
   // low strings push in eighths, with the weight on 1, 4 and 7
   for(int k=0;k<8;k++){float a=ac[k]?1:.55f;int n=q->r+12+(k==7?(last?1:7):k==5?12:0);if(!quiet||k%2==0)strs(t+k*B/2,n,B*.3f,.16f*a*(quiet?.6f:1),-.12f,900+700*a,.018f);bass(t+k*B/2,q->r+(q->r<34?12:0),B*.36f,(quiet?.13f:.25f)*a,.16f);}
   if(boss&&!quiet)for(int k=0;k<16;k++)strs(t+k*B/4,q->t[k%3]+(k%6==5?12:0),B*.13f,.05f,.4f,1500,.012f);
   for(int k=0;k<4;k++)strs(t,q->t[k]-(k==3&&!lift?12:0),M*.96f,(lift?.075f:.055f),(k-1.5f)*.35f,lift?1900:1000,.25f);
   // drums
   if(!quiet){taiko(t,58,.62f,0,.55f);taiko(t+B*1.5f,58,.4f,-.1f,.4f);taiko(t+B*3,74,.46f,.12f,.4f);if(boss){taiko(t+B*.75f,90,.22f,.35f,.25f);taiko(t+B*2.25f,90,.25f,-.35f,.25f);taiko(t+B*3.5f,58,.4f,0,.35f);}snare(t+B,.2f);snare(t+B*3,.24f);for(int k=0;k<8;k++)shake(t+k*B/2,k&1?.085f:.05f,(k&1)?.28f:-.28f,.035f);if(last){for(int k=0;k<6;k++)taiko(t+B*2.5f+k*B/4,(k&1)?104:84,.2f+k*.05f,(k-2.5f)*.22f,.22f);}}
   else{taiko(t,50,.5f,0,.9f);clack(t+B*1.5f,1150,.13f,.4f);clack(t+B*2.5f,1150,.1f,-.4f);if(b==brk+3)for(int k=0;k<12;k++)taiko(t+B+k*B/4,78,.08f+k*.035f,0,.2f);}
   // koto runs
   static const int pt[8]={0,1,2,3,2,1,2,3};if(!quiet||1)for(int k=0;k<8;k++)if(quiet||k%8!=4)pluck(t+k*B/2+H+.006f,q->t[pt[(k+b)%8]]+(quiet?0:12),(quiet?.2f:.15f)*(1+rn()*.15f),(k&1)?.5f:-.5f,.5f,quiet?1.8f:.9f);
   if(b==0||b==brk+4||b==bars-8){swell(t,M*.9f,.34f);bell(t,q->t[3]+12,.07f,0,3.2f);}}
  // the tune, over eight bars. The flute has it first, high strings carry it home
  static const float mf[][3]={{0,74,1.5},{1.5,77,.5},{2,81,1.5},{3.5,79,.5},{4,77,1},{5,79,1},{6,74,2},{8,76,1.5},{9.5,79,.5},{10,84,1},{11,79,1},{12,81,1.5},{13.5,79,.5},{14,76,2},{16,74,1.5},{17.5,77,.5},{18,81,1},{19,86,1},{20,84,1.5},{21.5,81,.5},{22,77,2},{24,82,1.5},{25.5,81,.5},{26,79,1},{27,77,1},{28,76,1.5},{29.5,77,.5},{30,73,2}};
  static const float mb[][3]={{0,72,1},{1,75,.5},{1.5,79,2},{3.5,77,.5},{4,80,1},{5,79,.5},{5.5,77,1.5},{7,73,1},{8,75,1},{9,80,.5},{9.5,84,2},{11.5,82,.5},{12,83,1.5},{13.5,79,.5},{14,74,2},{16,72,1},{17,75,.5},{17.5,79,1.5},{19,84,1},{20,82,1.5},{21.5,79,.5},{22,75,2},{24,85,1.5},{25.5,84,.5},{26,80,1},{27,77,1},{28,79,1},{29,83,1},{30,86,1.9}};
  const float(*m)[3]=boss?mb:mf;int n=boss?sizeof mb/sizeof*mb:sizeof mf/sizeof*mf;
  for(int pass=0;pass<2;pass++){float t0=pass?(bars-8)*M:(boss?4:0)*M;for(int i=0;i<n;i++){float t=t0+m[i][0]*B;if(pass){strs(t,m[i][1],m[i][2]*B*.92f,.17f,0,3000,.05f);strs(t,m[i][1]-12,m[i][2]*B*.92f,.12f,.1f,2000,.05f);}flute(t+.01f,m[i][1],m[i][2]*B*.92f,pass?.07f:.12f,.05f,i&&!pass?m[i-1][1]:0);}}
  // the quiet bars answer with four long notes
  static const float af[4]={81,79,77,76},ab[4]={79,77,75,74};for(int i=0;i<4;i++){flute((brk+i)*M,boss?ab[i]:af[i],M*.85f,.1f,0,0);}
 }
 hall(calm?.26f:.17f,calm?1.5f:1.05f,calm?.5f:.55f);
 // take out rumble, level it, and round off the peaks
 float hl=0,hr=0,pk=0,lc=calm?.0035f:.014f,la=calm?1:.6f;double e=0;for(int z=0;z<2;z++)for(int i=0;i<N;i++){hl+=(L[i]-hl)*lc;hr+=(R[i]-hr)*lc;if(z){L[i]-=hl*la;R[i]-=hr*la;e+=L[i]*L[i]+R[i]*R[i];}}float g=(calm?.115f:.15f)/sqrt(e/N/2);
 for(int i=0;i<N;i++){L[i]=tanhf(L[i]*g*1.05f)*.95f;R[i]=tanhf(R[i]*g*1.05f)*.95f;pk=fmaxf(pk,fmaxf(fabsf(L[i]),fabsf(R[i])));}
 // half a second of the loop's end goes first and of its beginning last, so the player can loop inside and never meet the encoder's silence
 int P=SR/2,n=N+2*P;FILE*o=fopen(v[2],"wb");unsigned h[11]={0x46464952,36+n*4,0x45564157,0x20746d66,16,0x20001,SR,SR*4,0x100004,0x61746164,n*4};fwrite(h,4,11,o);for(int i=-P;i<N+P;i++){int j=(i+N)%N;short s[2]={L[j]*32000,R[j]*32000};fwrite(s,2,2,o);}fclose(o);printf("%s %.3f s loop, peak %.2f\n",T,(float)N/SR,pk);return 0;}
