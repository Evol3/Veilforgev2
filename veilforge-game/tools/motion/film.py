"""Animated pictures to a sprite sheet.   Run: python3 tools/motion/film.py <id> <folder with the clips> [quality], then python3 build.py
Reads art/motion/<id>-film.json: {"scale": size of a drawn pixel in the sheet, "feet": [x, y on the drawing], "lift": how high the leap goes, "light" and "sat": brighter and more colourful than drawn, "size": how large the fighter stands in battle, "gap": seconds between the cuts of the first skill, for one that stays on the ground, "reach": how far from the enemy the fighter stops (34 if left out), "far": {move: the same for one move, for a weapon thrown from a distance}, "set": seconds of the ultimate's own scene, "raw": the ultimate shows the fighter in battle only, without the portrait shots, "hit": {move: seconds}, "combo": [seconds, three],
 "moves": {name: {"from": clip.mp4 or a folder of pictures, "pick": [frame numbers, or [clip, number, {"sq":,"rot":,"dx":,"dy":,"scale":,"feet":,"cut":}]], "t": seconds each or a list, "feet": [x,y], "scale": n}}}. "same": name uses another move's frames.
"sharp": finer frames for battle. "lies": seconds into ko when the body lands; it then stays on the floor instead of turning to ash, and the result waits for it. "room": [left, right, up] more sheet pixels around the 384 x 288 cell, for wings that open wide. "flow": [moves] that also show the drawn pictures between the chosen ones, apart from "skip": {clip: [numbers]}, where something is drawn wrong.
Writes dist/art/s-<id>.js (frames of 384 x 288 times sharp, feet at 158,261, trimmed and packed; and a small strip for the pages) and the fighter's line in src/view/films.js. The clips are too large for the repo, they are in the owner's Google Drive."""
import sys,os,json,io,base64,re,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key import key,fit,rgba
from look import frames
W,H,FX,FY,C=384,288,158,261,10;PAGE=['idle','walk','cast2'];TALL=8190;HEAD=28 # rows above the 288 for a weapon or fist held high
def read(x): # "cut": everything right of this column of the drawing is painted over with the backdrop
  p=cv2.imread(x[0])
  if 'cut' in x[1]:p[:,x[1]['cut']:]=p[2,2]
  return p
