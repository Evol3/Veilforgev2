"""Animated pictures to a sprite sheet.   Run: python3 tools/motion/film.py <id> <folder with the clips> [quality], then python3 build.py
Reads art/motion/<id>-film.json: {"scale": size of a drawn pixel in the sheet, "feet": [x, y on the drawing], "lift": how high the leap goes, "hit": {move: seconds}, "combo": [seconds, three],
 "moves": {name: {"from": clip.mp4 or a folder of pictures, "pick": [frame numbers], "t": seconds each or a list, "feet": [x,y], "scale": n}}}. "same": name uses another move's frames.
Writes dist/art/s-<id>.js (frames of 384 x 288, feet at 158,261, eight across, idle first) and the fighter's line in src/view/films.js. The clips are too large for the repo, they are in the owner's Google Drive."""
import sys,os,json,io,base64,re,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from key import key,fit,rgba
from look import frames
W,H,FX,FY,C=384,288,158,261,10
def main(id,src,q=84):
  J=json.load(open(f'art/motion/{id}-film.json'));S=[];an={}
  names=sorted((m for m in J['moves'] if 'same' not in J['moves'][m]),key=lambda m:m!='idle');clips={}
  for m in names:
    v=J['moves'][m];L=clips.setdefault(v['from'],frames(os.path.join(src,v['from'])));t=v['t'] if isinstance(v['t'],list) else [v['t']]*len(v['pick']);assert len(t)==len(v['pick']),m
    if m=='idle':assert len(t)<=C,'the stance has to fit on the first row, the pages play it with css'
    if S and m!='idle' and len(an)==1:S+=[None]*(-len(S)%C)
    an[m]=[len(S),t];S+=[(L[i],v.get('scale',J['scale']),v.get('feet',J['feet'])) for i in v['pick']]
  for m,v in J['moves'].items():
    if 'same' in v:an[m]=[an[v['same']][0],v.get('t',an[v['same']][1])]
  rows=-(-len(S)//C);assert rows*H<=4096,'too many frames'
  one=lambda x:None if x is None else Image.fromarray(rgba(fit(key(cv2.imread(x[0])),x[1],*x[2],W,H,FX,FY)))
  O=Image.new('RGBA',(W*C,H*rows))
  with ThreadPoolExecutor(4) as P:
    for i,z in enumerate(P.map(one,S)):
      if z:O.paste(z,(i%C*W,i//C*H))
  b=io.BytesIO();O.save(b,'WEBP',quality=q,method=4);open(f'dist/art/s-{id}.js','w').write(f'ART.s.{id}='+json.dumps('data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()))
  F=open('src/view/films.js').read();D=json.loads(re.search(r'FILMS=(.*);',F).group(1));D[id]=dict(c=C,r=rows,an=an,hit=J['hit'],combo=J['combo'],lift=J.get('lift',0))
  open('src/view/films.js','w').write(re.sub(r'FILMS=.*;',lambda _:'FILMS='+json.dumps(D,separators=(',',':'))+';',F));O.save(f'/tmp/film-{id}.png');print(len(S),'frames',O.size,len(b.getvalue())//1024,'KB')
if __name__=='__main__':main(sys.argv[1],sys.argv[2],*map(int,sys.argv[3:4]))
