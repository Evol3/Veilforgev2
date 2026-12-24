"""Do a drawn fighter's moves match and flow?   Run: python3 tools/motion/check.py [ids] [--sheet folder]
Unpacks the finished sheets and measures, for every move: how much changes from picture to picture (0 = the same picture, 1 = no overlap), where that jumps,
how long the longest still picture stands, how well the move joins the stance, whether the feet stay on the ground line and the figure keeps its size.
--sheet also saves one contact sheet for each fighter."""
import sys,re,json,io,base64,os,numpy as np
from PIL import Image
W,H,FEET=384,288,261
def load(id,F):
  s=open(f'dist/art/s-{id}.js').read();f=F[id];im=Image.open(io.BytesIO(base64.b64decode(re.search(r'base64,([^"]+)"',s)[1]))).convert('RGBA');k=f['k'];o=[]
  for x,y,w,h,l,t in f['at']:
    c=Image.new('RGBA',(round(W*k),round(H*k)));c.paste(im.crop((x,y,x+w,y+h)),(l,t));o.append(c.resize((W,H),Image.BILINEAR))
  return o
def diff(a,b):
  A,B=[np.asarray(x.resize((W//3,H//3),Image.BOX),np.int16) for x in(a,b)];m,n=A[...,3]>90,B[...,3]>90;u=(m|n).sum()
  return 0 if not u else float(((m^n).sum()+(np.abs(A[...,:3]-B[...,:3]).mean(2)*(m&n)).sum()/110)/u)
def box(a):
  m=np.asarray(a)[...,3]>120;r=np.where(m.sum(1)>3)[0];return(int(r[0]),int(r[-1])) if len(r) else(0,0)
def check(id,F,out=None):
  P=load(id,F);an=F[id]['an'];rest=P[an['idle'][0]];rows=[];print('\n'+id)
  for m,(s,t,*o) in an.items():
    q=[s+i for i in(o[0] if o and o[0] else range(len(t)))];X=[P[i] for i in q];rows.append((m,X));d=[diff(a,b) for a,b in zip(X,X[1:])]+([diff(X[-1],X[0])] if m in('idle','walk') else [])
    tt=[t[i] for i in range(len(q))];med=np.median(d) if d else 0;same=[i for i,x in enumerate(d) if x<.012];jump=[(i+1,round(x,2)) for i,x in enumerate(d) if x>max(.62,2.6*med) or(m in('idle','walk') and x>max(.12,2.2*med))]
    B=[box(x) for x in X];low=[b[1]-FEET for b in B];print(f'  {m:6} {len(q):2} pictures {sum(tt):.2f}s  {len(q)/sum(tt):4.1f}/s  change {med:.2f}  most {max(d or [0]):.2f}  longest still {max(tt):.2f}s  into {diff(rest,X[0]):.2f}  out {diff(X[-1],rest):.2f}  feet {min(low)}..{max(low)}  tall {min(b[1]-b[0] for b in B)}..{max(b[1]-b[0] for b in B)}'+(f'  JUMPS {jump}' if jump else '')+(f'  same {same}' if same else ''))
  if out:
    n=max(len(x) for _,x in rows);S=Image.new('RGB',(n*128,len(rows)*96),(70,74,84))
    for r,(_,X) in enumerate(rows):
      for c,x in enumerate(X):y=x.resize((128,96));S.paste(y,(c*128,r*96),y)
    S.save(f'{out}/{id}.jpg',quality=88)
if __name__=='__main__':
  a=sys.argv[1:];out=None
  if '--sheet' in a:i=a.index('--sheet');out=a[i+1];del a[i:i+2]
  F=json.loads(re.search(r'FILMS=(.*);',open('src/view/films.js').read())[1])
  for id in a or F:check(id,F,out)
