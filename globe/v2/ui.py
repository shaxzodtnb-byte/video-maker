import numpy as np,cv2,json,math,re,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
W,H,FPS=1080,1920,30;XB='brand/fonts/Montserrat-ExtraBold.ttf';SB='brand/fonts/Montserrat-SemiBold.ttf'
GOLD=(255,200,80);WHITE=(255,255,255);CY=(110,220,255)
def ss(x,a=0.,b=1.):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
def lerp(a,b,k):return a+(b-a)*k
def back(x):x=min(1,max(0,x));return 1+2.2*(x-1)**3+1.2*(x-1)**2
def fl(s,z,f=XB):return ImageFont.truetype(f,z).getlength(s)
@lru_cache(400)
def txt(s,z,col=WHITE,st=7,f=XB,tr=0):
    F=ImageFont.truetype(f,z);w=int(F.getlength(s))+st*2+50;h=int(z*1.45)+st*2+40;a=Image.new('RGBA',(w,h));ImageDraw.Draw(a).text((w/2,h/2),s,font=F,fill=(8,12,24,255),stroke_width=st,stroke_fill=(8,12,24,255),anchor='mm')
    q=np.array(a).astype(np.float32);sh=cv2.GaussianBlur(q[...,3],(0,0),9)*.75;sh=np.roll(sh,6,0);b=Image.new('RGBA',(w,h));d=ImageDraw.Draw(b);d.text((w/2,h/2),s,font=F,fill=(8,12,24,255),stroke_width=st,stroke_fill=(8,12,24,255),anchor='mm');d.text((w/2,h/2),s,font=F,fill=col+(255,),anchor='mm')
    q=np.array(b).astype(np.float32)/255;al=q[...,3:];A=np.maximum(al,sh[...,None]/255);return np.dstack([q[...,2::-1]*al,A])   # premultiplied BGR
def put(im,t,x,y,sc=1.,a=1.):
    if a<=.01 or sc<=.02:return
    if abs(sc-1)>.003:t=cv2.resize(t,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)
    h,w=t.shape[:2];x0=int(round(x-w/2));y0=int(round(y-h/2));a0,b0=max(0,-x0),max(0,-y0);a1,b1=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if a1<=a0 or b1<=b0:return
    q=t[b0:b1,a0:a1]*a;r=im[y0+b0:y0+b1,x0+a0:x0+a1];r[:]=r*(1-q[...,3:])+q[...,:3]
def fit(s,z,mx,f=XB):
    while fl(s,z,f)>mx:z-=2
    return z
