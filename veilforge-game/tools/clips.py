# Puts finished ultimate clips into the game. Needs ffmpeg.
#   python3 tools/clips.py            every ../art/cinematics/<fighter>/ult.mp4, then run build.py
# The clip should be 1280x592, 2 to 6 seconds. It is made small enough for a phone (at most 5 Mbit/s) and keeps its sound.
import json,os,re,subprocess,sys
SRC=sys.argv[1] if len(sys.argv)>1 else '../art/cinematics'
# the names Gemini's folders use, and the ids the game keeps because old saves need them
ALIAS={'nyxara-mikazuki':'nyxara','homura-infernum':'kael','seraphine-shion':'seraphine','saeka-de-colmillo':'ginka'}
known=set(re.findall(r"u\('(\w+)'",open('src/core/data.js',encoding='utf8').read()));out={}
for name in sorted(os.listdir(SRC)) if os.path.isdir(SRC) else []:
  f=os.path.join(SRC,name,'ult.mp4');k=ALIAS.get(name,name)
  if not os.path.exists(f):continue
  if k not in known:print('skipped, no such fighter:',name);continue
  d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
  if not 1<=d<=12:print('skipped, must be 1 to 12 seconds:',name,round(d,1));continue
  subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf','scale=1280:592:force_original_aspect_ratio=increase,crop=1280:592,format=yuv420p','-c:v','libx264','-preset','slow','-crf','21','-maxrate','5M','-bufsize','10M','-c:a','aac','-b:a','128k','-movflags','+faststart',f'dist/art/c-{k}.mp4'],check=True)
  out[k]=round(d,2);print(k,out[k],'s',os.path.getsize(f'dist/art/c-{k}.mp4')//1024,'KB')
head=open('src/core/clips.js',encoding='utf8').read().split('\n')[0]
open('src/core/clips.js','w',encoding='utf8').write(head+'\nexport const CLIPS='+json.dumps(out)+';\n')
