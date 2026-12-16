"""Moving numbers, cards and charts drawn over the footage. Every element is a function of time and the beat table."""
import math,os
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
W,H=int(os.environ.get('VW',1920)),int(os.environ.get('VH',1080));FD=os.environ.get('FONT_DIR','voice')
CORAL,MINT,GOLD,INK,SOFT=(255,112,97),(104,230,168),(255,212,110),(13,18,32),(176,188,212);WHITE=(255,255,255)
@lru_cache(None)
def F(z,w='Bold'):return ImageFont.truetype(f'{FD}/Poppins-{w}.ttf',z)
cl=lambda x:max(0.,min(1.,x))
def ease(x):x=cl(x);return 1-(1-x)**3
def back(x):x=cl(x);c=1.5;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def smooth(x):x=cl(x);return x*x*(3-2*x)
@lru_cache(256)
def card(w,h,r=34,fill=(13,18,32,222),edge=(255,255,255,38),shadow=True):
    p=40;k=3;im=Image.new('RGBA',((w+2*p)*k,(h+2*p)*k),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle([p*k,p*k,(w+p)*k-1,(h+p)*k-1],r*k,fill=fill,outline=edge,width=2*k);im=im.resize((w+2*p,h+2*p),Image.LANCZOS)
    if shadow:
        s=Image.new('RGBA',im.size,(0,0,0,0));a=im.split()[3].point(lambda v:min(255,int(v*.55)));s.putalpha(a);s=s.filter(ImageFilter.GaussianBlur(14));im=Image.alpha_composite(s,im)
    return im
@lru_cache(512)
def label(t,z,col=WHITE,w='Bold',glow=True):
    f=F(z,w);b=f.getbbox(t,anchor='ls');p=26 if glow else 4;tw=int(f.getlength(t))+2*p;asc=int(z*1.05);h=int(z*1.45)+2*p
    im=Image.new('RGBA',(tw,h),(0,0,0,0))
    if glow:
        ImageDraw.Draw(im).text((p,p+asc),t,font=f,fill=(0,0,0,235),anchor='ls',stroke_width=5,stroke_fill=(0,0,0,235));im=im.filter(ImageFilter.GaussianBlur(9))
    ImageDraw.Draw(im).text((p,p+asc),t,font=f,fill=col+(255,) if len(col)==3 else col,anchor='ls');return im
class Canvas:
    """collects pieces for one frame, then mixes them into the picture"""
    def __init__(s):s.q=[]
    def put(s,im,x,y,a=1.,sc=1.,anchor='lt'):
        if a<=.004:return
        if abs(sc-1)>.002:im=im.resize((max(1,round(im.width*sc)),max(1,round(im.height*sc))),Image.BILINEAR)
        if 'c' in anchor[0]:x-=im.width/2
        if anchor[0]=='r':x-=im.width
        if anchor[1]=='m':y-=im.height/2
        s.q.append((im,round(x),round(y),a))
    def text(s,t,x,y,z,col=WHITE,a=1.,sc=1.,w='Bold',anchor='cm',glow=True):s.put(label(t,z,col,w,glow),x,y,a,sc,anchor)
    def card(s,x,y,w,h,a=1.,**k):s.put(card(int(w),int(h),**k),x-40,y-40,a)
    def mix(s,fr):
        for im,x,y,a in s.q:
            x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+im.width),min(H,y+im.height)
            if x1<=x0 or y1<=y0:continue
            n=np.asarray(im)[y0-y:y1-y,x0-x:x1-x].astype(np.float32);al=n[...,3:]*(a/255);r=fr[y0:y1,x0:x1];r[:]=(r*(1-al)+n[...,2::-1]*al+.5).astype(np.uint8)
        return fr
