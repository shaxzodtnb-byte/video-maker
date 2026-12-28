"""raw picture -> pics/<name>.npz with depth. python3 prep.py name=src[@x0,y0,x1,y1] ..."""
import sys,numpy as np,cv2,onnxruntime as ort
from PIL import Image,ImageOps
Image.MAX_IMAGE_PIXELS=None
o=ort.SessionOptions();o.intra_op_num_threads=4;S=ort.InferenceSession('voice/depth.onnx',o);I=S.get_inputs()[0]
def widen(im,asp=1.62):
    '''tall portrait -> wide canvas: the backdrop is its own edge colours, blurred, so the whole head fits a 16:9 shot'''
    a=np.asarray(im);h,w=a.shape[:2];k=1300/h;a=cv2.resize(a,(round(w*k),1300),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);h,w=a.shape[:2];Wd=round(h*asp);x=(Wd-w)//2;e=max(8,w//40)
    l=cv2.GaussianBlur(a[:,2:e+2].mean(1,keepdims=True).astype(np.float32),(1,0+301),0) if 0 else cv2.GaussianBlur(np.repeat(np.median(a[:,2:e+2],1)[:,None].astype(np.float32),9,1),(0,0),60)[:,:1]
    r=cv2.GaussianBlur(np.repeat(np.median(a[:,-e-2:-2],1)[:,None].astype(np.float32),9,1),(0,0),60)[:,:1];u=np.linspace(0,1,Wd,dtype=np.float32)[None,:,None];bg=l*(1-u)+r*u
    f=round(w*.09);m=np.ones(w,np.float32);z=np.linspace(0,1,f);z=z*z*(3-2*z);m[:f]=z;m[-f:]=z[::-1];m=m[None,:,None];o=bg.copy();o[:,x:x+w]=a*m+o[:,x:x+w]*(1-m);return Image.fromarray(np.clip(o+np.random.RandomState(1).randn(h,Wd,1)*1.5,0,255).astype(np.uint8))
def go(name,src,crop=None,mono=False,wide=0):
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB');w,h=im.size
    if crop:im=im.crop((int(crop[0]*w),int(crop[1]*h),int(crop[2]*w),int(crop[3]*h)));w,h=im.size
    if wide:im=widen(im);w,h=im.size
    k=max(2300/w,1300/h);k=min(k,1.0) if k<1 else k
    im=im.resize((round(w*k),round(h*k)),Image.LANCZOS);a=np.asarray(im)
    if k>1.15:b=cv2.GaussianBlur(a,(0,0),1.6);a=cv2.addWeighted(a,1.45,b,-.45,0)
    h,w=a.shape[:2];H=W=518
    x=(cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255-[.485,.456,.406])/[.229,.224,.225];d=S.run(None,{I.name:x.transpose(2,0,1)[None].astype(np.float32)})[0].squeeze()
    lo,hi=np.percentile(d,[2,98]);d=np.clip((d-lo)/(hi-lo+1e-6),0,1).astype(np.float32);d=cv2.dilate(d,np.ones((5,5)));d=cv2.GaussianBlur(d,(0,0),2.6);d=cv2.resize(d,(w//4,h//4))
    l=cv2.cvtColor(a,cv2.COLOR_RGB2LAB);l[...,0]=cv2.addWeighted(l[...,0],.7,cv2.createCLAHE(1.5,(4,4)).apply(l[...,0]),.3,0);a=cv2.cvtColor(l,cv2.COLOR_LAB2RGB)
    np.savez(f'pics/{name}.npz',im=a,d=d);print(name,a.shape)
for q in sys.argv[1:]:
    n,s=q.split('=');c=None
    if '@' in s:s,c=s.split('@');c=[float(v) for v in c.split(',')]
    go(n.rstrip('+'),s,c,wide=n.endswith('+'))
