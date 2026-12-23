# Reads Saga's chapters (docs/story/chapters/cNN.md in the repo) and writes src/core/book.js.
#   python3 tools/story/import.py <folder with the chapters>
# Run it again whenever Saga changes a chapter. Never edit book.js by hand. Fights are not here: they are in FIGHTS in src/core/story.js.
# A line is [who, words], with 1 after it for a thought and 2 for words without a voice. e is the army named in a plain '[BATTLE: Rimeguard soldiers]'. who can be 'vorr:Raigo', a fighter under another name. who is a fighter id, a name, '' for narration, '@' for a change of place, '#' for a window of the Veil, '~' for words without a voice
import re,sys,json,os,collections
D=sys.argv[1] if len(sys.argv)>1 else '../docs/story/chapters'
IDS={'NYXARA':'nyxara','KOHAKU':'lunette','TOMA':'toma','KAIRI':'brine','HOMURA':'kael','AKARI':'wynn','SERAPHINE':'seraphine','KAIEN':'dren','GARAN':'halden','FUYUKA':'ylva','SEIRAN':'ivyne','VORR':'vorr','AOI':'aoi','TSUBAME':'pell','KUROHA':'sable','JIN':'jin','MIZUKI':'mira','SHIDEN':'rook','TETSU':'puck','HINATA':'hinata','SUZUME':'suzume','SHIZUKU':'shizuku','EMIRI':'emiri','SHIRASE':'shirase','MAO':'mao','KOTONE':'kotone','YORU':'yoru','HIMARI':'himari','HOTARU':'hotaru','RENKA':'renka','MIO':'mio','BENIKO':'beniko','SORA':'sora'}
NAMES={'HEADMASTER':'Headmaster Gensai','REGENT':'Winter Regent','MUM':'Mum','RAIGO':'vorr:Raigo','SOVEREIGN':'Ashen Sovereign','LORD':'Lord Shirobara'}
# the first rule that matches the description of a background wins
PLACE=[('office',r'qa office'),('moonlake',r'moon in the lake|lake, dawn'),('snow',r'rime|shirofuyu|white road|snow|frozen|\bice\b|homeward gate|frost'),('moonwell',r'moonwell|inside the shrine'),('hollow',r'hollow moon|loom|^black|void'),('storm',r'unnamed gate|the gate, in the rain|stormgate|raik|shrine platform|battlement|amagasa|\brain\b'),('forest',r'thornwild|grove|forest|\btree|gate of roots|statue|clearing|leaves'),('tower',r'cathedral|library|bell tower|study|top of the tower|vault'),('ashen',r'ashen throne|throne hall|cinderhold|ash plain|inner stair|behind the throne|inside the walls|black tower|\bash\b(?! academy)'),('forge',r'undercroft|cellar|forge|workshop|tetsu'),('market',r'lantern market|market'),('festival',r'festival|the stage|lantern council|lantern bridge|main canal|the bridge'),('dock',r'dock|lake|deck|ship|cabin|\bsea\b|reach|sunk|seawall'),('city',r'tokyo|office|rooftop|street|alley|canal'),('hall',r'appraisal hall'),('academy',r'academy|courtyard|hall|infirmary|east wall'),('road',r'road|campfire|camp\b|hill|plain')]
def place(t):
  t=t.lower()[4:].strip(' ]');f=re.split(r'\.\s',t)[0]
  k=next((k for x in(f,t) for k,r in PLACE if re.search(r,x)),None)
  # these two have a painting for the night too
  return k+'n' if k in('academy','dock') and re.search(r'night|dead of|small hours|pre-dawn',t) and not re.search(r'nightfall is|day, night',t) else k
def clean(t):
  t=re.sub(r'^C\d\d_\w+ [—–-] ','',t.replace('*','').replace('`','').replace("'",'’').replace('--','–'))
  t=re.sub(r'(^|[\s(—])"',r'\1“',t).replace('"','”')
  return re.sub(r'\s+',' ',t).strip()
