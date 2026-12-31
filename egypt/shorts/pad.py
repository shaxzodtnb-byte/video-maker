"""portrait picture -> 9:16 canvas: plain backdrop continued above, fade to dark below"""
import numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
P=dict(cleo=(.0,1,150),hats9=(0,1,170),hats=(.0,1,400),hats5=(.0,1,400),hats10=(0,1,30),mask8=(0,1,400),mask5=(0,1,230),mask6=(0,1,230),khufus=(.05,.95,440),champ=(0,1,390),scribe=(.12,.95,640),rosbw=(0,1,420),pharos=(0,1,560))
def go(it):
    n,(x0,x1,t)=it;z=np.load(f'pics/{n}.npz');a,d=z['im'],z['d'];h,w=a.shape[:2];a=a[:,int(x0*w):int(x1*w)];d=d[:,int(x0*w)//4:int(x1*w)//4];w=a.shape[1];H=round(w*16/9);t=min(t*w//1575,H-h);b=H-h-t
    def edge(r,k):
        c=cv2.GaussianBlur(np.median(r.astype(np.float32),0)[None],(0,1) if 0 else (601,1),120);return np.repeat(c,k,0)
    o=np.zeros((H,w,3),np.float32);o[t:t+h]=a
    if t>0:
        e=edge(a[:12],t);o[:t]=e;f=min(160,h//8);u=np.linspace(0,1,f)[:,None,None];u=u*u*(3-2*u);dif=np.abs(a[:12].astype(np.float32).mean(0)-e[0]).max(1)[None,:,None];o[t:t+f]=o[t:t+f]*u+e[:1]*(1-u)
    if b>0:
        o[t+h:]=edge(a[-12:],b)*np.linspace(1,.0,b)[:,None,None]**1.5
        f=420;u=np.linspace(0,1,f)[:,None,None];u=u*u*(3-2*u);o[t+h-f:t+h]=o[t+h-f:t+h]*(1-u*.0)
        g=np.ones(H,np.float32);q=t+h;g[q-500:q]=1-.55*np.linspace(0,1,500)**1.5;g[q:]=.45;o*=g[:,None,None]
        s=o[q-60:q+60].copy();o[q-60:q+60]=cv2.GaussianBlur(o[q-200:q+200],(0,0),25)[140:260]
    o=np.clip(o+np.random.RandomState(1).randn(H,w,1)*1.5,0,255).astype(np.uint8);D=np.zeros((H//4,w//4),np.float32);D[:]=0;dd=cv2.resize(d,(w//4,h//4));D[t//4:t//4+h//4]=dd;D[t//4+h//4:]=dd[-1:];D=cv2.GaussianBlur(D,(0,0),4)
    np.savez(f'pics/{n}P.npz',im=o,d=D);return cv2.resize(o,(270,480),interpolation=cv2.INTER_AREA)
import sys
if sys.argv[1:]:P={k:P[k] for k in sys.argv[1:]}
L=list(ThreadPoolExecutor(4).map(go,P.items()));cv2.imwrite('tmp/pad.jpg',np.hstack(L)[...,::-1])
