"""A wide painting to a battle place.   Run: python3 tools/motion/place.py <name> picture.png <row where the ground starts> <first row to keep>
Fighters stand high on the screen, so the ground is drawn out downwards. Sky and trees keep their shape. Writes dist/art/p-<name>.js. Then add the name to HORIZ and PLIGHT in src/view/places.js (it prints the horizon)."""
import sys,base64,cv2,numpy as np
def main(name,src,hz,top):
  a=cv2.imread(src);H,W=a.shape[:2];g=round(W/1.7)-(hz-top);u=np.linspace(0,1,g);d=H-1-hz
  y=np.concatenate([np.arange(top,hz),hz+d*(.75*u+.25*u*u)]).astype(np.float32)
  b=cv2.remap(a,np.tile(np.arange(W,dtype=np.float32),(len(y),1)),np.tile(y[:,None],(1,W)),cv2.INTER_CUBIC)
  l=b.max(2,keepdims=True).astype(np.float32);b=(b*np.where(l>150,(150+(l-150)*.45)/np.maximum(l,1),1)).astype(np.uint8) # a painted sun or a wet floor must not outshine the fighters
  b=cv2.resize(b,(1760,round(1760*len(y)/W)),interpolation=cv2.INTER_AREA);e=cv2.imencode('.webp',b,[cv2.IMWRITE_WEBP_QUALITY,82])[1]
  open(f'dist/art/p-{name}.js','w').write(f'ART.p.{name}="data:image/webp;base64,'+base64.b64encode(e).decode()+'"');cv2.imwrite(f'/tmp/place-{name}.jpg',b);print(b.shape,len(e)//1024,'KB, horizon',round((hz-top)/len(y),2))
if __name__=='__main__':main(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
