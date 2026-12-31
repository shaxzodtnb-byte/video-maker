"""Animated graphics scenes for the Egypt video."""
import math,numpy as np,cv2
from eng import *
def stone(seed=3,base=(196,164,112)):
    r=np.random.RandomState(seed);n=np.zeros((H,W),np.float32)
    for o,(a,b) in enumerate(((5,8),(12,20),(40,70),(135,240),(540,960))):n+=cv2.resize(r.rand(a,b).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*.62**o
    n=(n-n.min())/np.ptp(n);gx=cv2.Sobel(n,cv2.CV_32F,1,1,ksize=3);return np.clip(np.array(base)*(.52+.62*n+gx*1.6)[...,None],0,255).astype(np.uint8)
STN={}
def bgstone(s,seed=3,base=(196,164,112),dark=1.):
    k=(seed,base)
    if k not in STN:STN[k]=cv2.multiply(stone(seed,base),VIG,scale=1/255)
    z=1.04+.008*s;M=cv2.getRotationMatrix2D((W/2,H/2),0,z);im=cv2.warpAffine(STN[k],M,(W,H),flags=cv2.INTER_LINEAR);return cv2.multiply(im,(dark,dark,dark,0)) if dark!=1 else im
_n=np.clip(np.hypot((XX-W/2)/W,(YY-H/2)/H*.9)*1.5,0,1)[...,None];NV=cv2.resize((np.array([30,48,92])*(1-_n)+np.array([7,11,24])*_n).astype(np.uint8),(W,H))
def bgnavy(t):return flakes(NV,t,'dust',70)
def line(im,p,q,col,w):cv2.line(im,(int(p[0]*16),int(p[1]*16)),(int(q[0]*16),int(q[1]*16)),col,w,cv2.LINE_AA,4)
def poly(im,P,col):cv2.fillPoly(im,[np.int32(np.array(P)*16)],col,cv2.LINE_AA,4)
def pyr(im,x,y,w,h,k=1.,seams=True):
    """two-face pyramid, base centre x,y, grown to k"""
    a=(x-w/2,y);b=(x+w/2,y);m=(x+w*.16,y+h*.05);top=(x,y-h)
    if k<=0:return
    cut=lambda p:(lerp(p[0],top[0],k),lerp(p[1],top[1],k))
    poly(im,[a,m,cut(m),cut(a)],(238,206,146));poly(im,[m,b,cut(b),cut(m)],(166,128,78))
    if seams:
        for i in range(1,18):
            u=i/18
            if u>k:break
            g=lambda p:(lerp(p[0],top[0],u),lerp(p[1],top[1],u));line(im,g(a),g(m),(214,180,120),1);line(im,g(m),g(b),(146,110,66),1)
# timeline: is Cleopatra closer to us or to the pyramid?
def closer(t,s,d):
    im=bgnavy(t);y=600;X=lambda yr:170+(yr+2700)/(2026+2700)*(W-340);line(im,(X(-2700),y),(X(-2700)+(W-340)*ease(s/.7),y),(150,168,205),6)
    P=[(-2560,'GREAT PYRAMID','c. 2560 BC',.25),(-69,'CLEOPATRA','born c. 69 BC',.7),(2026,'YOU','today',1.1)]
    for yr,n,sub,o in P:
        u=back((s-o)/.35)
        if s<o:continue
        cv2.circle(im,(int(X(yr)),y),int(17*u),GOLD,-1,cv2.LINE_AA);x=clamp(X(yr),300,W-200);put(im,txt(n,56,WHITE,4),x,y+92,min(1,.5+.5*u),min(1,u));put(im,txt(sub,38,GOLD,3,SB),x,y+152,1,min(1,u))
    pyr(im,X(-2560),y-34,190,120,ease((s-.3)/.6))
    for a,b,l,o,c,yy in((-2560,-69,'2,490 YEARS',1.55,(255,120,96),y-190),(-69,2026,'2,095 YEARS',2.35,(110,214,140),y-190)):
        u=ease((s-o)/.55)
        if u<=0:continue
        x0,x1=X(a)+26,X(b)-26;xm=(x0+x1)/2;h=(x1-x0)/2*u;line(im,(xm-h,yy),(xm+h,yy),c,7)
        for sg in(-1,1):poly(im,[(xm+sg*h,yy),(xm+sg*(h-26),yy-15),(xm+sg*(h-26),yy+15)],c)
        put(im,txt(l,76,c,6),xm,yy-72,.7+.3*back(u),u)
    return im
def water(im,y,t,a=.86,x0=0,x1=W,amp=8):
    xs=np.linspace(x0,x1,80)
    for k,(o,c,aa) in enumerate(((0,(26,92,140),1.),(16,(20,74,120),1.),(44,(15,56,98),1.))):
        ys=y+o+amp*np.sin(xs/120+t*1.7+k)+amp*.5*np.sin(xs/47-t*2.3+k*2);P=np.r_[np.stack([xs,ys],1),[[x1,H],[x0,H]]];ov=im.copy();poly(ov,P,c);cv2.addWeighted(ov,a,im,1-a,0,im)
        cv2.polylines(im,[np.int32(np.stack([xs,ys],1)*16)],False,(120,190,220) if k==0 else (52,112,156),3 if k==0 else 1,cv2.LINE_AA,4)
def gauge(t,s,d,lv,name,sub,col):
    """Nile gauge: lv = (from,to) water level 0..1"""
    im=bgstone(s,7,(206,176,124));u=back((s-.05)/.9) if s<1 else 1;L=lerp(*lv,clamp(u,0,1.05));y=lerp(960,250,L);water(im,y,t)
    x=1500;rect(im,x-70,160,x+70,1000,(120,92,58),.95);rect(im,x-62,160,x+62,1000,(222,196,146),.95)
    for i in range(17):
        yy=960-i*44;w=62 if i%4==0 else 34;line(im,(x-62,yy),(x-62+w,yy),(70,48,26),5 if i%4==0 else 3)
    rect(im,x+72,lerp(960,250,.62),x+86,lerp(960,250,.40),(90,190,110),.95);put(im,txt('GOOD YEAR',34,(150,240,170),4,SB),x+210,lerp(960,250,.51))
    ov=im.copy();P=[(x-62,y),(x+62,y),(x+62,1000),(x-62,1000)];poly(ov,P,(34,110,165));cv2.addWeighted(ov,.6,im,.4,0,im);poly(im,[(x-74,y),(x-128,y-28),(x-128,y+28)],col)
    big(im,name,sub,s-.25,d+9,430,col,150 if len(name)<11 else 118,700)
    return im
def seasons(t,s,d,t3):
    """flood clock: water, planting, harvest"""
    im=bgnavy(t);cx,cy,R=W/2,560,330;C=[((44,120,190),'WATER'),((74,160,84),'PLANTING'),((226,170,58),'HARVEST')]
    for i,(c,n) in enumerate(C):
        on=s>=t3[i];q=.35+.65*ease((s-t3[i])/.3);r=R+(16*back((s-t3[i])/.3) if on else 0);a0=-90+i*120;cv2.ellipse(im,(int(cx),int(cy)),(int(r),int(r)),0,a0+1.5,a0+118.5,tuple(int(v*q) for v in c),-1,cv2.LINE_AA)
        an=math.radians(a0+60)
        if on:put(im,txt(n,64,WHITE,5),cx+math.cos(an)*R*1.62,cy+math.sin(an)*R*.78+(0 if i!=1 else 40),.6+.4*back((s-t3[i])/.3))
    cv2.circle(im,(int(cx),int(cy)),120,(12,20,42),-1,cv2.LINE_AA);k=-90+360*clamp((s-t3[0])/(max(.1,t3[2]-t3[0]+1.2)));a=math.radians(k);line(im,(cx,cy),(cx+math.cos(a)*R*.93,cy+math.sin(a)*R*.93),WHITE,9);cv2.circle(im,(int(cx),int(cy)),18,GOLD,-1,cv2.LINE_AA);put(im,txt('1 YEAR',44,GOLD,3),cx,cy+62)
    return im
GL=dict(bird='\U0001313F',snake='\U00013193',hand='\U000130A7',water='\U00013216',eye='\U00013080',reed='\U000131CB',owl='\U00013153',ankh='\U000132F9',sun='\U000131F3',mouth='\U0001308B',house='\U00013250',foot='\U000130C0')
def carve(im,g,x,y,size,k,glow=0.):
    """hieroglyph that looks cut into the stone"""
    if k<=0:return
    t=txt(GL.get(g,g),size,WHITE,0,HI,(0,0,0));m=(t[...,0]>90).astype(np.uint8)*255;m=cv2.bitwise_and(m,t[...,3]);h,w=m.shape;x0,y0=int(x-w/2),int(y-h/2)
    m[:, int(w*clamp(k)):]=0;A=np.zeros((H,W),np.uint8);X0,Y0=max(0,x0),max(0,y0);X1,Y1=min(W,x0+w),min(H,y0+h);A[Y0:Y1,X0:X1]=m[Y0-y0:Y1-y0,X0-x0:X1-x0];A=cv2.GaussianBlur(A,(0,0),1.1)
    sh=lambda dx:cv2.warpAffine(A,np.float32([[1,0,dx],[0,1,dx]]),(W,H));over(im,(255,236,196),cv2.multiply(cv2.subtract(sh(5),A),.8));over(im,(74,46,22),cv2.multiply(A,.86));over(im,(34,18,8),cv2.multiply(cv2.subtract(A,sh(6)),.8))
    if glow>0:
        L=np.zeros_like(im);L[A>40]=(255,190,80);glowadd(im,cv2.multiply(L,glow),22,.6)
def glyphs(t,s,d,items,label=None):
    """items: (glyph, start, word)"""
    im=bgstone(s);n=len(items)
    for i,(g,o,w) in enumerate(items):
        x=W/2+(i-(n-1)/2)*min(560,1700/n);carve(im,g,x,470,430 if n<4 else 250,(s-o)/.45,max(0,1-(s-o-.3)/.9)*.8 if s>o else 0)
        if w and s>o+.1:put(im,txt(w,72,WHITE,6),x,850,.6+.4*back((s-o-.1)/.3))
    if label:low(im,*label,s-.2,d)
    return im
def box3(im,x,y,w,h,dp,col):
    """box seen slightly from above: front face base centre x,y"""
    o=dp*.45;poly(im,[(x-w/2,y),(x+w/2,y),(x+w/2,y-h),(x-w/2,y-h)],col);poly(im,[(x-w/2,y-h),(x+w/2,y-h),(x+w/2-o*.7,y-h-o),(x-w/2+o*.7,y-h-o)],tuple(min(255,int(v*1.16)) for v in col))
    for i in range(1,int(h/20)):line(im,(x-w/2,y-20*i),(x+w/2,y-20*i),tuple(int(v*.86) for v in col),1)
    line(im,(x-w/2,y),(x-w/2,y-h),tuple(int(v*.7) for v in col),2);line(im,(x+w/2,y),(x+w/2,y-h),tuple(int(v*.7) for v in col),2)
def desertbg(s,t):
    g=np.linspace(0,1,H)[:,None,None];im=np.repeat(((np.array([58,120,190])*(1-g)+np.array([250,214,160])*g)),W,1).astype(np.uint8)
    x=np.linspace(0,W,90)
    for y0,a,l,c,o in((740,34,300,(226,182,116),.0),(800,26,220,(212,164,98),2.),(860,16,400,(196,148,86),4.)):poly(im,np.r_[np.stack([x,y0+a*np.sin((x+s*8*(1+o))/l+o)],1),[[W,H],[0,H]]],c)
    return im
def steps(t,s,d,ts,label=None):
    """flat tomb, then boxes stacked on top at times ts"""
    im=desertbg(s,t);y=880;k0=back(s/.4);box3(im,W/2,y,1080,96*k0,150,(196,160,104));n=0
    for i,o in enumerate(ts):
        if s<o:continue
        n+=1;u=min(1,(s-o)/.28);yy=y-96*(i+1)-(i+1)*0-(1-ease(u))*320;w=1080-(i+1)*168;box3(im,W/2,yy-34*(i+1)*.55,w,96,130,(222,188,128))
        if .9<u<1 or 0<s-o-.28<.25:
            q=clamp(1-(s-o-.28)/.25);
            for j in range(10):cv2.circle(im,(int(W/2+(-1)**j*(w/2+20+j*7*(1-q))),int(yy-10-j*3)),int(9+12*(1-q)),(240,220,184),-1,cv2.LINE_AA) if q>.3 else 0
    im=flakes(im,t);
    if label:low(im,*label,s-.2,d)
    if n:put(im,txt(f'{n+1} STEPS',96,GOLD,7),W-330,250)
    return im
def counter(t,s,d,n,sub,pre='',img=None):
    im=img if img is not None else bgnavy(t);v=int(n*ease(s/1.3));big(im,pre+f'{v:,}',sub,s,d,470,GOLD,190);return im
def height(t,s,d):
    """who was the tallest"""
    im=desertbg(s*.4,t);y=880;sc=4.3;k=ease(s/1.1);pyr(im,560,y,980,146*sc,k);h=146*k
    x=1130;line(im,(x,y),(x,y-h*sc),WHITE,6);line(im,(x-22,y-h*sc),(x+22,y-h*sc),WHITE,6);line(im,(x-22,y),(x+22,y),WHITE,6);put(im,txt(f'{int(round(h))} m',110,GOLD,8),x+210,y-h*sc/2)
    u=ease((s-1.4)/.6)
    if u>0:
        X=1560;c=(120,140,170);hh=93*sc*u;rect(im,X-46,y-47*sc*u,X+46,y,c);poly(im,[(X-20,y-46*sc*u),(X+20,y-46*sc*u),(X+12,y-80*sc*u),(X-12,y-80*sc*u)],(110,176,160));line(im,(X+10,y-76*sc*u),(X+22,y-hh),(110,176,160),12);cv2.circle(im,(int(X),int(y-84*sc*u)),int(15*u)+1,(110,176,160),-1,cv2.LINE_AA)
        put(im,txt('Statue of Liberty',38,WHITE,4,SB),X,y+44,1,u);put(im,txt('93 m',54,WHITE,5),X,y-hh-44,1,u);put(im,txt('Great Pyramid',38,WHITE,4,SB),560,y+64,1,u)
    return im
KD=[('OLD KINGDOM',-2686,-2181,(240,190,84)),('MIDDLE KINGDOM',-2055,-1650,(112,196,140)),('NEW KINGDOM',-1550,-1069,(232,110,84))]
def kingdoms(t,s,d,upto,mark=None,note=None,sub=None):
    """the three united periods as rising blocks, with gaps. upto = how many are up already; the last one rises now"""
    im=bgnavy(t);X=lambda y:150+(y+3150)/(3150+394)*(W-300);y0=760;line(im,(X(-3150),y0),(X(394),y0),(150,168,205),5)
    for yr in(-3000,-2500,-2000,-1500,-1000,-500,1):x=X(yr);line(im,(x,y0),(x,y0+16),(150,168,205),4);put(im,txt(f'{-yr} BC' if yr<0 else 'AD 1',32,(190,204,232),2,SB),x,y0+48)
    for i,(n,a,b,c) in enumerate(KD[:upto]):
        k=1 if i<upto-1 else back(s/.6);x0,x1=X(a),X(b);h=330*k;rect(im,x0,y0-h,x1,y0-3,c,.96);rect(im,x0,y0-h,x1,y0-h+9,tuple(min(255,int(v*1.25)) for v in c),1.)
        w=n.split();[put(im,txt(q,36,(20,18,24),0,XB,c),(x0+x1)/2,y0-h/2-22+44*j,1,min(1,k)) for j,q in enumerate(w)]
        if i<upto-1:put(im,txt('RESTART',30,(150,240,170),3),(X(b)+X(KD[i+1][1]))/2+4,y0-60,.7,1) if 0 else 0
    if mark:
        a,b=mark;yr=lerp(a,b,ease((s-.2)/(d-.5)));x=X(yr);L=np.zeros_like(im);line(L,(x,y0-420),(x,y0+4),(255,210,110),5);glowadd(im,L,18);cv2.circle(im,(int(x),y0),15,WHITE,-1,cv2.LINE_AA)
    if note:put(im,txt(note,92,GOLD,7),W/2,190,.7+.3*back((s-.2)/.35),ease((s-.2)/.2)*ease((d+.1-s)/.2) if s>.2 else 0)
    if sub:put(im,txt(sub,46,WHITE,4,SB),W/2,286,1,ease((s-.5)/.3))
    return im
def cartouche(im,name,x,y,k,col=GOLD,size=96):
    f=FN(XB,size);w=f.getlength(name)/2+70;h=size*.86
    if k<=0:return
    q=.5+.5*back(k);L=np.zeros((H,W),np.uint8);a,b=int(w*q),int(h*q);r=b
    for c,o in((255,0),(0,12)):cv2.rectangle(L,(int(x-a+r),int(y-b+o)),(int(x+a-r),int(y+b-o)),c,-1);cv2.circle(L,(int(x-a+r),int(y)),r-o,c,-1,cv2.LINE_AA);cv2.circle(L,(int(x+a-r),int(y)),r-o,c,-1,cv2.LINE_AA)
    F=np.zeros((H,W),np.uint8);cv2.rectangle(F,(int(x-a+r),int(y-b)),(int(x+a-r),int(y+b)),255,-1);cv2.circle(F,(int(x-a+r),int(y)),r,255,-1);cv2.circle(F,(int(x+a-r),int(y)),r,255,-1)
    over(im,(12,16,30),cv2.multiply(F,.66*min(1,k*2)));over(im,col,cv2.multiply(L,min(1,k*2)));cv2.line(im,(int(x+a+10),int(y-b)),(int(x+a+10),int(y+b)),col,10,cv2.LINE_AA);put(im,txt(name,size,WHITE,3),x,y,q,min(1,k*2))
def cal(t,s,d):
    im=bgstone(s,11,(180,146,98),.8);k=back(s/.45);w,h=560*k,600*k;x,y=W/2,500;rect(im,x-w/2,y-h/2,x+w/2,y+h/2,(246,240,226));rect(im,x-w/2,y-h/2,x+w/2,y-h/2+150*k,(176,42,34))
    put(im,txt('AUGUST',84,WHITE,0,XB,(176,42,34)),x,y-h/2+76*k,k);put(im,txt('24',300,(24,24,34),0,XB,(246,240,226)),x,y+66*k,k);big(im,'AD 394',None,s-.6,d+1,900,GOLD,130);return im
