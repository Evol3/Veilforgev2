
import numpy as np, json, os, sys, math
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
import mvlib
from mvlib import keymask, despill, snap, clean_alpha, palette
GEN='/workspace/vf-moveset-work/gen'
REPO='/workspace/vf-moveset'
BW,BH,AX,AY=768,512,320,488
FW,FH,FAX,FAY=1280,768,512,704
OX,OY=FAX-AX,FAY-AY   # body origin inside fx canvas = (192,216)
TARGET=340
def fill_rgb(rgba):
    a=rgba[...,3]>0
    if a.all() or not a.any(): return rgba
    idx=ndi.distance_transform_edt(~a,return_distances=False,return_indices=True)
    o=rgba.copy(); o[...,:3]=rgba[idx[0],idx[1],:3]; return o
def rescale(rgba,s):
    h,w=rgba.shape[:2]; nw,nh=max(1,round(w*s)),max(1,round(h*s))
    f=fill_rgb(rgba)
    rgb=np.asarray(Image.fromarray(f[...,:3]).resize((nw,nh),Image.LANCZOS))
    al=np.asarray(Image.fromarray(rgba[...,3]).resize((nw,nh),Image.BILINEAR))
    return np.dstack([rgb,np.where(al>=128,255,0).astype(np.uint8)])
_cache={}
def strip(cfg,name):
    if name in _cache: return _cache[name]
    f,R,C,key,mult=cfg['strips'][name]
    fr=mvlib.extract(f,R,C,key)
    H=fr[0]['H'] if fr[0] else 720
    s=TARGET/(0.83*H/R)*mult
    out=[]
    for x in fr:
        if x is None: out.append(None); continue
        si=s*cfg.get('fscale',{}).get((name,len(out)),1.0)
        img=rescale(x['img'],si)
        lift=(x['base']-x['bottom'])*si
        out.append(dict(img=img,lift=lift,s=si))
    _cache[name]=out; return out
def fxstrip(f,R,C,thr=55):
    if ('fx',f) in _cache: return _cache[('fx',f)]
    a=np.asarray(Image.open(f'{GEN}/{f}.jpg').convert('RGB')); H,W=a.shape[:2]
    m=a.max(2)>thr; m=ndi.binary_opening(m,iterations=1)
    lab,n=ndi.label(m)
    if n:
        sz=ndi.sum(m,lab,range(1,n+1)); m=np.isin(lab,[i+1 for i,v in enumerate(sz) if v>=6])
    out=[]
    ch,cw=H/R,W/C
    for r in range(R):
        for c in range(C):
            y0,y1,x0,x1=int(r*ch)+3,int((r+1)*ch)-3,int(c*cw)+3,int((c+1)*cw)-3
            out.append(np.dstack([a[y0:y1,x0:x1],(m[y0:y1,x0:x1]*255).astype(np.uint8)]))
    _cache[('fx',f)]=out; return out
def paste(canvas,img,x,y):
    h,w=img.shape[:2]; H,W=canvas.shape[:2]
    x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return 0
    sub=img[y0-y:y1-y,x0-x:x1-x]; al=sub[...,3]>0
    canvas[y0:y1,x0:x1][al]=sub[al]
    return int((~np.zeros_like(al)).sum()-0)
def place_body(img):
    fy=mvlib.feet_y(img); tx=mvlib.torso_x(img)
    return int(round(FAX-tx)), int(round(FAY-fy))
