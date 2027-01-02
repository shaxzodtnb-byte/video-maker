"""Night photo + huge planet: sky mask, planet disc, light on the scene, rim light, water reflection, twinkle."""
import numpy as np,cv2,functools
W,H=1080,1920
def rd(p):return cv2.imread(p).astype(np.float32)/255
# ---------- planets -> premultiplied BGR + alpha disc, size N
def sphere(tex,N,lon=0,tilt=0,sun=(-.6,.25,.75),amb=.01,limb=.35,g=1.,gain=1.):
    r=(np.arange(N)+.5)/N*2-1;x,y=np.meshgrid(r,-r);d2=x*x+y*y;z=np.sqrt(np.clip(1-d2,0,1))
    c,s=np.cos(tilt),np.sin(tilt);X=x*c+y*s;Y=-x*s+y*c
    la=np.arcsin(np.clip(Y,-1,1));lo=np.arctan2(X,z)+lon;h,w=tex.shape[:2]
    c=cv2.remap(tex,((lo/(2*np.pi)%1)*w).astype('f4'),((.5-la/np.pi)*(h-1)).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
    S=np.array(sun)/np.linalg.norm(sun);l=x*S[0]+y*S[1]+z*S[2];l=np.clip((l+.04)/1.04,0,1)**.8;l=(amb+(1-amb)*l)*(1-limb+limb*z**.5)
    a=np.clip((1-np.sqrt(d2))*N/2+.5,0,1);return np.dstack([np.clip(c,0,1)**g*l[...,None]*a[...,None]*gain,a]).astype(np.float32)
def jupiter(N):
    im=rd('/tmp/w/px/j_Portrait_of_Jupiter_from_Cassini.jpg');k=2400/625*1.25
    # disc centre and radii in the 500x625 preview: left edge 53, top 23, bottom 601
    cy=(23+601)/2;ry=(601-23)/2;rx=ry*1.069;cx=53+rx;q=1920/500
    r=(np.arange(N)+.5)/N*2-1;x,y=np.meshgrid(r,r);c=cv2.remap(im,((cx+x*rx)*q).astype('f4'),((cy+y*ry)*q).astype('f4'),cv2.INTER_CUBIC,borderValue=0)
    a=np.clip((1-np.hypot(x,y))*N/2+.5,0,1);c=np.clip(c,0,1)**1.05*1.05;return np.dstack([c*a[...,None],a]).astype(np.float32)
# ---------- background
def sky_mask(im,thr=.05,top=.15,guard=None):
    """flood from the top: pixel is sky when close to a smooth vertical gradient fitted on what is already sky"""
    h,w=im.shape[:2];g=cv2.GaussianBlur(im,(0,0),1.2);med=np.median(g,1);med=cv2.GaussianBlur(med[:,None],(1,61),0)[:,0]
    f=np.abs(g-med[:,None]).max(2)
    gr=np.abs(cv2.Sobel(g,cv2.CV_32F,1,0)).max(2)+np.abs(cv2.Sobel(g,cv2.CV_32F,0,1)).max(2)
    ok=((gr<thr)).astype(np.uint8);ok=cv2.erode(ok,np.ones((3,3)))
    n,l=cv2.connectedComponents(ok,connectivity=4);v=np.bincount(l[:int(h*top)].ravel(),minlength=n);v[0]=0;m=(l==v.argmax()).astype(np.uint8);m=cv2.dilate(m,np.ones((5,5)))
    return m.astype(np.float32)
if __name__=='__main__':
    o=[]
    for i in range(8):
        im=rd(f'/tmp/w/bg/t/img{i}.png') if 0 else None
        import PIL.Image as I;im=np.asarray(I.open(f'/tmp/w/bg/t/img{i}.webp').convert('RGB'))[...,::-1].astype('f4')/255
        m=sky_mask(im);v=np.clip(im**.5,0,1);v=v*(1-m[...,None]*.6)+np.array([0,0,1])*m[...,None]*.6;o.append(cv2.resize(v,None,fx=.6,fy=.6))
    cv2.imwrite('/tmp/w/sk.jpg',np.vstack([np.hstack(o[:4]),np.hstack(o[4:])])*255)
    j=jupiter(700);s=sphere(rd('/tmp/w/px/neptune.jpg'),700,lon=1,tilt=.4);cv2.imwrite('/tmp/w/pj.jpg',np.hstack([j[...,:3],s[...,:3]])*255)
