"""Pack the pixel effects for the game. Source: the Veilforge-Attacks repo (Grok, Forge FX).
Run: python tools/effects/effects.py [path to a Veilforge-Attacks copy]
With a path, it first refreshes art/effects/. Writes dist/art/x.js (shared), x-wp.js (one for each kind of weapon), x-air.js (weather)
and x-<id>.js, one small file for each fighter: basic attack, skill, ultimate and charge-up.
A signature effect belongs to one fighter. The link comes from character_id in the effect's own notes, the role from kit_role."""
import os,sys,json,glob,io,re,base64,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/../../';A=H+'art/effects/';O=H+'dist/art/'
IDS=set(re.findall(r"u\('(\w+)'",open(H+'src/core/data.js',encoding='utf-8').read()))
if len(sys.argv)>1:
  R=sys.argv[1];OLD=json.load(open(A+'effects.json',encoding='utf-8'));N={}
  for m in sorted(glob.glob(R+'/*/*/meta.json')+glob.glob(R+'/signature/*/*/meta.json')):
    j=json.load(open(m,encoding='utf-8'));top=os.path.relpath(m,R).replace('\\','/').split('/')[0];own=(j.get('character_id') or '').split('-')[0] if top=='signature' else '';k=j['id']
    if top=='signature' and own not in IDS:print('not in the game yet:',k);continue
    if top not in('signature','weapons') and k not in OLD and k not in('armour-break','screen-cut'):continue
    role=''
    if own:role={'basic-attack':'b','skill':'s','ultimate':'u','charge-up':'c'}.get(j.get('kit_role')) or ('b' if 'basic-attack' in k else 's' if k in('chain-pin',) else 'u')
    shutil.copy(os.path.join(os.path.dirname(m),j['sheet_1x']),A+k+'.png');pack={'gacha':'gacha','stage':'air','particles':'air'}.get(j['category'],'') if k not in('boss-aura-rift','stage-entry-rift','enemy-dissolve-ash') else '';s=j['sync'];a=j['anchor']
    if top=='weapons':pack='wp'
    N[k]=dict(own=own,role=role,pack=own or pack,name=j['skill_name'],chant=j.get('chant'),n=j['frames'],fps=j['fps'],w=j['cell']['w'],h=j['cell']['h'],ax=a['x'],ay=a['y'],at={'sprite-overlay':'body'}.get(a['type'],a['type']),peak=s.get('peak',s.get('pulse',0)),hits=s.get('hits',[]),loop=j['loop'])
    # effects drawn for a whole line of enemies play once, in the middle of it
    if own and role=='u' and j['cell']['w']>=350:N[k]['field']=1
  json.dump(N,open(A+'effects.json','w',encoding='utf-8'),indent=1,ensure_ascii=False)
  for f in os.listdir(A):
    if f.endswith('.png') and f[:-4] not in N:os.remove(A+f)
N=json.load(open(A+'effects.json',encoding='utf-8'));out={}
for k,j in N.items():
  im=Image.open(A+k+'.png').convert('RGBA');w,h=im.width//j['n'],im.height;c=max(1,min(j['n'],2048//w));r=-(-j['n']//c);g=Image.new('RGBA',(c*w,r*h))
  for i in range(j['n']):g.paste(im.crop((i*w,0,i*w+w,h)),(i%c*w,i//c*h))
  b=io.BytesIO();g.save(b,'WEBP',lossless=True,quality=90,method=6);out.setdefault(j['pack'],{})[k]=dict(j,cols=c,rows=r,src='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())
for f in glob.glob(O+'x-*.js'):os.remove(f)
for o,d in out.items():
  if o!='gacha':open(O+('x-'+o if o else 'x')+'.js','w',encoding='utf-8').write('ART.x='+json.dumps(d,ensure_ascii=False))
# the rules only need to know who owns what, and the words
own={o:{j['role']:k for k,j in d.items()} for o,d in out.items() if o not in('','gacha','air','wp')}
old=dict(re.findall(r'"(\w+)": ("(?:[^"\\\\]|\\\\.)*")',open(H+'src/core/effects.js',encoding='utf-8').read().split('CHANT=')[1]))
say={o:N[d['u']]['chant'] or (N[d['s']]['chant'] if 's' in d else None) or (json.loads(old[o]) if o in old else None) for o,d in own.items()}
open(H+'src/core/effects.js','w',encoding='utf-8').write('// Written by tools/effects/effects.py. Which effects belong to whom (b basic attack, s skill, u ultimate, c charge-up), and what they say. Do not edit by hand\nexport const KITFX='+json.dumps(own,ensure_ascii=False)+';\nexport const SIGNATURE=Object.fromEntries(Object.entries(KITFX).map(([k,v])=>[k,[v.u,v.c].filter(Boolean)]));\nexport const CHANT='+json.dumps({k:v for k,v in say.items() if v},ensure_ascii=False)+';\n')
print({o or 'shared':len(d) for o,d in out.items()})