def render(cid,cfg,anim):
    A=cfg['anims'][anim]; frames=[]
    for i,(sn,k) in enumerate(A['src']):
        fr=strip(cfg,sn)[k]
        body=np.zeros((FH,FW,4),np.uint8); back=body.copy(); front=body.copy()
        x,y=place_body(fr['img']); paste(body,fr['img'],x+A.get('nudge',{}).get(i,[0,0])[0],y+A.get('nudge',{}).get(i,[0,0])[1])
        for fx in A.get('fx',[]):
            j=fx['map'].get(i)
            if j is None: continue
            if fx['strip']=='PROP':
                im=cfg['prop']
            else:
                im=fxstrip(*fx['strip'])[j]
                im=rescale(im,fx['scale'])
            h,w=im.shape[:2]; ax,ay=fx['anchor']
            px,py=FAX+fx['at'][0]-int(ax*w), FAY+fx['at'][1]-int(ay*h)
            paste(back if fx['layer']=='back' else front,im,px,py)
        # overflow: body pixels outside the body cell inner margin move to fx-front
        inner=np.zeros((FH,FW),bool); inner[OY+2:OY+BH-2,OX+2:OX+BW-2]=True
        ov=(body[...,3]>0)&~inner
        nov=int(ov.sum())
        if nov:
            front[ov&(front[...,3]==0)]=body[ov&(front[...,3]==0)]; body[ov]=0
        bcell=body[OY:OY+BH,OX:OX+BW]
        bcell=clean_alpha(snap(bcell,cid))
        frames.append(dict(body=bcell,back=clean_alpha(back),front=clean_alpha(front),overflow=nov,lift=fr['lift']))
    return frames
