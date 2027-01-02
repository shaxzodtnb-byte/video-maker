import subprocess,concurrent.futures as c,os,cv2,numpy as np,zipfile,glob
from scipy.ndimage import label
os.makedirs('t7',exist_ok=True)
def patch(name,lo0,lo1,la0,la1,Z=7,res=.01):
    n=2**Z;tx=lambda lo:(lo+180)/360*n*256;ty=lambda la:(1-np.arcsinh(np.tan(np.radians(la)))/np.pi)/2*n*256
    x0,x1=int(tx(lo0)//256),int(tx(lo1)//256);y0,y1=int(ty(la1)//256),int(ty(la0)//256)
    def g(a):
        x,y=a;f=f't7/{x}_{y}.png'
        if not os.path.exists(f):subprocess.run(['curl','-sS','--retry','4','-o',f,f'https://elevation-tiles-prod.s3.amazonaws.com/terrarium/{Z}/{x%n}/{y}.png'],check=True)
    with c.ThreadPoolExecutor(24) as p:list(p.map(g,[(x,y) for x in range(x0,x1+1) for y in range(y0,y1+1)]))
    M=np.zeros(((y1-y0+1)*256,(x1-x0+1)*256),np.float32)
    for x in range(x0,x1+1):
        for y in range(y0,y1+1):
            i=cv2.imread(f't7/{x}_{y}.png').astype(np.float32);M[(y-y0)*256:(y-y0+1)*256,(x-x0)*256:(x-x0+1)*256]=i[...,2]*256+i[...,1]+i[...,0]/256-32768
    w=int(round((lo1-lo0)/res));h=int(round((la1-la0)/res))
    lo=lo0+(np.arange(w)+.5)*res;la=la1-(np.arange(h)+.5)*res
    E=cv2.remap(M,np.tile((tx(lo)-x0*256-.5).astype(np.float32),(h,1)),np.tile((ty(la)-y0*256-.5).astype(np.float32)[:,None],(1,w)),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    np.save(f'p_{name}.npy',E);print(name,E.shape,E.min(),E.max());return E
def conn(E,lo0,la1,a,b,res=.01):
    f=lambda p:(int((la1-p[1])/res),int((p[0]-lo0)/res))
    for d in range(0,140,5):
        L,_=label(E>-d)
        if L[f(a)]==L[f(b)]!=0:print('connected at',d);return
E=patch('sea',-14,14,46,63);conn(E,-14,63,(-1.5,52.5),(8.5,50.5))
E=patch('ber',170,210,56,73,res=.0125);conn(E,170,73,(177,66.5),(205,66),res=.0125)
E=patch('ti',-66,-34,32,54,res=.0125)
E=patch('mar',134,152,5,20);i=np.unravel_index(E.argmin(),E.shape);print('deep',134+i[1]*.01,20-i[0]*.01)
E=patch('ridge',-50,-12,12,50,res=.016)
zipfile.ZipFile('ne.zip').extractall('ne')
im=cv2.imread(glob.glob('ne/**/*.tif',recursive=True)[0]);print(im.shape);cv2.imwrite('land.png',cv2.resize(im,(8192,4096),interpolation=cv2.INTER_AREA))
