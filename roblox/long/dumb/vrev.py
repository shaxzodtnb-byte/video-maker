"""python3 dumb/vrev.py n -> /tmp/a/r_N.jpg: every 20th frame of Short n, 9x3 sheets"""
import sys,glob,os
from PIL import Image
n=sys.argv[1];L=sorted(glob.glob(f'dumb/out/vf{n}/*.jpg'))
L=[f for f in L if int(os.path.basename(f)[:5])%20==7]
for f in glob.glob('/tmp/a/r_*.jpg'):os.remove(f)
for k in range(0,len(L),27):
    S=Image.new('RGB',(9*220,3*391))
    for i,f in enumerate(L[k:k+27]):S.paste(Image.open(f).resize((220,391)),(i%9*220,i//9*391))
    S.save(f'/tmp/a/r_{k//27}.jpg',quality=88)
print(len(L))
