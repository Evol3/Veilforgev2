"""Painted effects that every fighter shares: fire, splash, leaves, void, bolt, ring, dust.   Run: python3 tools/motion/sheets.py <folder with fire.png ...>
Each picture is a sheet of 4 x 4 frames of 256 on black (the owner's Drive has them as fx_<name>_sheet.png). Black becomes see-through. Writes dist/art/x-fx.js; particles.js plays them as fx-<name>."""
import sys,os,json,numpy as np
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pack import effect,uri
# frames a second, how far down the frame it stands, solid: keeps its own shadows instead of glowing
KIND={'fire':(24,.5,0),'splash':(22,.86,1),'leaves':(22,.5,1),'void':(20,.9,0),'bolt':(30,.99,0),'ring':(26,.5,0),'dust':(18,.82,1)}
X={}
for k,(fps,foot,solid) in KIND.items():
  a=np.asarray(Image.open(os.path.join(sys.argv[1],k+'.png')).convert('RGB')).astype(np.float32);a=np.clip((a-10)*255/245,0,255);m=a.max(2,keepdims=True)
  al=np.clip(m*3,0,255) if solid else m;c=np.where(al>1,a*255/np.maximum(al,1),0)
  im=Image.fromarray(np.dstack([c,al]).clip(0,255).astype(np.uint8));e=effect(im,15,256,256,128,256*foot,'center' if foot==.5 else 'ground',fps,2,[2],k.title());e['src']=uri(im,58);e['cols']=e['rows']=4;X['fx-'+k]=e
open('dist/art/x-fx.js','w').write('ART.x='+json.dumps(X));print({k:len(v['src'])//1024 for k,v in X.items()})
