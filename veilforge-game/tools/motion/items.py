"""Painted pictures of weapons and ability cards.   Run: python3 tools/motion/items.py, then build.py
Takes art/items/weapon_<weapon id>.png (painted on plain green, or plain magenta when the weapon is green) and art/items/card_<card id>.png (full pictures, 3 by 4).
Weapons are cut out and trimmed. Writes dist/art/items-w.js and items-c.js, and src/view/pictured.js, which says who has a picture. Whatever has none keeps its old symbol."""
import base64,glob,json,os,re,cv2,numpy as np
S='art/items/'
def cut(a):
  a=a[...,:3].astype(np.float32);bg=np.median(np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3)]),0)
  # how much more like the ground's own colour than anything else a point is. The ground is green, or magenta for weapons that are green themselves (cv2 order: blue, green, red)
  pink=bg[1]<min(bg[0],bg[2]);hi=np.maximum(a[...,0],a[...,2]);lo=np.minimum(a[...,0],a[...,2]);g=lo-a[...,1] if pink else a[...,1]-hi
  G=max(30,min(bg[0],bg[2])-bg[1] if pink else bg[1]-max(bg[0],bg[2]));al=np.clip(1.12-g/G*1.25,0,1);k=g.clip(0)*((al<=.98) if pink else 1-(al>.98)*.5) # no coloured edge
  if pink:a[...,0]-=k;a[...,2]-=k
  else:a[...,1]-=k
  n,l,st,_=cv2.connectedComponentsWithStats((al>.35).astype(np.uint8));big=st[1:,4].max();al*=np.isin(l,[0]+[i for i in range(1,n) if st[i,4]>big*.002])
  ys,xs=np.where(al>.2);a=np.dstack([a,al*255])[ys.min():ys.max()+1,xs.min():xs.max()+1];h,w=a.shape[:2];s=max(h,w);o=np.zeros((s,s,4),np.float32);o[(s-h)//2:(s-h)//2+h,(s-w)//2:(s-w)//2+w]=a
  o[...,:3]*=o[...,3:]/255;o=cv2.resize(o,(224,224),interpolation=cv2.INTER_AREA);o[...,:3]/=np.maximum(o[...,3:]/255,.004);return o.clip(0,255).astype(np.uint8)
def uri(a,q):return'data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',a,[cv2.IMWRITE_WEBP_QUALITY,q])[1]).decode()
if __name__=='__main__':
  out={}
  for k,name in(('w','weapon'),('c','card')):
    d={}
    for f in sorted(glob.glob(f'{S}{name}_*.png')):
      a=cv2.imread(f);d[re.sub(r'.*'+name+'_|\\.png$','',f)]=uri(cut(a),86) if k=='w' else uri(cv2.resize(a,(270,360),interpolation=cv2.INTER_AREA),80)
    out[k]=list(d);open(f'dist/art/items-{k}.js','w').write('ART.i='+json.dumps(d));print(name,len(d),os.path.getsize(f'dist/art/items-{k}.js')//1024,'KB')
  open('src/view/pictured.js','w').write('// Written by tools/motion/items.py: which weapons (w) and cards (c) have a painted picture\nconst PICTURED='+json.dumps(out)+';\n')
