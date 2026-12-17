"""Pack the pixel effects for the game. Source: the Veilforge-Attacks repo (Grok, Forge FX).
Run: python tools/effects/effects.py [path to a Veilforge-Attacks copy]
With a path, it first refreshes art/effects/. Writes dist/art/x.js (shared effects) and x-<id>.js (one fighter's own).
A signature effect belongs to one fighter. The link comes from character_id in the effect's own notes."""
import os,sys,json,glob,io,base64,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/../../';A=H+'art/effects/';O=H+'dist/art/'
if len(sys.argv)>1:
  R=sys.argv[1];N={}
  for m in sorted([m for m in glob.glob(R+'/*/*/meta.json')]+glob.glob(R+'/signature/*/*/meta.json')):
    j=json.load(open(m,encoding='utf-8'));own=(j.get('character_id') or '').split('-')[0]
    if 'signature' in m.replace('\\','/').split('/') and not own:sys.exit('no owner: '+m)
    shutil.copy(os.path.join(os.path.dirname(m),j['sheet_1x']),A+j['id']+'.png');pack={'gacha':'gacha','stage':'air','particles':'air'}.get(j['category'],'') if j['id'] not in('boss-aura-rift','stage-entry-rift','enemy-dissolve-ash') else '';s=j['sync'];a=j['anchor']
    N[j['id']]=dict(own=own,pack=own or pack,name=j['skill_name'],chant=j.get('chant'),n=j['frames'],fps=j['fps'],w=j['cell']['w'],h=j['cell']['h'],ax=a['x'],ay=a['y'],at=a['type'],peak=s.get('peak',s.get('pulse',0)),hits=s.get('hits',[]),loop=j['loop'])
  json.dump(N,open(A+'effects.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
N=json.load(open(A+'effects.json',encoding='utf-8'));out={}
for k,j in N.items():
  im=Image.open(A+k+'.png').convert('RGBA');w,h=im.width//j['n'],im.height;c=max(1,min(j['n'],2048//w));r=-(-j['n']//c);g=Image.new('RGBA',(c*w,r*h))
  for i in range(j['n']):g.paste(im.crop((i*w,0,i*w+w,h)),(i%c*w,i//c*h))
  b=io.BytesIO();g.save(b,'WEBP',lossless=True,quality=90,method=6);out.setdefault(j['pack'],{})[k]=dict(j,cols=c,rows=r,src='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())
sig={k:v for o,d in out.items() if o not in('','air','gacha') for k,v in d.items()}
for f,d in(('x',out['']),('x-air',out['air']),('x-sig',sig)):open(O+f+'.js','w',encoding='utf-8').write('ART.x='+json.dumps(d,ensure_ascii=False))
# the rules only need to know who owns what, and the words
open(H+'src/core/effects.js','w',encoding='utf-8').write('// Written by tools/effects/effects.py. Which signature effect belongs to whom, and what they say. Do not edit by hand\nexport const SIGNATURE='+json.dumps({o:list(d) for o,d in out.items() if o not in('','gacha','air')},ensure_ascii=False)+';\nexport const CHANT='+json.dumps({o:next(N[k]['chant'] for k in sorted(d,key=lambda k:'charge' in k)) for o,d in out.items() if o not in('','gacha','air')},ensure_ascii=False)+';\n')
print({o or 'shared':len(d) for o,d in out.items()})
