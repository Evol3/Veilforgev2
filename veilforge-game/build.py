"""Join the modules into dist/index.html (code) and dist/art.js (pictures)."""
import re,base64,json,os,sys
sys.path.insert(0,'tools');sys.dont_write_bytecode=True;import frames,packed;packed.run()
R=lambda f:open('src/'+f,encoding='utf-8').read()
core='\n'.join(re.sub(r'^export ','',re.sub(r'^import .*?;\s*(?=import|$|//|\n)','',re.sub(r"^import [^;]*;",'',R('core/'+f+'.js'),flags=re.M),flags=re.M),flags=re.M) for f in['tuning','faces','extra','data','kits','gacha','weapons','synergy','seams','turns','mind','asks','clips','events','effects','book','words','story','bios','life','trail','meets','bondtalk','bond','fair','board','run','news','tower','music','gear','marks','shop','habits','flow','cards','profile','save','battle'])
assert 'import ' not in core.replace('important ',''),'import left in bundle'
view='\n'.join(R('view/'+f+'.js') for f in['gl','v','particles','art','fx','audio','sound','score','scenery','places','veil','gate','cardin','cinema','films','packed','sprite','effects','voiced','voice','pictured','weather','living','deep','drake','ult','sigcards','joint','clip','fight','will','frame','hub','office','profile','shop','gear','party','hall','cards','vn','trail','bond','bio','fair','run','arms','banner','title','app'])
# the fonts travel inside the page, so they look the same everywhere. Barlow, SIL Open Font License, art/fonts/OFL.txt
FONTS=''.join(f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:{st};font-display:block;src:url(data:font/woff;base64,{base64.b64encode(open('art/fonts/'+f+'.woff','rb').read()).decode()}) format('woff')}}" for fam,w,st,f in[('Barlow Condensed','100 900','normal','BarlowCondensed-ExtraBold'),('Barlow Condensed','100 900','italic','BarlowCondensed-ExtraBoldItalic'),('Barlow','100 500','normal','Barlow-Medium'),('Barlow','600','normal','Barlow-SemiBold'),('Barlow','700 900','normal','Barlow-Bold')])
head='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Veilforge</title>
<meta name="claude:search" content="Veilforge is a sideways anime gacha game and squad battler. A young message-runner walks through a moonlit hub to each part of the game. Players read a ten-chapter visual novel, strike a glowing veil to summon fighters, pull and raise weapons, build squads with synergies, and win turn-based battles by tapping timing rings and charging full-screen ultimates. Dark violet scenes with painted characters.">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#05040b"></head><body data-m="" data-flow="Idle">
'''
open('dist/index.html','w',encoding='utf-8').write(head+R('view/page.html').replace('<style>','<style>'+FONTS,1).replace('</style>',frames.css()+R('view/skin.css')+'</style>',1)+'<script src="art.js"></script>\n<script>\n{\n'+core+'\n'+view+'\n}\n</script></body></html>')
# the card portraits travel eight to a file, in the order of UNITS
hold=re.search(r"HOLD='([^']*)'",R('core/data.js')).group(1).split()
ids=[k for k in re.findall(r"u\('(\w+)','[^']+','[^']+','(?:R|SR|SSR|UR|LR)'",R('core/data.js')) if k not in hold]
rest=[f[2:-3] for f in sorted(os.listdir('art/cards')) if f[2:-3] not in ids]
for name,l in[(f'g{i//8}',ids[i:i+8]) for i in range(0,len(ids),8)]+[('npc',rest)]:
  t=''.join(open(f'art/cards/t-{k}.js',encoding='utf-8').read().rstrip(';\n')+';' for k in l if os.path.exists(f'art/cards/t-{k}.js'));f=f'dist/art/t-{name}.js'
  if not os.path.exists(f) or open(f,encoding='utf-8').read()!=t:open(f,'w',encoding='utf-8').write(t)
print('built',os.path.getsize('dist/index.html'),'bytes')
