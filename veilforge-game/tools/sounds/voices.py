# Puts the fighters' voices into the game. Needs ffmpeg. Run: python3 tools/sounds/voices.py, then build.py
# Takes art/voices/<fighter id>-ult.wav and <fighter id>-reveal.wav. The words are in art/voices/lines.json, the same ones are shown on screen.
# A cutscene can have lines of its own: <fighter id>-clip1.wav, clip2 and so on, with their words in lines.json and "at", the second of the clip at which each one starts. An empty "at" keeps the cutscene without a voice.
# Only invented voices, or Rafael's own. Never the voice of a real actor or of somebody else's character.
# Silence at both ends goes, every line gets the same loudness, a little room is added so it sits in the scene.
import base64,json,os,re,subprocess
S='art/voices/';lines=json.load(open(S+'lines.json',encoding='utf8'));out={}
known=set(re.findall(r"u\('(\w+)'",open('src/core/data.js',encoding='utf8').read()))
for id in lines:
  assert id in known,id
  p={}
  for k in[x for x in lines[id] if x!='at']:
    f=f'{S}{id}-{k}.wav'
    if not os.path.exists(f):continue
    cut='silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-af',cut+',highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2,aecho=0.9:0.5:28|61:0.10|0.06,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=44100','-ac','1','-c:a','libvorbis','-q:a','4','-f','ogg','-'],capture_output=True,check=True).stdout
    p[k]='data:audio/ogg;base64,'+base64.b64encode(r).decode();print(id,k,len(r)//1024,'KB')
  if p:open(f'dist/art/v-{id}.js','w').write('ART.v='+json.dumps(p));out[id]={k:lines[id][k] for k in [*p,*(['at'] if 'at' in lines[id] else [])]}
open('src/view/voiced.js','w',encoding='utf8').write('// Written by tools/sounds/voices.py: who has a voice, and the words they say\nconst VOICED='+json.dumps(out,ensure_ascii=False)+';\n')