def big(im,s,t,t0,y,z=100,col=WHITE,mx=930,x=W/2,t1=99):
    if t<t0:return
    put(im,txt(s,fit(s,z,mx),col,max(5,z//13)),x,y,.6+.4*back((t-t0)/.28),ss(t,t0,t0+.12)*(1-ss(t,t1-.15,t1)))
def rrect(im,x0,y0,x1,y1,r,col,a):
    m=np.zeros(im.shape[:2],np.float32) if 0 else None
    X0,Y0,X1,Y1=map(int,(x0,y0,x1,y1));w,h=X1-X0,Y1-Y0
    if w<2 or h<2:return
    M=Image.new('L',(w*2,h*2));ImageDraw.Draw(M).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255);M=cv2.resize(np.array(M),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255*a
    a0,b0,a1,b1=max(0,-X0),max(0,-Y0),min(w,im.shape[1]-X0),min(h,im.shape[0]-Y0)
    if a1<=a0 or b1<=b0:return
    M=M[b0:b1,a0:a1];q=im[Y0+b0:Y0+b1,X0+a0:X0+a1];q[:]=q*(1-M)+np.array(col[::-1],np.float32)/255*M
def pin(im,x,y,s,t,t0,dy=-120,z=54,col=WHITE,sub=None,dot=GOLD):
    """dot on the place, thin leader, label above it"""
    if t<t0:return
    k=ss(t,t0,t0+.25);p=(t*1.3)%1
    for r,a,w in((9,1,-1),(9+34*p,(1-p)*.9,4)):
        L=im.copy() if 0 else None
        x0,y0,x1,y1=int(x-50),int(y-50),int(x+50),int(y+50)
        if x0<0 or y0<0 or x1>W or y1>H:continue
        q=im[y0:y1,x0:x1];l=q.copy();cv2.circle(l,(50,50),int(r),[c/255 for c in dot[::-1]],w,cv2.LINE_AA);q[:]=q*(1-a*k)+l*a*k
    e=(int(x),int(y+(dy+z*.62)*k));l=im[:, max(0,int(x)-4):int(x)+5];cv2.line(im,(int(x),int(y+(-14 if dy<0 else 14))),e if dy<0 else (int(x),int(y+(dy-z*.62)*k)),(1,1,1),4,cv2.LINE_AA)
    f=txt(s,z,col,6);hw=fl(s,z)/2+24;put(im,f,min(max(x,hw+20),W-hw-20),y+dy,.7+.3*back((t-t0)/.3),k)
    if sub:put(im,txt(sub,int(z*.66),GOLD,5),min(max(x,hw+20),W-hw-20),y+dy-z*1.05,1,k)
HI=set()
def caps(S,show={}):
    out=[]
    for s in S:
        ws=s['text'].split();w=[len(re.sub(r'\W','',x))+1.6+(2.5 if x[-1] in '.,?:' else 0) for x in ws];tot=sum(w)-(2.5 if ws[-1][-1] in '.,?:' else 0);t=s['a'];T=[]
        for x,v in zip(ws,w):d=v/tot*(s['b']-s['a']);T.append((x,t,t+d));t+=d
        g=[]
        for q in T:
            g.append(q)
            if len(g)==3 or q[0][-1] in '.,?:' or sum(len(z[0]) for z in g)>13:out.append(g);g=[]
        if g:out.append(g)
    for i,g in enumerate(out):out[i]=(g,g[0][1]-.03,(out[i+1][0][1]-.03 if i+1<len(out) else g[-1][2]+.3))
    return out
def caption(im,CP,t,y=1400):
    for g,a,b in CP:
        if a<=t<b:
            z=78;f=lambda z:sum(fl(x[0].upper(),z) for x in g)+(len(g)-1)*z*.3
            while f(z)>940:z-=2
            x=W/2-f(z)/2;k=.82+.18*back((t-a)/.16)
            for w,p,q in g:
                s=w.upper();l=fl(s,z);on=p<=t<q+.02 or (w==g[-1][0] and t>=p);put(im,txt(s,z,GOLD if on else WHITE,8),W/2+(x+l/2-W/2)*k,y,k);x+=l+z*.3
def finish(im,t):
    global _v
    if '_v' not in globals():
        y,x=np.mgrid[0:H,0:W];_v=(1-.28*np.clip((((x-W/2)/(W*.75))**2+((y-H/2)/(H*.62))**2)-.35,0,1))[...,None].astype(np.float32)
    s=cv2.resize(im,(W//6,H//6),interpolation=cv2.INTER_AREA);s=cv2.resize(cv2.GaussianBlur(np.clip(s-.72,0,1),(0,0),7),(W,H));return (im+s*.5)*_v
def encode(frame,total,out,part,n):
    N=int(round(total*FPS));r=range(N*part//n,N*(part+1)//n)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','15','-vf','scale=out_color_matrix=bt709','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',out],stdin=subprocess.PIPE)
    for i in r:p.stdin.write((np.clip(frame(i/FPS),0,1)*255+.5).astype(np.uint8).tobytes())
    p.stdin.close();p.wait();print('done',out)
def stills(frame,ts,out,cols=7,w=300):
    o=[cv2.resize((np.clip(frame(t),0,1)*255).astype(np.uint8),(w,w*16//9),interpolation=cv2.INTER_AREA) for t in ts]
    while len(o)%cols:o.append(o[-1]*0)
    cv2.imwrite(out,np.vstack([np.hstack(o[i:i+cols]) for i in range(0,len(o),cols)]),[1,90])
