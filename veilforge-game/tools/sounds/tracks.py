# Packs the composed music: python tools/sounds/tracks.py <folder of the tracks from Drive> [id ...]      (needs numpy and ffmpeg)
# Writes dist/art/m-<id>.js. The full songs run about three minutes, which is heavy on a phone, so each becomes a loop of 75 to 110 seconds.
# The loop is cut where the song comes round to the same music again, and the two ends are blended, so the join is hard to hear.
# Which track plays where is in src/core/music.js. music.py makes the older tracks, which the shop's music box still offers as "Classic"
import subprocess as sp,base64,pathlib as P,sys
import numpy as np
R=P.Path(__file__).resolve().parents[2];SRC=P.Path(sys.argv[1]);SR=44100;HOP=2048
T={'throne':'beneath_the_shattered_throne','sovereign':'the_sovereigns_fall','mundus':'mundus_crematur','imperium':'imperium_in_cruore','velum':'velum_scinditur','tracks':'lanterns_by_the_tracks','shrine':'the_lanterns_quiet_path','sunlight':'the_last_hour_of_sunlight','gate':'lanterns_at_the_iron_gate','ironmoon':'iron_moon_rising','arid':'arid_moon_duel','perimeter':'iron_perimeter','pride':'unsheathed_pride','coldiron':'crown_of_cold_iron','frozen':'decree_of_the_frozen_peak'}
LEAST={'imperium':55} # this one comes round exactly every 60 seconds
def feats(x):
    m=x.mean(1);n=(len(m)-4096)//HOP;f=np.abs(np.fft.rfft(np.stack([m[i*HOP:i*HOP+4096] for i in range(n)])*np.hanning(4096),axis=1))
    hz=np.fft.rfftfreq(4096,1/SR);ok=(hz>60)&(hz<5000);pc=np.round(12*np.log2(hz[ok]/440)).astype(int)
    b=np.stack([f[:,ok][:,pc==p].sum(1) for p in np.unique(pc)],1);b=np.log1p(b);b-=b.mean(1,keepdims=True);return b/(np.linalg.norm(b,axis=1,keepdims=True)+1e-9)
def loop(x,least=75):
    f=feats(x);fps=SR/HOP;w=int(4*fps);best=(-9,0,0);end=len(f)-w-int(6*fps)
    for s in range(int(6*fps),int(60*fps),4):
        a=f[s:s+w]
        for e in range(s+int(least*fps),min(end,s+int(110*fps)),2):
            q=(a*f[e:e+w]).sum(1).mean()
            if q>best[0]:best=(q,s,e)
    q,s,e=best;s*=HOP;e*=HOP
    # line the two places up to the sample, so the beat does not slip
    m=x.mean(1);a=m[s:s+SR*3];r=HOP*2;c=m[e-r:e+SR*3+r];k=np.fft.irfft(np.fft.rfft(c,2**19)*np.conj(np.fft.rfft(a,2**19)))[:2*r];return q,s,e-r+int(np.argmax(k))
for k in sys.argv[2:] or T:
    f=SRC/(T[k]+'.mp4');x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',str(f),'-vn','-af','loudnorm=I=-17:TP=-2:LRA=11','-ac','2','-ar',str(SR),'-f','f32le','pipe:1'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
    q,s,e=loop(x,LEAST.get(k,75));n=int(.35*SR);y=x[s:e].copy();t=np.linspace(0,1,n)[:,None];y[-n:]=y[-n:]*np.cos(t*np.pi/2)+x[s-n:s]*np.sin(t*np.pi/2)
    pad=SR//2;z=np.concatenate([y[-pad:],y,y[:pad]]);b=sp.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0','-c:a','libmp3lame','-b:a','96k','-f','mp3','pipe:1'],input=z.tobytes(),capture_output=True,check=True).stdout
    (R/'dist/art'/f'm-{k}.js').write_text(f'ART.m={{k:"{k}",len:{len(y)/SR:.7f},pad:.5,d:"{base64.b64encode(b).decode()}"}}');print(k,f'{s/SR:.1f} to {e/SR:.1f} s, match {q:.2f},',len(b)//1024,'KB',flush=True)
