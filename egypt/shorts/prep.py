import sys,numpy as np,cv2,onnxruntime as ort,os
from PIL import Image,ImageOps
Image.MAX_IMAGE_PIXELS=None
o=ort.SessionOptions();o.intra_op_num_threads=1;S=ort.InferenceSession('voice/depth.onnx',o);I=S.get_inputs()[0]
def go(l):
    n,p=l.split();p='raw/'+p+('' if '.' in p[3:] else '.jpg')
    if os.path.exists(f'pics/{n}.npz'):return
    im=ImageOps.exif_transpose(Image.open(p)).convert('RGB');w,h=im.size;ai=n[:3]=='ai_';k=max(1500/w,2100/h);k=min(k,3) if k>1 else max(k,.0)
    im=im.resize((round(w*k),round(h*k)),Image.LANCZOS);a=np.asarray(im)
    if k>1.15:b=cv2.GaussianBlur(a,(0,0),1.8);a=cv2.addWeighted(a,1.5,b,-.5,0)
    h,w=a.shape[:2];x=(cv2.resize(a,(518,518),interpolation=cv2.INTER_AREA).astype(np.float32)/255-[.485,.456,.406])/[.229,.224,.225];d=S.run(None,{I.name:x.transpose(2,0,1)[None].astype(np.float32)})[0].squeeze()
    lo,hi=np.percentile(d,[2,98]);d=np.clip((d-lo)/(hi-lo+1e-6),0,1).astype(np.float32);d=cv2.dilate(d,np.ones((5,5)));d=cv2.GaussianBlur(d,(0,0),2.6);d=cv2.resize(d,(w//4,h//4))
    L=cv2.cvtColor(a,cv2.COLOR_RGB2LAB);L[...,0]=cv2.addWeighted(L[...,0],.7,cv2.createCLAHE(1.5,(4,4)).apply(L[...,0]),.3,0);a=cv2.cvtColor(L,cv2.COLOR_LAB2RGB)
    np.savez(f'pics/{n}.npz',im=a,d=d);print(n,(w,h),'x%.2f'%k)
L=[l for l in open('code/names.txt') if l.strip()];i=int(sys.argv[1])
for l in L[i::4]:go(l)
