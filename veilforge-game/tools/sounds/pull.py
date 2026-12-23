# Plays and packs the score of a summon: python tools/sounds/pull.py      (needs gcc, ffmpeg and numpy) Writes dist/art/m-pull.js
# All parts sit one after another in a single file, with a note of where each begins, so they stay in time with each other. view/score.js plays them
import subprocess as sp,base64,json,pathlib as P,tempfile
import numpy as np
SR=44100;R=P.Path(__file__).resolve().parents[2];H=R/'tools/sounds';D=P.Path(tempfile.mkdtemp());sp.run(['gcc','-O3','-ffast-math','-w',str(H/'pull.c'),'-o',str(D/'p'),'-lm'],check=True)
LOOP=['bed','pulse','climb','calm','full'];ONCE=['cut1','cut2','cut3','lead','break','moon','ssr','ur','lr']
run=[sp.Popen([str(D/'p'),k,str(D/k)]) for k in LOOP+ONCE]
if any(p.wait() for p in run):raise SystemExit('a part failed')
out,at,n=[],{},0;PAD=int(.25*SR)
for k in LOOP+ONCE:
    x=np.fromfile(D/k,np.float32).reshape(-1,2)
    # a loop's end goes before it and its beginning after, so the join never meets a gap
    y=np.concatenate([x[-PAD:],x,x[:PAD]])if k in LOOP else np.concatenate([np.zeros((PAD//2,2),np.float32),x])
    at[k]=[round((n+(PAD if k in LOOP else PAD//2))/SR,5),round(len(x)/SR,5)];out.append(y);n+=len(y)
# small speakers lose the low end, so some of the weight moves up to where a phone can play it
a=np.concatenate(out);b=sp.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0','-af','bass=g=-5:f=130,treble=g=8:f=2600,volume=1.12','-c:a','libmp3lame','-b:a','96k','-f','mp3','pipe:1'],input=a.tobytes(),capture_output=True,check=True).stdout
(R/'dist/art/m-pull.js').write_text('ART.m='+json.dumps({'k':'pull','len':round(n/SR,3),'pad':0,'at':at,'d':base64.b64encode(b).decode()}));print(round(n/SR),'s',len(b)//1024,'KB')
