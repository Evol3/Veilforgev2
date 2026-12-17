# Plays and packs the music: python tools/sounds/music.py      (needs gcc and ffmpeg) Writes dist/art/m-<track>.js
# Every instrument and tune is made in music.c, so there is nothing to licence. To use a composer's track instead, put it at music/<track>.mp3 (a clean loop) and run this again
import subprocess as sp,base64,pathlib as P,tempfile
R=P.Path(__file__).resolve().parents[2];D=P.Path(tempfile.mkdtemp());sp.run(['gcc','-O3','-ffast-math',str(R/'tools/sounds/music.c'),'-o',str(D/'m'),'-lm'],check=True)
for t in['menu','story','fight','boss']:
    f=R/'music'/(t+'.mp3');own=f.exists()
    if own:L,pad,b=float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f)],capture_output=True,text=True).stdout),0,f.read_bytes()
    else:
        L=float(sp.run([str(D/'m'),t,str(D/'o.wav')],capture_output=True,text=True,check=True).stdout.split()[1]);pad=.5
        b=sp.run(['ffmpeg','-v','error','-i',str(D/'o.wav'),'-c:a','libmp3lame','-b:a','80k','-f','mp3','pipe:1'],capture_output=True,check=True).stdout
    (R/'dist/art'/f'm-{t}.js').write_text(f'ART.m={{k:"{t}",len:{L},pad:{pad},d:"{base64.b64encode(b).decode()}"}}');print(t,round(L,1),'s',len(b)//1024,'KB','(supplied)'if own else'')
