"""The large picture sheets once more, in a form a phone's graphics chip reads as it is (ASTC, blocks of 6 x 6): about a ninth of the memory.   Run: build.py does it by itself.
In:  dist/art/s-<id>.js of every fighter in FILMS, and every dist/art/x-<id>.js that holds an effect sheet over BIG bytes when opened.
Out: dist/art/as-<id>.js (the moves a fight needs from its first second: stance, run, strike, being hit) and dist/art/at-<id>.js (all the others, fetched while the fight goes on), dist/art/ax-<id>.js, a small dist/art/i-<id>.js with the strip the pages play, and the list of them in src/view/packed.js.
A file remembers the mark of the sheet it was made from. If a sheet is new and the encoder (pip install -r requirements.txt) is missing, it leaves the list and the game uses the ordinary picture, so an old copy never shows up."""
import base64,glob,gzip,hashlib,io,json,os,re
from concurrent.futures import ThreadPoolExecutor
BIG=3e6;B=6;WAY='3' # change WAY when the way of packing changes
mark=lambda s:hashlib.sha1((WAY+s).encode()).hexdigest()[:12]
FIRST='idle walk atk hurt heavy'.split()
def picture(src):
  from PIL import Image
  Image.MAX_IMAGE_PIXELS=None;return Image.open(io.BytesIO(base64.b64decode(src.split(',',1)[1]))).convert('RGBA')
def pack(im):
  import numpy as np,astc_encoder as A
  a=np.asarray(im).copy()
  a[...,:3]=(a[...,:3].astype(np.uint16)*a[...,3:]+127)//255 # the renderer blends colours already multiplied with their alpha
  c=A.ASTCConfig(A.ASTCProfile.LDR,B,B,quality=A.ASTCQualityPreset.MEDIUM);x=A.ASTCContext(c);i=A.ASTCImage(A.ASTCType.U8,im.width,im.height,1,a.tobytes())
  d=x.compress(i,A.ASTCSwizzle.from_str('RGBA'));assert len(d)==-(-im.width//B)*-(-im.height//B)*16
  return dict(w=im.width,h=im.height,z=base64.b64encode(gzip.compress(d,9,mtime=0)).decode())
def old(f,m):
  try:return open(f,encoding='utf-8').read(80).startswith(f'/*{m}*/')
  except FileNotFoundError:return False
def put(f,m,t):open(f,'w',encoding='utf-8').write(f'/*{m}*/'+t)
def pages(im,F): # the same frames laid out again on two pages, each frame on whole blocks so that neighbours never touch
  from PIL import Image
  one=lambda k,v:range(v[0],v[0]+(max(v[2])+1 if len(v)>2 else len(v[1])))
  A={i for k,v in F['an'].items() if k.rstrip('~') in FIRST for i in one(k,v)};at=F['at'];spot={i:tuple(a[:4]) for i,a in enumerate(at)};first={spot[i] for i in A if i<len(at)};put={};out=[]
  for p,group in enumerate((first,set(spot.values())-first)):
    W=2046 if sum(c[2]*c[3] for c in group)<2046*4600 else 4092;x=y=tall=0;P=[] # a page stays well under 8192 high, the most some phones take
    for c in sorted(group,key=lambda c:(-c[3],c)):
      w,h=(-(-c[2]//B)+1)*B,(-(-c[3]//B)+1)*B
      if x+w>W:x=0;y+=tall;tall=0
      P.append((c,x,y));put[c]=[p,x,y];x+=w;tall=max(tall,h)
    o=Image.new('RGBA',(W,max(y+tall,B)))
    for c,x,y in P:o.paste(im.crop((c[0],c[1],c[0]+c[2],c[1]+c[3])),(x,y))
    out.append(o)
  return out,[put[spot[i]] for i in range(len(at))]
def sheet(f):
  id=os.path.basename(f)[2:-3];t=open(f,encoding='utf-8').read();m=mark(t);o=[f'dist/art/as-{id}.js',f'dist/art/at-{id}.js'];i=f'dist/art/i-{id}.js'
  u=json.loads(re.search(r'ART\.s\.\w+=("[^"]*")',t)[1]);l=re.search(r'\(ART\.l=ART\.l\|\|\{\}\)\.\w+=("[^"]*")',t)
  if not old(i,m):put(i,m,f'(ART.l=ART.l||{{}}).{id}={l[1]}')
  if not all(old(x,m) for x in o):
    P,at=pages(picture(u),FILMS[id])
    for k,(x,p) in enumerate(zip(o,P)):z=pack(p);put(x,m,f'ART.z["{id}.{k}"]='+json.dumps({**z,**({} if k else {'at':at})},separators=(',',':')))
  return id
def effects(f):
  from PIL import Image
  id=os.path.basename(f)[2:-3];t=open(f,encoding='utf-8').read();m=mark(t);o=f'dist/art/ax-{id}.js'
  if old(o,m):return id
  d=json.loads(t.strip().rstrip(';').split('=',1)[1]);n=0
  for j in d.values():
    im=Image.open(io.BytesIO(base64.b64decode(j['src'].split(',',1)[1])))
    if im.width*im.height*4<BIG:continue
    n+=1;im=picture(j['src']);z=pack(im);p=min(j['peak']+1,j['n']-1);w,h=im.width/j['cols'],im.height/j['rows'];x,y=p%j['cols']*w,p//j['cols']*h;b=io.BytesIO()
    q=im.crop((round(x),round(y),round(x+w),round(y+h)));q.thumbnail((360,360));q.save(b,'WEBP',quality=82) # one picture for the cards
    j['src']='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode();j['z']=z
  if not n:return None
  put(o,m,'ART.x='+json.dumps(d));return id
def run():
  global FILMS
  FILMS=json.loads(re.search(r'FILMS=(.*);',open('src/view/films.js').read())[1]);miss=[]
  def safe(g):
    def h(f):
      try:return g(f)
      except ImportError:miss.append(f)
    return h
  with ThreadPoolExecutor(3) as P:s=[x for x in P.map(safe(sheet),[f'dist/art/s-{i}.js' for i in FILMS]) if x];x=[x for x in P.map(safe(effects),sorted(glob.glob('dist/art/x-*.js'))) if x]
  open('src/view/packed.js','w').write('// Written by tools/packed.py: the sheets that also exist in a form for phones, about a ninth of the memory\nconst PACKED='+json.dumps({'s':s,'x':x},separators=(',',':'))+';\n')
  if miss:print('not packed, encoder missing:',*miss)
if __name__=='__main__':run()