JARGON=re.compile(r'vfx|sfx|overlay|cut-?in|sprite|chibi|camera|frame|\bui\b|\bcue|\bpan\b|zoom|insert|veil window|particle|slow-mo|split.?screen|montage|text|caption|letterbox|title card|same as|effect|beat|silhouette|shot|parallax|anime|screen|animation|fade|cinematic|\bult\b|placeholder|glitch|reveal|close-up|\bcg\b|\(|\[|:|;|→',re.I)
# how a line is said, from the brackets after the name: shown small beside the name. Notes for the stage are left out
def how(m):
  p=[x.strip() for x in re.split(r'[()]',m)if x.strip()];p=[re.sub(r'(^|, *)(inner|off|cameo|silent|grey|unvoiced)(?=,|$)','',x).strip(' ,;') for x in p]
  t=clean(', '.join(x for x in p if x and not JARGON.search(x)));return t[0].lower()+t[1:] if 2<len(t)<44 and not re.match(r'(?:[A-Z]+|I)\b',t) else t if 2<len(t)<44 else ''
def split(t,n=175):
  if len(t)<=n:return[t]
  out=[];cur=''
  for s in re.findall(r'.+?(?:[.!?…]+[”"’]?(?=\s|$)|$)\s*',t):
    if cur and len(cur)+len(s)>n:out.append(cur.strip());cur=''
    cur+=s
  if cur.strip():out.append(cur.strip())
  r=[]
  for o in out:
    while len(o)>n+45:
      k=max(o.rfind(', ',60,n),o.rfind(' – ',60,n),o.rfind('; ',60,n));k=k+1 if k>0 else o.rfind(' ',0,n);r.append(o[:k].strip());o=o[k:].strip()
    r.append(o)
  return r
def who(w):
  w=w.strip()
  if w in('{binder}','{binderFull}'):return'binder'
  if w in IDS:return IDS[w]
  if w in NAMES:return NAMES[w]
  return ' '.join(x if x in('and',) else x.capitalize() for x in w.split()).replace('Ōhiru','Ōhiru')
def window(b):
  L=[]
  for l in b:
    l=re.sub(r'[╔╗╚╝═║│┌┐└┘─]+',' ',l).replace("'",'’').strip()
    if l:L.append(re.sub(r'\s{2,}','  ',l))
  return'\n'.join(L)
