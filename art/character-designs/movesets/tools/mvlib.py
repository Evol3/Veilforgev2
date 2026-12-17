
import numpy as np, json, os, sys
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
GEN='/workspace/vf-moveset-work/gen'
BW,BH,AX,AY=384,256,160,244
FW,FH,FAX,FAY=640,384,256,352
def keymask(a,key):
    a=a.astype(int); R,G,B=a[...,0],a[...,1],a[...,2]
    if key=='green':
        bg=(G-np.maximum(R,B)>40)&(G>110)
    else:
        bg=(R-G>70)&(B-G>40)&(G<110)&(B<R+30)
    return ~bg
def despill(a,key):
    a=a.astype(int).copy(); R,G,B=a[...,0],a[...,1],a[...,2]
    if key=='green':
        m=np.maximum(R,B); G2=np.where(G>m+8,m+8,G); a[...,1]=G2
    else:
        lim=G+30; a[...,0]=np.where(R>lim+40,np.minimum(R,lim+40),R); a[...,2]=np.where(B>lim+20,np.minimum(B,lim+20),B)
    return np.clip(a,0,255).astype(np.uint8)
def extract(name,rows,cols,key):
    img=Image.open(f'{GEN}/{name}.jpg').convert('RGB'); a=np.asarray(img); H,W=a.shape[:2]
    fg=keymask(a,key)
    fg=ndi.binary_opening(fg,iterations=1)
    lab,n=ndi.label(fg)
    sizes=ndi.sum(fg,lab,range(1,n+1))
    cents=ndi.center_of_mass(fg,lab,range(1,n+1))
    cells={}
    big=max(sizes) if n else 0
    bodies=[i for i in range(n) if sizes[i]>=big*0.25]
    for i in range(n):
        if sizes[i]<30: continue
        cy,cx=cents[i]
        r=min(rows-1,int(cy/H*rows)); c=min(cols-1,int(cx/W*cols))
        cells.setdefault((r,c),[]).append(i+1)
    a2=despill(a,key)
    out=[]
    for r in range(rows):
        for c in range(cols):
            Ls=cells.get((r,c),[])
            m=np.isin(lab,Ls)
            ys,xs=np.nonzero(m)
            if len(ys)==0: out.append(None); continue
            y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
            rgba=np.dstack([a2[y0:y1,x0:x1],(m[y0:y1,x0:x1]*255).astype(np.uint8)])
            out.append(dict(img=rgba,row=r,col=c,bottom=y1,top=y0,x0=x0,H=H,W=W))
    # baseline per row = max bottom
    for r in range(rows):
        bs=[f['bottom'] for f in out if f and f['row']==r]
        for f in out:
            if f and f['row']==r: f['base']=max(bs)
    return out
_pal={}
def palette(cid,n=72):
    if cid in _pal: return _pal[cid]
    srcs=[f'/workspace/vf-moveset/art/character-designs/cast-revamp/{cid}/sheet.png',f'/workspace/vf-moveset/art/character-designs/cast-revamp/{cid}/pixel.png']
    px=[]
    for s in srcs:
        a=np.asarray(Image.open(s).convert('RGBA')); px.append(a[a[...,3]>200][:,:3])
    px=np.concatenate(px)
    im=Image.fromarray(px.reshape(1,-1,3))
    q=im.quantize(n,method=Image.MEDIANCUT)
    _pal[cid]=q
    return q
def snap(rgba,cid):
    im=Image.fromarray(rgba[...,:3]); q=im.quantize(palette=palette(cid),dither=Image.NONE).convert('RGB')
    return np.dstack([np.asarray(q),rgba[...,3]])
def clean_alpha(rgba,minpix=6):
    al=rgba[...,3]>127
    lab,n=ndi.label(al)
    if n:
        sz=ndi.sum(al,lab,range(1,n+1))
        for i,s in enumerate(sz):
            if s<minpix: al[lab==i+1]=False
    o=rgba.copy(); o[...,3]=np.where(al,255,0); o[~al,:3]=0
    return o
def torso_x(rgba):
    al=rgba[...,3]>0; h=al.shape[0]
    band=al[int(h*0.45):int(h*0.75)]
    ys,xs=np.nonzero(band)
    return float(np.median(xs)) if len(xs) else al.shape[1]/2
def feet_y(rgba):
    al=rgba[...,3]>0
    rows=np.nonzero(al.sum(1)>=3)[0]
    return rows.max()+1 if len(rows) else al.shape[0]
