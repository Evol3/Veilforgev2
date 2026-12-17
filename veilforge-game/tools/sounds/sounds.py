"""Pack the new sound set. Run: python tools/sounds/sounds.py <path to a clone of Evol3/Veilforge-SFX>
Copies every sound into art/sounds and writes dist/art/sfx.js as small AAC files, which every phone can play."""
import sys,os,json,base64,subprocess,shutil
H=os.path.dirname(os.path.abspath(__file__));R=sys.argv[1];A=H+'/../../art/sounds/';O=H+'/../../dist/art/';N={}
j=json.load(open(R+'/sfx_events.json',encoding='utf-8'))
for e in j['events']:
  top,k=e['path'].split('/')[0],e['path'].split('/')[-1]
  if e['kind']=='voice_slot' or k=='sustain-loop':continue
  if top=='ults':k='ult-'+k
  l=[]
  for i,f in enumerate(e['files']):
    d=f"{k}-{i+1}.ogg";shutil.copy(os.path.join(R,f['file']),A+d)
    b=subprocess.run(['ffmpeg','-v','error','-i',A+d,'-ac','1','-c:a','aac','-b:a','72k','-f','mp4','-movflags','frag_keyframe+empty_moov','pipe:1'],capture_output=True,check=True).stdout
    l.append('data:audio/mp4;base64,'+base64.b64encode(b).decode())
  N[k]=dict(l=l,g=e.get('gain_db',0),cd=e['cooldown_ms'],at=e.get('start_offset_s',0))
open(O+'sfx.js','w').write('ART.x='+json.dumps(N));print(len(N),'sounds',os.path.getsize(O+'sfx.js')//1024,'KB')
