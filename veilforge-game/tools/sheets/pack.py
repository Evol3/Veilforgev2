"""Turn a finished 8x8 game sheet from the Grok bots into a battle sprite.
Run: python tools/sheets/pack.py <fighter id> <game-sheet.png> [output folder]
Sheets are 8 x 8 cells of 512 x 384, feet at 210,346 (docs: art/character-designs/movesets/SPEC.md in the repo). They are packed at 384 x 288 a cell, which a phone can hold ten of."""
import cv2,sys,base64,os,numpy as np
from PIL import Image
import io
i,f=sys.argv[1:3];out=sys.argv[3] if len(sys.argv)>3 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../dist/art')
m=cv2.imread(f,cv2.IMREAD_UNCHANGED);assert m is not None and m.shape==(3072,4096,4),'must be 4096x3072 with a see-through background'
for r,n in enumerate((6,8,7,6,6,8,3,6)):
  c=[m[r*384:r*384+384,k*512:k*512+512,3] for k in range(8)];full=[k for k in range(8) if c[k].any()]
  if full and full!=list(range(n)):print('warning: row',r+1,'has poses',full,'and should have',n)
  for k in full:
    if c[k][0].any()or c[k][-1].any()or c[k][:,0].any()or c[k][:,-1].any():print('warning: row',r+1,'pose',k+1,'touches the edge of its cell')
a=m[...,3:].astype(np.float32)/255;p=np.dstack([m[...,:3]*a,m[...,3]]).astype(np.float32);p=cv2.resize(p,(3072,2304),interpolation=cv2.INTER_AREA);al=p[...,3:]/255;rgb=np.where(al>0,p[...,:3]/np.maximum(al,1e-3),0)
o=np.dstack([rgb[...,::-1],p[...,3]]).clip(0,255).astype(np.uint8);b=io.BytesIO();Image.fromarray(o).save(b,'WEBP',quality=82,method=4)
open(os.path.join(out,f's-{i}.js'),'w').write(f'ART.s["{i}"]="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}";');print(i,len(b.getvalue())//1024,'KB')
