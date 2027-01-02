"""3D frames -> Short: bloom, little Earth with the traveller's dot, depth and speed, captions"""
from ui import *
import glob
T=json.load(open('timing.json'))['fall'];S=T['s'];TOT=T['total'];CP=caps(S);a=[s['a']-.1 for s in S]
FD=np.load('fall.npy');TC=FD[-1,0]
def sim(m):
    s=m*60;q=min(s,2*TC-s);d=float(np.interp(q,FD[:,0],FD[:,1]));v=float(np.interp(q,FD[:,0],FD[:,2]));return (d if s<=TC else 12742-d),v
B=[('hook',0),('jump',a[1]),('fall1',a[1]+2.03),('fall2',a[1]+4.25),('crust',a[2]),('mantle1',a[3]),('mantle2',a[3]+2.05),('core1',a[4]),('core2',a[4]+2.05),('inner',a[5]),('inner2',a[5]+2.2),('float_',a[6]),('cant',a[7]),('cant2',a[7]+2.05),('up',a[8]),('pop',a[9]),('grab',a[10]),('',TOT)]
SH=[(n,round(x*FPS),round(B[i+1][1]*FPS)) for i,(n,x) in enumerate(B[:-1])]
HALF=TC/60;KT=[(a[1]+.75,0),(a[1]+2.0,.03),(6.9,.1667),(a[2],.55),(a[2]+1.5,1.41),(a[3],2.2),(a[4],12.7),(a[5],17.0),(a[5]+1.1,HALF),(a[7],HALF),(a[8],31.),(a[9],37.6),(a[9]+1.0,2*HALF),(a[10]+1.6,2*HALF),(TOT,2*HALF-(TOT-a[10]-1.6)/60)]
def minute(t):return float(np.interp(t,[k for k,_ in KT],[v for _,v in KT]))
LAY=[(1.,(86,120,70)),(.9945,(110,62,40)),(.546,(214,92,20)),(.1917,(255,214,120))]
def globe(R):
    N=2*R+40;im=np.zeros((N*3,N*3,4),np.uint8);im=Image.fromarray(im,'RGBA');d=ImageDraw.Draw(im);c=N*1.5;d.ellipse([c-(R+5)*3]*2+[c+(R+5)*3]*2,fill=(255,255,255,235))
    for q,col in LAY:d.ellipse([c-R*q*3]*2+[c+R*q*3]*2,fill=col+(255,))
    d.ellipse([c-R*3]*2+[c+R*3]*2,outline=(60,130,220,255),width=12);d.line([c,c-R*3,c,c+R*3],fill=(20,10,10,230),width=15)
    q=np.array(im.resize((N,N),Image.LANCZOS)).astype('f4')/255;return np.dstack([q[...,2::-1]*q[...,3:],q[...,3:]])
GL=globe(88)
def dot(im,x,y,r,c):
    X,Y=int(x),int(y);q=im[Y-30:Y+30,X-30:X+30];yy,xx=np.mgrid[-30:30,-30:30];d=np.hypot(xx+X-x,yy+Y-y)
    for rr,cc in((r+4,(10,10,20)),(r,c)):A=np.clip(rr-d+.5,0,1)[...,None];q[:]=q*(1-A)+A*np.array(cc[::-1],'f4')/255
def hud(im,t):
    if t<a[1]+.2:return
    k=ss(t,a[1]+.2,a[1]+.5);m=minute(t);d,v=sim(min(m,2*HALF));gx,gy=150,235
    put(im,GL,gx,gy,1,k);p=d/12742
    if k>.5:dot(im,gx,gy-88+176*p,11,(255,235,60))
    put(im,txt('SPAIN',30,WHITE,5),gx,gy-130,1,k);put(im,txt('NEW ZEALAND',30,WHITE,5),gx+8,gy+132,1,k)
    if a[9]+1.0<=t<a[10]+1.6:
        put(im,txt('SURFACE',104,WHITE,8),650,195,1,k);put(im,txt('38 minutes after the jump',46,GOLD,5),650,285,1,k);return
    dd=(d if d<6371 else 12742-d)*MI;ds=f'{dd:,.0f} miles' if dd>=10 else f'{dd:.1f} miles' if dd>=1 else f'{dd*5280:,.0f} feet'
    put(im,txt(ds,104,WHITE,8),650,195,1,k);put(im,txt('below the surface',38,(225,230,240),5),650,272,1,k);put(im,txt(f'{round(v*3600*MI,-1 if v>.05 else 0):,.0f} mph',66,GOLD,6),650,345,1,k)
MI=.621371;DIR='f3/fr';_c={}
def raw(i):
    for n,x,y in SH:
        if x<=i<y:
            p=f'{DIR}/{n}_{i-x:04d}.jpg';im=cv2.imread(p)
            if im is None:raise SystemExit('missing '+p)
            return im,n,i-x
def frame(t):
    i=min(int(round(t*FPS)),SH[-1][2]-1);im,n,f=raw(i);im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4')/255;im=np.clip(im+.35*(im-cv2.GaussianBlur(im,(0,0),1.6)),0,1)
    s=cv2.resize(im,(W//6,H//6),interpolation=cv2.INTER_AREA);hot=s*np.clip((s.max(2,keepdims=True)-.6)/.4,0,1);day=n in('jump','pop','grab')
    g=cv2.GaussianBlur(hot,(0,0),5)+.8*cv2.GaussianBlur(hot,(0,0),18);im=1-(1-im)*(1-np.clip(cv2.resize(g,(W,H))*(.06 if day else .17),0,1))
    g=im.mean(2,keepdims=True);im=np.clip(g+(im-g)*1.10,0,1);im=im+max(0,1-f/3.5)**2*.3*(i>0)
    im=np.ascontiguousarray(im.astype('f4'));hud(im,i/FPS);caption(im,CP,i/FPS,510);return im
if __name__=='__main__':
    if sys.argv[1]=='plan':print('\n'.join(f'{n} {y-x}' for n,x,y in SH))
    elif sys.argv[1]=='still':stills(frame,[float(v) for v in sys.argv[3:]],sys.argv[2],cols=6,w=345)
    else:p,q=map(int,sys.argv[1].split('/'));encode(frame,SH[-1][2]/FPS,f'out/fall2_{p}.mp4',p,q)