# Every drawn picture the clip has between two chosen ones is shown too, so a move flows at up to STEP seconds a picture. The chosen pictures still arrive at the same moment, so no hit moves. A held pose keeps its hold: only its last moments fill up
STEP=.042
def dense(v,start,all=0,skip={}):
  P=[(list(p) if isinstance(p,list) else [v['from'],p])+[{}] for p in v['pick']];P=[p[:3] for p in P];t=v['t'] if isinstance(v['t'],list) else [v['t']]*len(P);o=[];T=[]
  if start and 2<=P[0][1]<=10 and t[0]>=.045:p=[P[0][0],P[0][1]//2,P[0][2]];o,T=[p],[t[0]*.45];t=[t[0]*.55]+t[1:]
  for i,(p,d) in enumerate(zip(P,t)):
    o.append(p);n=P[i+1] if i+1<len(P) else None;g=n[1]-p[1] if n and n[0]==p[0] and n[2]==p[2] else 0;m=(g-1 if all else min(g-1,int(d/STEP+.25)-1)) if g>1 else 0
    K=[q for q in sorted({p[1]+round(g*(k+1)/(m+1)) for k in range(max(m,0))}) if q not in skip.get(p[0],[])];m=len(K)
    if not m:T.append(d);continue
    s=d/(m+1) if d<.15 else STEP;T.append(d-s*m)
    for q in K:o.append([p[0],q,p[2]]);T.append(s)
  return o,[round(x,4) for x in T]
def main(id,src,q=84):
  J=json.load(open(f'art/motion/{id}-film.json'));S=[];an={};keep={}
  names=sorted((m for m in J['moves'] if 'same' not in J['moves'][m]),key=lambda m:m!='idle');clips={}
  get=lambda f:clips[f] if f in clips else clips.setdefault(f,frames(os.path.join(src,f)))
  for m in names:
    v=J['moves'][m]
    if m in J.get('flow',[]):
      was=[(p if isinstance(p,list) else [v['from'],p])[:2] for p in v['pick']];wt=v['t'];v['pick'],v['t']=dense(v,m in('atk','cast','cast2','aura'),m=='idle',J.get('skip',{}));now=[p[:2] for p in v['pick']];at_=[];z=0
      for p in was:z=now.index(p,z);at_.append(z);z+=1
      # the scenes of the ultimate name their pictures by number, so a move keeps its chosen ones under its own name. The full row is <move>~, for the fight
      if m!='idle':an[m+'~']=[len(S),v['t']];keep[m]=(len(S),wt if isinstance(wt,list) else [wt]*len(was),at_)
    t=v['t'] if isinstance(v['t'],list) else [v['t']]*len(v['pick']);assert len(t)==len(v['pick']),m
    if m=='idle' and len(t)==2*C and not J.get('flow'): # the pages play the first row with css, so it holds every second frame. The third entry gives battle the true order
      v['pick']=v['pick'][::2]+v['pick'][1::2]
    an[m]=[len(S),t]+([[i//2+i%2*C for i in range(2*C)]] if m=='idle' and len(t)==2*C and not J.get('flow') else []);full=[(p if isinstance(p,list) else [v['from'],p])+[{}] for p in v['pick']];S+=[(get(p[0])[p[1]],{'scale':J['scale'],'feet':J['feet'],**{k:v[k] for k in('scale','feet') if k in v},**p[2]}) for p in full]
  for m,x in keep.items():an[m]=list(x)
  for m,v in J['moves'].items():
    if 'same' in v:an[m]=[an[v['same']][0],v.get('t',an[v['same']][1])]
  # sharp: how much finer the battle frames are than 384 x 288. Each frame is trimmed and packed, so that costs no more memory
  k=J.get('sharp',1);rl,rr,ru=J.get('room',(0,0,0));up=round((HEAD+ru)*k);le=round(rl*k);w,h=round(W*k)+le+round(rr*k),round(H*k)+up
  one=lambda x:None if x is None else rgba(fit(key(read(x)),x[1]['scale']*k,*x[1]['feet'],w,h,FX*k+le,FY*k+up,**{q:x[1][q]*(k if q in('dx','dy') else 1) for q in('sq','rot','dx','dy') if q in x[1]}),J.get('light',1),J.get('sat',1))
  kin=[repr(x) for x in S];first=[kin.index(q) for q in kin] # a picture used by several moves is stored once
  with ThreadPoolExecutor(4) as P:Z=list(P.map(lambda i:one(S[i]) if first[i]==i else None,range(len(S))))
  cut=[]
  for z in Z:
    if z is None:cut.append(None);continue
    a=z[...,3]>6;ys,xs=np.where(a.any(1))[0],np.where(a.any(0))[0];cut.append((max(0,xs[0]-2),max(0,ys[0]-2),min(w,xs[-1]+3),min(h,ys[-1]+3)))
  O=np.zeros((TALL,4096,4),np.uint8);at=[[0,0,1,1,0,0] for _ in S];x=y=tall=0
  for i in sorted((i for i in range(len(S)) if cut[i]),key=lambda i:cut[i][1]-cut[i][3]): # tallest first, in shelves
    a,b,c,d=map(int,cut[i])
    if x+c-a>4096:x=0;y+=tall+2;tall=0
    assert y+d-b<=TALL,'too many frames, lower "sharp"'
    O[y:y+d-b,x:x+c-a]=Z[i][b:d,a:c];at[i]=[x,y,c-a,d-b,a-le,b-up];x+=c-a+2;tall=max(tall,d-b)
  at=[at[i] for i in first];Z=[Z[i] for i in first];high=y+tall;webp=lambda p:(lambda b:(p.save(b,'WEBP',quality=q,method=4),'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())[1])(io.BytesIO())
  # the pages play a strip with css: idle, walk and cast2, ten frames each
  L=Image.new('RGBA',(256*C,192*3))
  for r,m in enumerate(PAGE):
    q=len(an[m][1]) # a longer stance is thinned out to ten
    for n in range(min(C,q)):L.paste(Image.fromarray(Z[an[m][0]+(an[m][2][n*q//C if q>C else n] if len(an[m])>2 and J.get('flow') else n*q//C if C<q and J.get('flow') else n*q//C if C<q<2*C else n)][up:,le:le+round(W*k)]).resize((256,192),Image.LANCZOS),(n*256,r*192))
  O=Image.fromarray(O[:high]);a,b=webp(O),webp(L);open(f'dist/art/s-{id}.js','w').write(f'ART.s.{id}={json.dumps(a)};(ART.l=ART.l||{{}}).{id}={json.dumps(b)}')
  F=open('src/view/films.js').read();D=json.loads(re.search(r'FILMS=(.*);',F).group(1));D[id]=dict(w=4096,h=high,k=k,at=at,an=an,hit=J['hit'],combo=J['combo'],lift=J.get('lift',0),z=J.get('size',1),**{q:J[q] for q in('gap','reach','far','set','tall','raw','lies') if q in J})
  open('src/view/films.js','w').write(re.sub(r'FILMS=.*;',lambda _:'FILMS='+json.dumps(D,separators=(',',':'))+';',F));O.save(f'/tmp/film-{id}.png');print(len(S),'frames',O.size,len(a)//1024,'+',len(b)//1024,'KB')
if __name__=='__main__':main(sys.argv[1],sys.argv[2],*map(int,sys.argv[3:4]))