skipped=collections.Counter();book=[]
for n in range(1,11):
  s=open(os.path.join(D,f'c{n:02d}.md'),encoding='utf8').read();y=s.split('~~~yaml',1)[1].split('~~~',1)[0]
  g=lambda k:clean(re.search(rf'^{k}: *"(.*)"',y,re.M)[1])
  ch={'n':n,'t':g('title'),'p':g('region'),'s':g('summary'),'l':[]}
  for part in re.split(r'^### (?=\d+-\d+ )',s,flags=re.M)[1:]:
    part=re.split(r'^## ',part,flags=re.M)[0];head,body=part.split('\n',1);m=re.match(r'(\d+)-(\d+) · (.+)',head);L=ch['l'];assert int(m[1])==n and int(m[2])==len(L)+1,head
    lv={'t':clean(re.sub(r'\s*\(.*\)$','',m[3])),'a':[],'b':[]};side='a';win=None;cs=None;hold=False
    cond=None
    def add(*x):
      x=list(x)
      if cond:x=x+[0,''][len(x)-2:]+[cond]
      lv[side].append(x)
    for raw in body.split('\n'):
      l=raw.strip()
      if l.startswith('~~~'):
        if win is None:win=[]
        else:
          w=window(win);win=None
          if w:add('#',w)
        continue
      if win is not None:win.append(raw);continue
      if not l and not hold:cs=None
      # the Forty Bells: the story counts them for ten chapters, so the player has to hear them. ('*','bell') rings with the next line, 'felt' only glows
      m=re.match(r'\[SFX: *([^\]]*)',l)
      if m and re.search(r'\ba (?:single |second )?bell\b(?!-)',m[1].replace('*','')) and not re.search('tower|echo',m[1]):add('*','felt' if '(silent)' in m[1] else 'bell')
      l=re.sub(r'^\[(?:CHAR|SFX|VFX)[^\]]*\] *(?=\*\*)','',l)
      if l=='---' or l.startswith('[BG:') or l[:1]=='>' and not(hold and re.match(r'> *\*',l)):cs=None;hold=False
      if not l or l=='---' or l.startswith('**Chronicle body') or re.match(r'\*\*[^*]+:\*\*',l):continue
      if l.startswith('[BATTLE:'):
        if side=='a':side='b'
        m=re.match(r'\[BATTLE: *(Ashen|Rimeguard|Thornwild|Onikage|Voidsworn)[^\]]* soldiers',l)
        if m:lv['e']=dict(Ashen='ash',Rimeguard='rime',Thornwild='thorn',Onikage='oni',Voidsworn='void')[m[1]]
        continue
      if l.startswith('[BG:'):
        k=place(l)
        if k:add('@',k)
        else:skipped['BG? '+l[:70]]+=1
        continue
      # somebody walks on while the narration talks about them: [SHOW: KAIRI]. A question with two answers: [CHOICE: key | first | second], then [IF key=0] ... [IF key=1] ... [END]
      m=re.match(r'\[SHOW: *([A-Z]+)\]',l)
      if m:add('+',IDS[m[1]]);continue
      m=re.match(r'\[CHOICE: *(c\d+\w*) *\| *(.+?) *\| *(.+?) *\]$',l)
      if m:add('?',m[1],[clean(m[2]),clean(m[3])]);cs=None;continue
      m=re.match(r'\[IF (c\d+\w*)=([01])\]$',l)
      if m:cond=m[1]+'='+m[2];cs=None;continue
      if l=='[END]':cond=None;cs=None;continue
      m=re.match(r'\[TEXT[^\]:]*: *(.*?)\]$',l)
      if m:add('~',clean(m[1]));continue
      if re.match(r'\[(VFX|CG)',l):
        t=clean(re.sub(r'^\[(VFX|CG)[^:]*: *|\]$','',l))
        if 24<len(t)<190 and not JARGON.search(t):
          t=t[0].upper()+t[1:] if t[0]!='{' else t
          for x in split(t):add('',x)
        else:skipped['direction']+=1
        continue
      if l[0]=='[':continue
      if l[0]=='>':
        t=clean(l.lstrip('> '))
        for x in split(t):
          if x:add(cs if hold and cs else '',x)
        continue
      # a speaker with nothing after the colon is about to say a chant, one line at a time
      m=re.match(r'\*\*([^*]+)\*\*\s*(\([^)]*\))?[^:]*:$',l)
      if m:cs=who(m[1]);hold=True;continue
      m=re.match(r'\*\*([^*]+)\*\*\s*(\([^)]*\))?\s*(\([^)]*\))?\s*:\s*(.+)$',l)
      if m:
        cs=who(m[1]);hold=False
        mood=(m[2]or'')+(m[3]or'');raw=m[4].strip();t=clean(raw);t=re.sub(r'\s*\([^A-Z)][^)]*\)(?=[\s.,—–]|$)','',t).strip() or t
        inner='inner'in mood or re.fullmatch(r'\*[^*].*\*',raw) is not None
        h=how(mood)
        for i,x in enumerate(split(t)):
          q=2 if 'silent' in mood else 1 if inner else 0;add(*((who(m[1]),x,q,h) if h and not i else (who(m[1]),x,q) if q else (who(m[1]),x)))
        continue
      if re.match(r'[A-Za-z“"*{]',l):
        for x in split(re.sub(r'\s*\([^)]*\)','',clean(l)).strip()):add(cs or '',x)
      else:skipped['?? '+l[:60]]+=1
    # a fight that starts at once still needs a lead-in: the first two sentences of the summary above the part
    # every part opens by saying where we are and what is going on, unless the script already does
    sp=[x for x in lv['a'] if x[0]!='@']
    if not sp or sp[0][0]!='':
      c=re.search(r'\*\*Chronicle body:\*\* *(.+)',body)
      if c:
        # only the opening sentences: the rest of the paragraph gives the scene away
        two=[['',x] for t in re.findall(r'.+?[.!?…][”"]?(?=\s|$)',clean(c[1]))[:2] for x in split(t.strip())];k=next((i for i,x in enumerate(lv['a']) if x[0]!='@'),len(lv['a']));lv['a'][k:k]=two
    for k in'ab':
      o=[]
      for x in lv[k]:
        if x[0]=='@' and o and o[-1][0]=='@':o.pop()
        o.append(x)
      lv[k]=o
    if not lv['b']:del lv['b']
    L.append(lv)
  assert len(ch['l'])==15,(n,len(ch['l']));book.append(ch)
here=os.path.dirname(os.path.abspath(__file__));out=os.path.join(here,'../../src/core/book.js')
open(out,'w',encoding='utf8').write('// Made by tools/story/import.py from docs/story/chapters. Do not edit: change the chapters and run the tool again\nexport const BOOK='+json.dumps(book,ensure_ascii=False,separators=(',',':')).replace('`','’').replace('${','$ {')+';\n')
print(os.path.getsize(out),'bytes',sum(len(l['a'])+len(l.get('b',[])) for c in book for l in c['l']),'lines')
if'-v'in sys.argv:
  for k,v in skipped.most_common(60):print(v,k)