usd=lambda v:f'${v:,.0f}'
def run(a,b,x):return a+(b-a)*ease(x)
def clock(m):return f'12:{int(m):02d}'
# every element: (canvas, t, T) with T the beat table; returns nothing. Parameters come from the story file.
def inout(t,a,b,i=.45,o=.35):return min(ease((t-a)/i),cl((b-t)/o))
def title(c,t,T,p):
    a,b=p['a'],p['b'];k=inout(t,a,b,.5,.4);st=p.get('style','center');ac=tuple(p.get('accent',GOLD))
    if k<=0:return
    if st=='left':
        x=150+(1-ease((t-a)/.8))*-60;c.put(card(8,int(p.get('size',124)*1.25),4,ac+(255,),ac+(255,),False),x-40-30,H/2-78-40,k)
        c.text(p.get('top',''),x+10,H/2-96,32,ac,k,w='Medium',anchor='lm');c.text(p['text'],x+10,H/2-6,p.get('size',124),WHITE,k,anchor='lm');return
    if st=='band':
        c.card(-40,H/2-120,W+80,240,k*.82,r=0,fill=tuple(p.get('fill',[0,28,52]))+(215,),edge=ac+(0,),shadow=False)
        c.text(p.get('top',''),W/2,H/2-70,34,ac,k,w='Medium');c.text(p['text'],W/2+(1-ease((t-a)/.7))*80,H/2+22,p.get('size',110),WHITE,k);return
    c.text(p.get('top',''),W/2,H/2-118,34,GOLD,k,w='Medium');c.text(p['text'],W/2,H/2+4,p.get('size',124),WHITE,k,.94+.06*ease((t-a)/1.6))
    w=int(340*smooth((t-a-.2)/.9))
    if w>8:c.put(card(w,6,3,GOLD+(255,),GOLD+(255,),False),W/2-w/2-40,H/2+88,k)
def note(c,t,T,p):
    k=inout(t,p['a'],p['b']);c.text(p['text'],p.get('x',W/2),p.get('y',H-70),p.get('size',28),SOFT,k*.95,w='Medium')
def big(c,t,T,p):
    for i,(s,at) in enumerate(p['lines']):
        k=min(ease((t-at)/.4),cl((p['b']-t)/.35));col={'gold':GOLD,'mint':MINT,'coral':CORAL}.get(p.get('cols',[None]*9)[i],WHITE)
        c.text(s,W/2,p.get('y',H/2)+(i-(len(p['lines'])-1)/2)*p.get('step',130)+(1-k)*26,p.get('size',96),col,k)
def hook(c,t,T,p):
    a,b,m,e=p['a'],p['b'],p['mid'],p['end'];k=inout(t,a,b,.5,.4)
    if k<=0:return
    u=smooth((t-m)/(e-m));v=p['from']+(p['to']-p['from'])*u;c.text(clock(7*u)+' AM',W/2,H/2-150,58,SOFT if u<.02 else GOLD,k,w='Medium')
    col=tuple(int(x+(y-x)*u) for x,y in zip(WHITE,CORAL));c.text(usd(v),W/2,H/2+10,210,col,k,(.9+.1*back((t-a)/.6))*(1+.05*math.sin(math.pi*cl((t-e)/.35))))
def ledger(c,t,T,p):
    a,b=p['a'],p['b'];k=inout(t,a,b,.6,.45)
    if k<=0:return
    w,h=660,872;x=W-w-110+(1-k)*80;y=(H-h)/2;c.card(x,y,w,h,k,fill=(13,18,32,232));bal=p['start'];mi=0;hit=0
    for r in p['rows']:
        u=ease((t-r['pay'])/.7);bal-=r['amt']*u;hit=max(hit,math.sin(math.pi*cl((t-r['pay'])/.5)))
        if t>=r['tick']:mi=r['min']
    c.text(clock(mi),x+w/2,y+82,96,GOLD,k,glow=False);c.text('AM  ·  PAYDAY',x+w/2,y+150,25,SOFT,k,w='Medium',glow=False)
    col=tuple(int(q+(z-q)*hit) for q,z in zip(WHITE,CORAL));c.text(usd(bal),x+w/2,y+236,98,col,k,1+.05*hit,glow=False)
    for i,r in enumerate(p['rows']):
        g=ease((t-r['name'])/.4);yy=y+318+i*88
        if g<=0:continue
        c.put(card(w-72,72,20,(255,255,255,20),(255,255,255,0),False),x+36-40+(1-g)*50,yy-40,k*g);c.text(r['text'],x+58+(1-g)*50,yy+36,31,WHITE,k*g,w='Medium',anchor='lm',glow=False);q=back((t-r['pay'])/.4)
        if t>=r['pay']:c.text('−'+usd(r['amt']),x+w-58,yy+36,34,CORAL,k,max(.3,q),anchor='rm',glow=False)
