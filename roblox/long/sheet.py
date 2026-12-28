import sys,glob,os
from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]));n=int(sys.argv[2]) if len(sys.argv)>2 else 20;c=4
for k in range(0,len(F),n):
    G=F[k:k+n];w,h=480,270;S=Image.new('RGB',(c*w,((len(G)+c-1)//c)*h))
    for i,f in enumerate(G):
        im=Image.open(f).convert('RGB').resize((w,h));ImageDraw.Draw(im).text((6,4),os.path.basename(f)[:-4],fill=(255,0,255));S.paste(im,(i%c*w,i//c*h))
    S.save(f'out/sheet{k//n}.jpg',quality=88);print(k//n,len(G))