def save_row(arrs,path,cols=None):
    n=len(arrs); cols=cols or min(n,12); rows=math.ceil(n/cols); h,w=arrs[0].shape[:2]
    sh=np.zeros((h*rows,w*cols,4),np.uint8)
    for i,a in enumerate(arrs): sh[(i//cols)*h:(i//cols+1)*h,(i%cols)*w:(i%cols+1)*w]=a
    Image.fromarray(sh).save(path,optimize=True); return cols
BG=(26,24,38)
def compose(f,off):
    c=np.zeros((FH,FW,4),np.uint8)
    for lay in (f['back'],):
        al=lay[...,3]>0; c[al]=lay[al]
    b=np.zeros((FH,FW,4),np.uint8); b[OY:OY+BH,OX:OX+BW]=f['body']; al=b[...,3]>0; c[al]=b[al]
    al=f['front'][...,3]>0; c[al]=f['front'][al]
    dx,dy=off
    if dx or dy: c=np.roll(np.roll(c,int(dy),0),int(dx),1)
    return c
def flat(c,box=None):
    im=Image.new('RGB',(FW,FH),BG); d=ImageDraw.Draw(im); d.line([(0,FAY),(FW,FAY)],fill=(60,56,80),width=2)
    im.paste(Image.fromarray(c),(0,0),Image.fromarray(c[...,3]))
    return im.crop(box) if box else im
def build(cid,cfg):
    out=f'{REPO}/art/character-designs/movesets/{cid}'
    os.makedirs(out+'/sheets',exist_ok=True); os.makedirs(out+'/gifs',exist_ok=True)
    man=dict(id=cid,name=cfg['name'],spec='movesets/SPEC.md v2',element=cfg['element'],role=cfg['role'],
        body_cell=dict(w=BW,h=BH),body_anchor=[AX,AY],fx_cell=dict(w=FW,h=FH),fx_anchor=[FAX,FAY],
        cutin_cell=dict(w=1024,h=576),cutin_anchor=[512,220],facing='right',
        stagehand=cfg['stagehand'],sheets={})
    qa={}; allc={}
    for anim,A in cfg['anims'].items():
        fr=render(cid,cfg,anim); n=len(fr)
        offs=[list(A.get('offsets',{}).get(i,[0,0])) for i in range(n)]
        cols=save_row([f['body'] for f in fr],f'{out}/sheets/{anim}.png')
        ent=dict(label=A['label'],kit_move=A['kit'],body=f'sheets/{anim}.png')
        for lay,key in (('back','fx_back'),('front','fx_front')):
            if any(f[lay][...,3].any() for f in fr):
                save_row([f[lay] for f in fr],f'{out}/sheets/{anim}.fx-{lay}.png'); ent[key]=f'sheets/{anim}.fx-{lay}.png'
        ent.update(frames=n,columns=cols,fps=A['fps'],loop=A['loop'])
        if A.get('loop_from') is not None: ent['loop_from']=A['loop_from']
        if A.get('holds'): ent['holds']={str(k):v for k,v in A['holds'].items()}
        ent['hit_frames']=A.get('hit',[]); ent['gif']=f'gifs/{anim}.gif'
        if A.get('moves_ref'): ent['moves_ref']=A['moves_ref']
        if any(o!=[0,0] for o in offs): ent['offsets']=offs
        if A.get('fx_cues'): ent['fx_cues']=A['fx_cues']
        if A.get('sfx_cues'): ent['sfx_cues']=A['sfx_cues']
        if A.get('hold_last'): ent['hold_last']=True
        if A.get('notes'): ent['notes']=A['notes']
        man['sheets'][anim]=ent
        comp=[compose(f,o) for f,o in zip(fr,offs)]
        al=np.any(np.stack([c[...,3]>0 for c in comp]),0); ys,xs=np.nonzero(al)
        box=(max(0,xs.min()-16),max(0,ys.min()-16),min(FW,xs.max()+17),min(FH,max(ys.max(),FAY)+20))
        ims=[flat(c,box) for c in comp]
        ims=[im.resize((im.width//2,im.height//2),Image.NEAREST) for im in ims]
        durs=[int(1000/A['fps']*(1+A.get('holds',{}).get(i,0))) for i in range(n)]
        if A.get('hold_last'): durs[-1]=max(durs[-1],900)
        if not A['loop']: durs[-1]=max(durs[-1],600)
        ims[0].save(f'{out}/gifs/{anim}.gif',save_all=True,append_images=ims[1:],duration=durs,loop=0,disposal=2,optimize=False)
        allc[anim]=comp
        # QA
        tx=[mvlib.torso_x(f['body']) for f in fr]; fy=[mvlib.feet_y(f['body']) for f in fr]
        edge=sum(int(f['body'][[0,1,-1,-2]].any() or f['body'][:,[0,1,-1,-2]].any()) for f in fr)
        qa[anim]=dict(frames=n,feet=sorted(set(fy)),torso_dx_max=round(max(abs(a-b) for a,b in zip(tx,tx[1:])) if n>1 else 0,1),overflow_px=[f['overflow'] for f in fr if f['overflow']],edge_frames=edge,lift=[round(f['lift']) for f in fr])
    # cut-in
    ci=cfg.get('cutin')
    if ci:
        a=np.asarray(Image.open(f'{GEN}/{ci[0]}.jpg').convert('RGB')); m=keymask(a,ci[1]); m=ndi.binary_opening(m,iterations=1)
        lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); m=np.isin(lab,[i+1 for i,v in enumerate(sz) if v>=200])
        rgba=np.dstack([despill(a,ci[1]),(m*255).astype(np.uint8)]); ys,xs=np.nonzero(m); rgba=rgba[ys.min():ys.max()+1,xs.min():xs.max()+1]
        cuts=[]
        for z in (0.90,0.94,0.97,0.99,1.0,1.0):
            s=576*1.02/rgba.shape[0]*z; im=rescale(rgba,s); h,w=im.shape[:2]
            c=np.zeros((576,1024,4),np.uint8); paste(c,im,512-w//2+ci[2],576-h+int((1-z)*40)); cuts.append(clean_alpha(snap(c,cid)))
        save_row(cuts,f'{out}/sheets/ult-cutin.png')
        ims=[]
        for c in cuts:
            im=Image.new('RGB',(1024,576),BG); im.paste(Image.fromarray(c),(0,0),Image.fromarray(c[...,3])); ims.append(im.resize((512,288),Image.NEAREST))
        ims[0].save(f'{out}/gifs/ult-cutin.gif',save_all=True,append_images=ims[1:],duration=[83]*5+[700],loop=0)
        man['sheets']['ult-cutin']=dict(label=cfg['anims']['ult']['label']+' cut-in',kit_move='ult',body='sheets/ult-cutin.png',frames=6,columns=6,fps=12,loop=False,hold_last=True,hit_frames=[],gif='gifs/ult-cutin.gif',notes='Plays in the ult cut-in band before ult. Cell 1024x576, eye line about [512,220]. Push-in made in code from one drawn bust.')
        allc['ult-cutin']=ims
    # game export (SPEC v4 section 8): 8x8 cells of 512x384, feet (210,346), one fit scale with 5% margin
    CW,CH,gx,gy,mx,my=512,384,210,346,26,19
    ORDER=['idle','walk','atk','cast','cast2','ult','hurt','ko']
    cells={}
    for row in ORDER:
        if row not in cfg['game']: continue
        anim,picks=cfg['game'][row]
        bodies=Image.open(f'{out}/sheets/{anim}.png'); cols=man['sheets'][anim]['columns']
        cells[row]=[np.asarray(bodies.crop(((k%cols)*BW,(k//cols)*BH,(k%cols+1)*BW,(k//cols+1)*BH)).convert('RGBA')) for k in picks]
    sc=10.0
    for row in cells:
        for c in cells[row]:
            ys,xs=np.nonzero(c[...,3]>0)
            l,r_,t,bt=AX-xs.min(),xs.max()+1-AX,AY-ys.min(),ys.max()+1-AY
            sc=min(sc,(gx-mx)/max(l,1),(CW-mx-gx)/max(r_,1),(gy-my)/max(t,1))
            if bt>0: sc=min(sc,(CH-my-gy)/bt)
    sc=round(sc*0.995,4)
    gs=np.zeros((CH*8,CW*8,4),np.uint8); G=dict(file='game-sheet.png',cell=dict(w=CW,h=CH),anchor=[gx,gy],scale=sc,rows={})
    for r,row in enumerate(ORDER):
        if row not in cells: continue
        G['rows'][row]=dict(sheet=cfg['game'][row][0],frames=cfg['game'][row][1])
        for cc,c in enumerate(cells[row]):
            im=rescale(c,sc); tile=np.zeros((CH,CW,4),np.uint8); paste(tile,im,gx-int(round(AX*sc)),gy-int(round(AY*sc)))
            gs[r*CH:(r+1)*CH,cc*CW:(cc+1)*CW]=clean_alpha(tile)
    Image.fromarray(gs).save(f'{out}/game-sheet.png',optimize=True)
    man['game_export']=G
    json.dump(man,open(f'{out}/manifest.json','w'),indent=1,ensure_ascii=False)
    # contact sheet
    TW,TH=270,168; label_w=190; rows=[]
    for anim,comp in allc.items():
        for k in range(0,len(comp),12): rows.append((anim if k==0 else '',comp[k:k+12]))
    cs=Image.new('RGB',(label_w+12*TW,len(rows)*TH+40),(16,15,24)); d=ImageDraw.Draw(cs)
    d.text((10,10),f"{cfg['name']} ({cid}) moveset pilot - SPEC v2 - body cell 768x512 feet (320,488)",fill=(240,230,200))
    for ri,(anim,comp) in enumerate(rows):
        y=40+ri*TH
        if anim:
            e=man['sheets'][anim]; d.text((8,y+8),anim,fill=(255,220,160)); d.text((8,y+24),e['label'][:26],fill=(200,200,210)); d.text((8,y+40),f"{e['frames']}f {e['fps']}fps"+(' loop' if e['loop'] else ''),fill=(160,160,180))
            if e.get('hit_frames'): d.text((8,y+56),'hit '+','.join(map(str,e['hit_frames'])),fill=(255,140,120))
        for i,c in enumerate(comp):
            if isinstance(c,Image.Image): im=c.copy()
            else: im=flat(c,(96,160,1184,768))
            im.thumbnail((TW-4,TH-4)); cs.paste(im,(label_w+i*TW+2,y+2))
    cs.save(f'{out}/contact.png',optimize=True)
    return man,qa

def load_prop(f,key,height):
    a=np.asarray(Image.open(f'{GEN}/{f}.jpg').convert('RGB')); m=keymask(a,key); m=ndi.binary_opening(m,iterations=1)
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); keep=[i+1 for i,v in enumerate(sz) if v>=max(sz)*0.02]; m=np.isin(lab,keep)
    ys,xs=np.nonzero(m); rgba=np.dstack([despill(a,key),(m*255).astype(np.uint8)])[ys.min():ys.max()+1,xs.min():xs.max()+1]
    return rescale(rgba,height/rgba.shape[0])