def month(c,t,T,p):
    a,b=p['a'],p['b'];k=inout(t,a,b,.5,.4)
    if k<=0:return
    s=176;g=18;x0=(W-7*s-6*g)/2;y0=250
    c.text(p['head'],W/2,150,54,WHITE,k)
    for i in range(14):
        u=back((t-a-.15-i*.09)/.4);x=x0+i%7*(s+g);y=y0+i//7*(s+g)
        if t<a+.15+i*.09:continue
        c.put(card(s,s,26,(13,18,32,214)),x+s/2,y+s/2,k,max(.2,u),'cm');c.text(f'Day {i+1}',x+s/2,y+46,25,SOFT,k,w='Medium',glow=False)
        v=ease((t-p['show']-i*.05)/.35)
        if v>0:c.text(p['each'],x+s/2,y+104,39,GOLD,k*v,glow=False)
    v=ease((t-p['show']-.5)/.5);c.text(p['sum'],W/2,y0+2*s+g+110,60,GOLD,k*v)
def notify(c,t,T,p):
    k=inout(t,p['a'],p['b'],.01,.35)
    if t<p['a']:return
    u=back((t-p['a'])/.55);w,h=820,150;x=(W-w)/2;y=-190+u*270;c.card(x,y,w,h,k,fill=(245,247,252,240));c.put(card(86,86,24,MINT[:2]+(150,255),(0,0,0,0),False),x+32-40,y+32-40,k);c.text('$',x+75,y+75,50,INK,k,glow=False)
    c.text(p['head'],x+146,y+54,36,INK,k,anchor='lm',glow=False);c.text(p['text'],x+146,y+102,29,(88,98,122),k,w='Medium',anchor='lm',glow=False)
def tally(c,t,T,p):
    k=inout(t,p['a'],p['b'],.5,.4)
    if k<=0:return
    bal=p['start'];hit=0;x=110;y=H-300
    for r in p['rows']:bal-=r['amt']*ease((t-r['pay'])/.6);hit=max(hit,math.sin(math.pi*cl((t-r['pay'])/.5)))
    c.card(x,y,500,190,k);c.text(p['label'],x+36,y+48,27,SOFT,k,w='Medium',anchor='lm',glow=False);col=tuple(int(q+(z-q)*hit) for q,z in zip(WHITE,CORAL));c.text(usd(bal),x+32,y+122,92,col,k,anchor='lm',glow=False)
    for r in p['rows']:
        if t>=r['pay']:
            u=(t-r['pay'])/1.9
            if u<1:yy=y-30-ease(u)*70;al=k*(1-smooth((u-.6)/.4));z=max(.3,back((t-r['pay'])/.35));c.put(card(250,104,52,CORAL+(255,),(0,0,0,0)),x+165,yy,al,z,'cm');c.text('−'+usd(r['amt']),x+165,yy,62,WHITE,al,z,glow=False)
    v=ease((t-p['last'])/.5)
    if v>0:c.text(p['tail'],x+545,y+120,50,GOLD,k*v,anchor='lm')
