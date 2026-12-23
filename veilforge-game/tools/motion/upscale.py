"""Redraws a small motion sheet four times larger, with clean lines (Real-ESRGAN anime, BSD licence).   Run: python3 upscale.py sheet.png out.png, then save the result as art/motion/<id>-big.jpg.
First: pip install onnx onnxruntime, download RealESRGAN_x4plus_anime_6B.pth from the Real-ESRGAN releases on GitHub (v0.2.2.4) as anime6b.pth, and run upscale_model.py beside it to make a.onnx"""
import sys,cv2,numpy as np,onnxruntime as R,time
a=cv2.imread(sys.argv[1])
if len(sys.argv)>3:x,y,w,h=map(int,sys.argv[3].split(','));a=a[y:y+h,x:x+w]
s=R.InferenceSession('a.onnx',(lambda q:(setattr(q,'intra_op_num_threads',2),q)[1])(R.SessionOptions()),providers=['CPUExecutionProvider']);H,W=a.shape[:2];o=np.zeros((H*4,W*4,3),np.uint8);p=12;t=time.time()
b=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_REFLECT)
for y in range(0,H,150):
  for x in range(0,W,150):
    hh,ww=min(150,H-y),min(150,W-x);q=b[y:y+hh+2*p,x:x+ww+2*p,::-1].astype(np.float32).transpose(2,0,1)[None]/255
    r=s.run(None,{'x':q})[0][0].transpose(1,2,0)[...,::-1];o[y*4:(y+hh)*4,x*4:(x+ww)*4]=np.clip(r[p*4:(p+hh)*4,p*4:(p+ww)*4]*255,0,255)
cv2.imwrite(sys.argv[2],o);print(o.shape,round(time.time()-t))
