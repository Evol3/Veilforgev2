"""Lays the game's sounds under a film made by e2e/soundfilm.mjs, the way the game would play them, first with one set of sounds and then with the other.
Run: python tools/sounds/score.py <film folder> <old folder with sfx-1.js to sfx-8.js, or - for the new set only, with NAMES as captions> <new folder> <out.mp4> move[:from:to] ...    (each move is a folder inside the film folder)"""
import sys,json,re,base64,subprocess,tempfile,os,numpy as np
SR=44100;FPS=30;FILM,OLD,NEW,OUT=sys.argv[1:5];rng=np.random.default_rng(3)
class Set:
  def __init__(s,d):
    s.n={};s.b={}
    for i in range(1,9):s.n.update(json.loads(open(f'{d}/sfx-{i}.js').read()[len('ART.x='):]))
  def get(s,k,i):
    if (k,i) not in s.b:s.b[k,i]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','-','-ac','2','-ar',str(SR),'-f','f32le','-'],input=base64.b64decode(s.n[k]['l'][i].split(',')[1]),capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
    return s.b[k,i]
ALIAS=dict(re.findall(r"'?([\w-]+)'?:'([\w-]+)'",re.search(r"FXSND=\{(.*?)\}",open(os.path.dirname(os.path.abspath(__file__))+'/../../src/view/weather.js').read(),re.S).group(1)))
def mix(S,log,a,z,song=None,dip=1):
  m=np.zeros((int((z-a)*SR)+SR*3,2));hits=[];last={};soon=[];was={};miss=set()
  for e in log['s']:
    if 'duck' in e:continue
    k=e['asked'];k=k if k in S.n else ALIAS.get(k,e['k']);t=(e['t']-log['t0'])/1000
    if k not in S.n:miss.add(k);continue
    n=S.n[k]
    if t-last.get(k,-9)<max(.04,n['cd']/1000):continue
    last[k]=t;l=len(n['l']);i=int(rng.integers(l));i=(i+1)%l if l>1 and was.get(k)==i else i;was[k]=i;vol=e['vol'];soon=[q for q in soon if t-q[0]<.09]
    if n.get('cut'):pass
    elif any(q[1] for q in soon):vol*=.4 if n['big'] else .6
    elif len(soon)>2:vol*=.6
    soon.append((t,n['big']))
    if n['big'] and vol>.5:hits.append(t-a)
    if t<a or t>z:continue
    x=S.get(k,i)*vol*1.3*.75;p=int((t-a)*SR);m[p:p+len(x)]+=x[:len(m)-p]
  if miss:print('silent in this set:',*miss)
  if song:m+=music(song,len(m),hits,dip)
  p=np.abs(m).max(1);w=int(.002*SR);g=np.minimum(1,.94/(p+1e-9));g=np.lib.stride_tricks.sliding_window_view(np.pad(g,(w,w),mode='edge'),2*w+1).min(1);g=np.convolve(np.pad(g,(w,w),mode='edge'),np.ones(2*w+1)/(2*w+1),'valid');m=m*g[:,None]
  m=m[:int((z-a)*SR)];k=int(.12*SR);m[-k:]*=np.linspace(1,0,k)[:,None];return m
# SONGS='{"saeka-strike":"throne"}' puts the game's music under a move, at the game's level and stepping back under big hits
SONGS=json.loads(os.environ.get('SONGS','{}'));songs={}
def music(k,n,hits,dip):
  if k not in songs:d=json.loads(re.sub(r'(\{|,)(\w+):',r'\1"\2":',open(f'{NEW}/m-{k}.js').read()[6:].split(',d:"')[0]+'}').replace(':.',':0.'));b=base64.b64decode(open(f'{NEW}/m-{k}.js').read().split('d:"')[1].split('"')[0]);songs[k]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','-','-ac','2','-ar',str(SR),'-f','f32le','-'],input=b,capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[int(d['pad']*SR):]
  g=np.full(n,.5);t=np.arange(n)/SR
  if dip:
    for h in hits:w=t>=h;g[w]=np.minimum(g[w],.5-.2*np.where(t[w]-h<.14,1-np.exp(-(t[w]-h)/.012),np.exp(-(t[w]-h-.14)/.13)))
  return songs[k][:n]*g[:,None]
NAMES=json.loads(os.environ.get('NAMES','{}'));sets=([('BEFORE',Set(OLD))] if OLD!='-' else [])+[('NEW',Set(NEW))];au=[];cuts=[]
for mv in sys.argv[5:]:
  q=mv.split(':');log=json.load(open(f'{FILM}/{q[0]}/log.json'))[0];a=float(q[1]) if len(q)>1 else 0;z=float(q[2]) if len(q)>2 else log['frames']/FPS
  for nm,S in sets:au.append(mix(S,log,a,z,SONGS.get(q[0]),nm=='NEW'));cuts.append((q[0],nm,a,z))
with tempfile.TemporaryDirectory() as T:
  np.concatenate(au).astype(np.float32).tofile(T+'/a');I=[];F=''
  for i,(d,nm,a,z) in enumerate(cuts):
    I+=['-framerate',str(FPS),'-start_number',str(round(a*FPS)),'-t',f'{z-a:.4f}','-i',f'{FILM}/{d}/f/%05d.jpg']
    F+=f"[{i}]drawtext=text='{nm if OLD!='-' else NAMES.get(d,d)}':x=28:y=24:fontsize=44:fontcolor=white:box=1:boxcolor={'0x444444' if nm=='BEFORE' else '0x0f8f7c'}@0.9:boxborderw=12,setsar=1[v{i}];"
  F+=''.join(f'[v{i}]' for i in range(len(cuts)))+f'concat=n={len(cuts)}:v=1,scale=1280:-2,format=yuv420p[v]'
  subprocess.run(['ffmpeg','-v','error','-y',*I,'-f','f32le','-ar',str(SR),'-ac','2','-i',T+'/a','-filter_complex',F,'-map','[v]','-map',f'{len(cuts)}:a','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],check=True)
def band(x):
  X=np.abs(np.fft.rfft(x.mean(1)))**2;f=np.fft.rfftfreq(len(x),1/SR);b=lambda l,h:10*np.log10(X[(f>=l)&(f<h)].sum()/X.sum()+1e-9);s=x[:,0]-x[:,1];return 'deep %.1f body %.1f bite %.1f | width %.1f dB | loud %.1f'%(b(30,120),b(120,600),b(2000,8000),10*np.log10((s**2).mean()/((x.sum(1)**2).mean()+1e-12)+1e-9),10*np.log10((x**2).mean()))
for c,x in zip(cuts,au):print(*c[:2],band(x))