def bars(c,t,T,p):
    k=inout(t,p['a'],p['b'],.5,.4)
    if k<=0:return
    x,y,w,h=W/2-520,130,1040,800;c.card(x,y,w,h,k,fill=(13,18,32,226));c.text(p['head'],W/2,y+84,48,WHITE,k,glow=False);base=y+h-150
    for i,(n,v,col) in enumerate((('A normal day',300,(120,136,170)),('Payday',300*1.25,GOLD))):
        u=ease((t-p['show']-i*.35)/.9);bh=int(v*u);bx=W/2-290+i*320
        if bh>30:c.put(card(260,bh,22,tuple(col)+(255,),(0,0,0,0),False),bx-40,base-bh-40,k)
        c.text(n,bx+130,base+46,34,SOFT if i==0 else WHITE,k,w='Medium',glow=False)
    u=back((t-p['show']-1.1)/.45)
    if t>p['show']+1.1:c.text('over +25%',W/2+160,base-375-56,58,MINT,k,max(.3,u),glow=False)
    c.text(p['src'],W/2,y+h-38,24,SOFT,k,w='Medium',glow=False)
def pair(c,t,T,p):
    for i,r in enumerate(p['rows']):
        if t<r['at']:continue
        k=min(ease((t-r['at'])/.4),cl((p['b']-t)/.35));u=back((t-r['at'])/.5);w=470;x=W/2-w-30+i*(w+60);y=H-330;col={'coral':CORAL,'mint':MINT,'gray':SOFT}[r['col']]
        c.card(x,y+(1-u)*40,w,210,k);c.text(r['head'],x+w/2,y+52+(1-u)*40,30,SOFT,k,w='Medium',glow=False);c.text(r['val'],x+w/2,y+134+(1-u)*40,100,col,k,glow=False)
def shift(c,t,T,p):
    k=inout(t,p['a'],p['b'],.5,.4)
    if k<=0:return
    cw,bh,g=560,86,12;X=[W/2-cw-70,W/2+70];y=110;h=860
    for i in(0,1):c.card(X[i],y,cw,h,k,fill=(13,18,32,218));c.text(p['heads'][i],X[i]+cw/2,y+62,40,WHITE,k,glow=False)
    stay=[r for r in p['rows'] if not r.get('move')];mv=[r for r in p['rows'] if r.get('move')];u=smooth((t-p['go'])/1.) if p.get('go') else 0
    for i,r in enumerate(p['rows']):
        s=p['show']+i*.14
        if t<s and not p.get('go'):continue
        e=1 if p.get('go') else back((t-s)/.4);y0=y+h-40-(i+1)*(bh+g)
        if r.get('move'):x=X[0]+(X[1]-X[0])*u;yy=y0+((y+h-40-(mv.index(r)+1)*(bh+g))-y0)*u-math.sin(math.pi*u)*60
        else:x=X[0];yy=y0+((y+h-40-(stay.index(r)+1)*(bh+g))-y0)*u
        col=MINT if r.get('move') and p.get('go') else (74,88,124);tx=INK if r.get('move') and p.get('go') else WHITE
        c.put(card(cw-64,bh,20,tuple(col)+(255,),(0,0,0,0),False),x+cw/2,yy+bh/2,k,max(.2,e),'cm');c.text(r['text'],x+60,yy+bh/2,32,tx,k,w='Medium',anchor='lm',glow=False);c.text(usd(r['amt']),x+cw-60,yy+bh/2,34,tx,k,anchor='rm',glow=False)
    if not p.get('go') and t>p['quiet']:c.text('almost quiet',X[1]+cw/2,y+h/2,46,SOFT,k*ease((t-p['quiet'])/.5),w='Medium',glow=False)
def versus(c,t,T,p):
    k=inout(t,p['a'],p['b'],.5,.4)
    if k<=0:return
    c.text('12:07 AM',W/2,170,64,GOLD,k,w='Medium');q=ease((t-p['show'])/.6);x1=W/2-430*q
    c.text(usd(p['old']),x1,H/2,190-0,SOFT if q>0 else WHITE,k*(1-.35*q),1-.22*q)
    v=ease((t-p['old_at']-1.2)/.5) if t>p['old_at'] else 0
    if q>0:
        lw=int(400*q);c.put(card(max(lw,12),8,4,CORAL+(255,),(0,0,0,0),False),x1-lw/2-40,H/2-4-40,k*q);n=p['old']+(p['new']-p['old'])*ease((t-p['show'])/1.3);c.text(usd(n),W/2+330,H/2,250,MINT,k*q,max(.5,back((t-p['show'])/.6)))
    c.text(p['tail'],W/2,H-190,46,WHITE,k*ease((t-p['show']-1.3)/.5),w='Medium')
