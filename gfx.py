"""Moving numbers, cards and charts drawn over the footage. Every element is a function of time and the beat table."""
import math,os
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
W,H=1920,1080;FD=os.environ.get('FONT_DIR','voice')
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
    a,b=p['a'],p['b'];k=inout(t,a,b,.5,.4)
    if k<=0:return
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
K=dict(stamp=stamp,wave=wave,price=price,apps=apps,lines=lines,title=title,note=note,big=big,hook=hook,ledger=ledger,month=month,notify=notify,tally=tally,bars=bars,pair=pair,shift=shift,versus=versus,pills=pills)
def draw(fr,t,T,els):
    c=Canvas()
    for e in els:
        if e['a']-.05<=t<=e['b']:K[e['k']](c,t,T,e)
    return c.mix(fr) if c.q else fr
