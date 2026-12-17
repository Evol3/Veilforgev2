"""Draw every sprite sheet. Run from this folder: python3 export.py"""
from cast import *;from moves import *;import io,base64,os
from multiprocessing import Pool
from PIL import ImageDraw
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art/')
# rows: idle, walk, attack, first skill, other skills, ultimate, hurt, KO
def rows(k,c):
  a,s1,s2,u=OWN[k] if k in OWN else (ATTACK[c.attack],CASTS[c.cast],CASTS[c.cast],ULTS[c.ult]);return[ANIM['IDLE'],ANIM['WALK'],a,s1,s2,u,ANIM['HURT'],ANIM['KO']]
def sheet(k):
  c={**ALL,**STORY}[k]();S_=Image.new('RGBA',(W*8,H*8))
  for r,l in enumerate(rows(k,c)):
    for i,p in enumerate(l):S_.paste(draw(c,p),(i*W,r*H))
  return k,S_
def card(k,S_):  # a small card picture for people with no painting
  f=S_.crop((W+18,12,W+18+56,12+84)).resize((320,480),Image.NEAREST);c={**ALL,**STORY}[k].fx;b=Image.new('RGB',(320,480));d=ImageDraw.Draw(b)
  for y in range(480):d.line((0,y,320,y),fill=tuple(int(14+v*.4*(1-y/480)) for v in c[0]))
  b.paste(f,(0,70),f);return b
if __name__=='__main__':
  import sys
  SHEETS={f.split('.')[0] for f in os.listdir('../sheets/in')}  # these come from concept sheets, see tools/sheets/sheets.py
  ks=sys.argv[1:] or [k for k in [*ALL,*STORY] if k not in SHEETS];tot=0
  with Pool(2) as P_:res=dict(P_.map(sheet,ks))
  enc=lambda im,f,**a:(im.save(b:=io.BytesIO(),f,**a),'data:image/'+f.lower()+';base64,'+base64.b64encode(b.getvalue()).decode())[1]
  for k,S_ in res.items():
    u=enc(S_.quantize(200,method=2),'PNG',optimize=True);tot+=len(u);k in ALL or open(O+f't-{k}.js','w').write(f'ART.t.{k}="'+enc(card(k,S_),'WEBP',quality=82)+'"');open(O+f's-{k}.js','w').write(f'ART.s.{k}="{u}"')
  n=len(res);Q=Image.new('RGB',(W*7*2,H*-(-n//7)*2),(96,90,120))
  for i,(k,S_) in enumerate(res.items()):f=S_.crop((W,0,2*W,H)).resize((W*2,H*2),Image.NEAREST);Q.paste(f,(i%7*W*2,i//7*H*2),f)
  Q.save('/tmp/all.png');own=[k for k in res if k in OWN]
  if own:
    U=Image.new('RGB',(W*8,H*4*len(own)),(70,64,96))
    for i,k in enumerate(own):
      for j,r in enumerate((2,3,4,5)):f=res[k].crop((0,r*H,8*W,(r+1)*H));U.paste(f,(0,(i*4+j)*H),f)
    U.save('/tmp/own.png')
  print(tot//1024,'KB')