def pills(c,t,T,p):
    w,g=360,40;n=len(p['rows']);x0=(W-n*w-(n-1)*g)/2
    for i,(s,at) in enumerate(p['rows']):
        if t<at:continue
        u=back((t-at)/.45);k=cl((p['b']-t)/.4);x=x0+i*(w+g)+w/2;c.put(card(w,124,62,GOLD+(255,),(0,0,0,0)),x,p.get('y',700),k,max(.2,u),'cm');c.text(s,x,p.get('y',700),50,INK,k,max(.2,u),glow=False)
def stamp(c,t,T,p):
    k=inout(t,p['a'],p['b'],.35,.35)
    if k>0:c.text(p['text'],110-26+(1-k)*-30,120,86,GOLD,k,anchor='lm')
def wave(c,t,T,p):
    k=inout(t,p['a'],p['b'],.4,.4)
    if k<=0:return
    amp=.05
    for h,gn in p['hits']:
        u=t-h
        if 0<=u<1.4:amp=max(amp,gn*min(1,u/.06)*math.exp(-max(0,u-.45)*4.5))
    n=61;w=10;g=12;x0=(W-n*(w+g)+g)/2;yb=p.get('y',H-210);col=CORAL if amp>.12 else SOFT
    for i in range(n):
        e=math.exp(-((i-n/2)/15)**2);r=.25+.75*((math.sin(i*12.9898+math.floor(t*20)*78.233)*43758.5453)%1);hh=int(8+230*amp*e*r)
        c.put(card(w,max(10,hh//6*6),5,tuple(col)+(255,),(0,0,0,0),False),x0+i*(w+g)-40,yb-max(10,hh//6*6)/2-40,k)
def price(c,t,T,p):
    k=inout(t,p['a'],p['b'],.45,.4)
    if k<=0:return
    u=ease((t-p['go'])/1.1);v=p['old']+(p['new']-p['old'])*u;col=tuple(int(x+(y-x)*u) for x,y in zip(WHITE,CORAL));c.text(p['head'],W/2,H/2-170,48,SOFT,k,w='Medium');c.text(usd(v),W/2,H/2,230,col,k,1+.05*math.sin(math.pi*cl((t-p['go']-.9)/.35)))
    if p.get('tail'):c.text(p['tail'],W/2,H/2+190,46,GOLD,k*ease((t-p['go']-1.3)/.5),w='Medium')
def apps(c,t,T,p):
    k=inout(t,p['a'],p['b'],.5,.4)
    if k<=0:return
    s=230;g=70;x0=(W-3*s-2*g)/2;y=H/2-s/2-20;u=smooth((t-p['move'])/.8);it=(('Bank',(58,120,255)),('Weather',(255,190,70)),('Music',(236,84,150)))
    for i,(n,col) in enumerate(it):
        x=x0+i*(s+g);dim=1-(.55*u if i==0 else 0);c.put(card(s,s,54,tuple(col)+(255,),(255,255,255,40)),x-40,y-40,k*dim);cx,cy=x+s/2,y+s/2
        if i==0:c.text('$',cx,cy,140,WHITE,k*dim,glow=False)
        if i==1:
            for a in range(8):c.put(card(16,16,8,(255,255,255,255),(0,0,0,0),False),cx+78*math.cos(a*math.pi/4)-48,cy+78*math.sin(a*math.pi/4)-48,k)
            c.put(card(96,96,48,(255,255,255,255),(0,0,0,0),False),cx-88,cy-88,k)
        if i==2:
            for j,hh in enumerate((60,110,80)):c.put(card(24,hh,12,(255,255,255,255),(0,0,0,0),False),cx-58+j*44-40,cy-hh/2-40,k)
        c.text(n,cx,y+s+54,40,WHITE,k*dim,w='Medium')
    rx=x0+s/2+(s+g)*u;pr=1-.12*math.sin(math.pi*cl((t-p['move']-.95)/.3));r=ease((t-p['a']-.3)/.4);c.put(card(120,120,60,(255,255,255,90),(255,255,255,255)),rx,y+s*.78,k*r,pr,'cm')
def lines(c,t,T,p):
    k=inout(t,p['a'],p['b'],.5,.4)
    if k<=0:return
    x,y,w,h=W/2-640,110,1280,850;c.card(x,y,w,h,k,fill=(13,18,32,228));c.text(p['head'],W/2,y+78,46,WHITE,k,glow=False);X0,X1,Y0,Y1=x+110,x+w-110,y+190,y+h-150;u=smooth((t-p['draw'])/max(.5,p['go']-p['draw']))
    f1=lambda q:.12+.62*smooth(q);f2=lambda q:.26+.64*smooth(q*1.04);N=90
    for fn,col,n in((f1,(120,170,255),'Money in the account'),(f2,GOLD,'How often we look')):
        m=max(1,int(N*u));pts=[(X0+(X1-X0)*i/N,Y0+(Y1-Y0)*fn(i/N)) for i in range(m+1)];im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);q=[(a-x,b-y) for a,b in pts];d.line(q,fill=tuple(col)+(255,),width=12,joint='curve')
        for a,b in(q[0],q[-1]):d.ellipse([a-13,b-13,a+13,b+13],fill=tuple(col)+(255,))
        c.put(im,x,y,k)
    c.put(card(26,26,13,(120,170,255,255),(0,0,0,0),False),x+650-53,y+178-53,k);c.text('Money in the account',x+680,y+178,34,WHITE,k,w='Medium',anchor='lm',glow=False);c.put(card(26,26,13,GOLD+(255,),(0,0,0,0),False),x+650-53,y+238-53,k);c.text('How often we look',x+680,y+238,34,WHITE,k,w='Medium',anchor='lm',glow=False)
    c.text(p['src'],W/2,y+h-52,25,SOFT,k,w='Medium',glow=False)
def cap(c,t,T,p):
    # where a picture comes from, small, bottom left
    k=inout(t,p['a'],p['b'],.5,.3)
    if k<=0:return
    y0=270-H if p.get('top') else 0;cw=max(F(35,'Medium').getlength(p['text']),F(27,'Medium').getlength(p.get('sub','')))+80;c.card(60,H-(170 if p.get('sub') else 160)+y0,cw,104 if p.get('sub') else 68,k*.85,r=14,fill=(8,10,16,150),edge=(255,255,255,0),shadow=False)
    c.put(card(6,74 if p.get('sub') else 38,2,GOLD+(255,),GOLD+(255,),False),84-40,H-(152 if p.get('sub') else 146)-40+y0,k);c.text(p['text'],108-26,H-128+y0,35,WHITE,k,w='Medium',anchor='lm')
    if p.get('sub'):c.text(p['sub'],108-26,H-86+y0,27,(214,222,236),k,w='Medium',anchor='lm')
def signal(c,t,T,p):
    # a phone's status line, very large: four bars that drop out
    k=inout(t,p['a'],p['b'],.35,.3)
    if k<=0:return
    n=4-sum(t>=p['go']+i*.32 for i in range(4));x=W/2-190;y=H/2+70
    for i in range(4):
        h=70+i*56;on=i<n;c.put(card(70,h,14,(255,255,255,255) if on else (255,255,255,46),(0,0,0,0),on),x+i*100-40,y-h-40,k)
    c.text('No Service',W/2,y+90,74,CORAL,k*ease((t-p['go']-1.15)/.25))
@lru_cache(None)
def streets():
    r=np.random.RandomState(4);S=2200;im=Image.new('RGB',(S,S),(232,234,230));d=ImageDraw.Draw(im)
    d.polygon([(0,1500),(700,1380),(1300,1620),(2200,1500),(2200,1760),(1300,1880),(700,1640),(0,1760)],fill=(170,206,226))
    for _ in range(9):x,y=r.randint(0,S,2);d.rectangle([x,y,x+r.randint(160,330),y+r.randint(140,260)],fill=(200,224,190))
    for i in range(0,S,170):
        for q,w in(((200,203,206),34),((255,255,255),26)):d.line([(i,0),(i+120,S)],fill=q,width=w);d.line([(0,i),(S,i-90)],fill=q,width=w)
    for q,w in(((222,170,70),74),((255,212,120),60)):d.line([(-50,1250),(700,1120),(1500,900),(2250,820)],fill=q,width=w,joint='curve')
    return im
def nav(c,t,T,p):
    # a map whose blue dot loses its place
    k=inout(t,p['a'],p['b'],.35,.3)
    if k<=0:return
    w,h=1180,700;J=[(1100,1000),(1100,1000),(1420,760),(860,1290),(1500,1180),(700,820),(1230,620),(980,1400)];u=max(0,(t-p['go'])/.42);i=int(u);f=smooth(min(1,(u-i)*3.2));a=J[min(i,7)] if u>0 else J[0];b=J[min(i+1,7)] if u>0 else J[0];dx,dy=a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f
    cx,cy=1100+(dx-1100)*.35,1000+(dy-1000)*.35;m=streets().crop((int(cx-w/2),int(cy-h/2),int(cx-w/2)+w,int(cy-h/2)+h));d=ImageDraw.Draw(m,'RGBA');x,y=dx-cx+w/2,dy-cy+h/2
    R=46+(90*min(1,u/3) if u>0 else 0)+8*math.sin(t*5);d.ellipse([x-R,y-R,x+R,y+R],fill=(40,120,255,58));d.ellipse([x-25,y-25,x+25,y+25],fill=(255,255,255,255));d.ellipse([x-18,y-18,x+18,y+18],fill=(30,112,250,255))
    m=m.convert('RGBA');mk=Image.new('L',(w,h),0);ImageDraw.Draw(mk).rounded_rectangle([0,0,w-1,h-1],44,fill=255);m.putalpha(mk);X=(W-w)/2;Y=(H-h)/2;c.card(X,Y,w,h,k,r=44);c.put(m,X,Y,k)
    if u>1:
        q=ease((u-1)/.6);c.put(card(560,84,42,(24,28,38,238),(0,0,0,0)),W/2,Y+74,k*q,1,'cm');c.text('GPS signal lost',W/2,Y+74,38,WHITE,k*q,w='Medium',glow=False)
def dots(c,t,T,p):
    # 49 satellites, 38 of them go out
    k=inout(t,p['a'],p['b'],.5,.4)
    if k<=0:return
    g=104;x0=W/2-470-3*g;y0=H/2-3*g;o=np.random.RandomState(11).permutation(49);out=0
    for i in range(49):
        r=int(np.where(o==i)[0][0]);x,y=x0+i%7*g,y0+i//7*g;s=ease((t-p['a']-i*.018)/.3)
        if r<38:
            v=cl((t-p['go']-r*.045)/.5);out+=v>0
        else:v=0
        if v<=0:c.put(card(44,44,22,(236,242,255,255),(0,0,0,0)),x,y,k*s,1,'cm')
        elif v<1:c.put(card(44,44,22,(255,int(190-110*v),int(120-90*v),255),(0,0,0,0)),x,y+60*v*v,k*(1-v),1+.4*v,'cm')
        c.put(card(44,44,22,(255,255,255,18),(255,255,255,60),False),x,y,k*s*(v>0),1,'cm')
    c.text(str(out) if t>=p['go'] else '49',W/2+330,H/2-40,300,CORAL if t>=p['go'] else WHITE,k);c.text('of 49 lost' if t>=p['go'] else 'satellites launched',W/2+330,H/2+140,52,WHITE,k,w='Medium')
def figure(c,t,T,p):
    # one large figure with a line under it
    k=inout(t,p['a'],p['b'],.45,.35)
    if k<=0:return
    x=p.get('x',W/2);y=p.get('y',H/2);v=p.get('to')
    s=p['text'] if v is None else p['text'].replace('#',(f"{p.get('from',0)+(v-p.get('from',0))*ease((t-p['a'])/p.get('d',1.2)):.{p.get('dec',0)}f}"));c.text(s,x,y,p.get('size',190),WHITE,k,.97+.03*ease((t-p['a'])/1.5));c.text(p['sub'],x,y+p.get('size',190)*.72,46,GOLD,k*ease((t-p['a']-.3)/.5),w='Medium')
def word(c,t,T,p):
    k=inout(t,p['a'],p['b'],.18,.12)
    if k>0:c.text(p['text'],W/2,H-170,92,WHITE,k)
def five(c,t,T,p):
    # five empty lines to fill in
    k=inout(t,p['a'],p['b'],.5,.4)
    if k<=0:return
    x=W/2-430;c.text(p['head'],W/2,200,62,GOLD,k)
    for i in range(5):
        u=ease((t-p['go']-i*.28)/.45);y=330+i*122
        if u<=0:continue
        c.text(str(i+1),x,y,76,WHITE,k*u);w=int(740*u)
        c.put(card(max(8,w),5,2,(255,255,255,200),(255,255,255,200),False),x+90-40,y+34-40,k)
def wrap(t,z,w,maxw):
    f=F(z,w);L=[];cur=''
    for x in t.split():
        u=(cur+' '+x).strip()
        if f.getlength(u)<=maxw or not cur:cur=u
        else:L.append(cur);cur=x
    return L+[cur]
SUBS=dict(card=dict(size=40,w='Medium',col=WHITE,glow=False,bg=(8,10,16,205),case=None),bold=dict(size=56,w='Bold',col=WHITE,glow=True,bg=None,case='upper'),left=dict(size=38,w='Medium',col=(236,240,248),glow=True,bg=None,case=None),tint=dict(size=44,w='Bold',col=(20,24,40),glow=False,bg=(255,212,110,235),case=None),mint=dict(size=42,w='Medium',col=(8,16,12),glow=False,bg=(104,230,168,225),case=None))
def sub(c,t,T,p):
    k=inout(t,p['a'],p['b'],.14,.12)
    if k<=0:return
    s=SUBS[p.get('style','card')];z=p.get('size',s['size']);txt=p['text'].upper() if s['case']=='upper' else p['text'];L=wrap(txt,z,s['w'],p.get('maxw',1500));lh=int(z*1.4);yb=p.get('y',H-80);y0=yb-(len(L)-1)*lh;left=p.get('style')=='left';wd=max(F(z,s['w']).getlength(x) for x in L)
    if s['bg']:c.card(W/2-wd/2-34,y0-z*.82,wd+68,(len(L)-1)*lh+z*1.6,k,r=18,fill=s['bg'],edge=(255,255,255,0),shadow=False)
    if left:c.put(card(6,int((len(L)-1)*lh+z*1.3),3,GOLD+(255,),GOLD+(255,),False),110-40-24,y0-z*.65-40,k)
    for i,x in enumerate(L):
        if left:c.text(x,110,y0+i*lh,z,s['col'],k,w=s['w'],anchor='lm',glow=s['glow'])
        else:c.text(x,W/2,y0+i*lh,z,s['col'],k,w=s['w'],anchor='cm',glow=s['glow'])
K=dict(sub=sub,cap=cap,signal=signal,nav=nav,dots=dots,figure=figure,word=word,five=five,stamp=stamp,wave=wave,price=price,apps=apps,lines=lines,title=title,note=note,big=big,hook=hook,ledger=ledger,month=month,notify=notify,tally=tally,bars=bars,pair=pair,shift=shift,versus=versus,pills=pills)
def draw(fr,t,T,els):
    c=Canvas()
    for e in els:
        if e['a']-.05<=t<=e['b']:K[e['k']](c,t,T,e)
    return c.mix(fr) if c.q else fr
