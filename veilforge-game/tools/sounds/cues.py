# Cuts Rafael's songs into the music of a summon and of the title screen: python tools/sounds/cues.py <folder of the songs from Drive>      (needs ffmpeg and numpy)
# Writes dist/art/m-pull.js and dist/art/m-title.js. Every piece begins on a downbeat of the song, so when the game starts one on a cut, the song's own hit lands on the cut.
# Times are seconds into the song, found by measuring where its notes begin. All pieces of a file sit one after another, with a note of where each is: view/score.js and view/audio.js play them
import subprocess as sp,base64,json,pathlib as P,sys
import numpy as np
SR=44100;R=P.Path(__file__).resolve().parents[2];SRC=P.Path(sys.argv[1]);EARLY=.012
def song(n):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',str(SRC/(n+'.mp4')),'-vn','-ac','2','-ar',str(SR),'-f','f32le','pipe:1'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
peak=song('decree_of_the_frozen_peak');crown=song('crown_of_cold_iron');I=lambda t:int(round((t-EARLY)*SR))
def ramp(y,a=0,z=0):
    y=y.copy();n=int(a*SR);m=int(z*SR)
    if n:y[:n]*=np.linspace(0,1,n)[:,None]
    if m:y[-m:]*=(np.linspace(1,0,m)**1.6)[:,None]
    return y
# louder or softer, with the highest peaks rounded off
def vol(y,db):y=y*10**(db/20);a=np.abs(y);return np.where(a>.8,np.sign(y)*(.8+.18*np.tanh((a-.8)/.18)),y).astype(np.float32)
# a loop: the last moment blends into what the song played just before the loop began, so the join is on the beat and without a click
def loop(x,a,b,db,mix=.03):
    s,e=I(a),I(b);y=x[s:e].copy();n=min(int(mix*SR),s);t=np.linspace(0,1,n)[:,None]
    if n:y[-n:]=y[-n:]*np.cos(t*np.pi/2)+x[s-n:s]*np.sin(t*np.pi/2)
    return vol(y,db)
once=lambda x,a,b,db,fade:vol(ramp(x[I(a):I(b)],.004,fade),db)
def pack(k,parts,extra):
    out,at,n=[],{},0;PAD=int(.25*SR)
    for name,(y,looped) in parts.items():
        z=np.concatenate([y[-PAD:],y,y[:PAD]]) if looped else np.concatenate([np.zeros((PAD,2),np.float32),y])
        at[name]=[round((n+PAD)/SR,5),round(len(y)/SR,5)];out.append(z);n+=len(z)
    a=np.concatenate(out);b=sp.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','pipe:0','-c:a','libmp3lame','-b:a','112k','-f','mp3','pipe:1'],input=a.tobytes(),capture_output=True,check=True).stdout
    (R/f'dist/art/m-{k}.js').write_text('ART.m='+json.dumps({'k':k,'at':at,**extra(at),'d':base64.b64encode(b).decode()}));print(k,round(n/SR),'s',len(b)//1024,'KB',at)
# the summon. bed: the hush in the middle of the song. one, two: the next two steps up. full: the top. ssr, ur: its two other great entrances. lr: the last chorus of Crown of Cold Iron
stop=once(peak,141.176,143.6,3.5,1.5);tail=peak[I(141.176):I(142.076)][::-1];g=np.linspace(0,1,len(tail))[:,None]**1.8
m=crown[I(.093):I(5.6)].copy();c=int(2.2*SR);d=int(.09*SR);f=int(.05*SR);w=np.linspace(0,1,f)[:,None]
# 0.09 seconds come out of the held note, so the second hit falls on the blow that splits the moon
m=np.concatenate([m[:c],m[c:c+f]*(1-w)+m[c+d:c+d+f]*w,m[c+d+f:]])
pack('pull',{'bed':(loop(peak,79.445,94.928,1.5),1),'one':(loop(peak,94.928,110.328,1),1),'two':(loop(peak,110.328,125.731,1),1),'full':(loop(peak,125.731,141.176,-1),1),'ssr':(loop(peak,61.977,77.36,-1),1),'ur':(loop(peak,15.533,46.491,.3),1),'lr':(loop(crown,133.015,162.549,-.7),1),
 'stop':(stop,0),'lead':(vol(ramp(tail*g,0,.012),4),0),'moon':(vol(ramp(m,.004,1.1),5),0)},lambda at:{})
# the title: the opening bars with their three slow hits, then the whole orchestra, round and round. end: the song's last chord, for Press start
s,e,z=I(.093),I(14.862),I(73.939);head=vol(crown[s:e],1);body=loop(crown,14.862,73.939,-3)
pack('title',{'all':(np.concatenate([head,body]),0),'end':(once(crown,162.549,167.5,3,3.2),0)},lambda at:{'from':at['all'][0],'pad':round(at['all'][0]+len(head)/SR,5),'len':round(len(body)/SR,5)})
