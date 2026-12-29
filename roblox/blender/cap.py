from PIL import Image,ImageDraw,ImageFont
import os
F=ImageFont.truetype('/home/user/video-maker/roblox/long/font.ttf',104)
try:F.set_variation_by_axes([900])
except Exception as e:print(e)
L=[("In this town, everybody lives on a sleeping giant.",.1,2.89),("And there is only one rule.",3.01,4.22),("Never wake him up.",4.34,5.33)]
KEY={'town','giant.','one','rule.','Never','wake'};C=[]
for t,a,b in L:
    w=t.split();n=[len(x)+1.6+(2 if x[-1] in',.' else 0) for x in w];s=sum(n);q=a
    for x,k in zip(w,n):d=(b-a)*k/s;C.append((x,q,q+d));q+=d
os.makedirs('fc',exist_ok=True)
for i in range(132):
    m=Image.open(f'fr/{i:04d}.jpg').resize((1080,1920),Image.LANCZOS);t=i/24
    for x,a,b in C:
        if a<=t<b or (x==C[-1][0] and t>=a):
            d=ImageDraw.Draw(m);s=x.strip(',.').upper();d.text((540,1330),s,font=F,anchor='mm',fill='#ffd83c' if x in KEY else 'white',stroke_width=13,stroke_fill='#120c1e');break
    m.save(f'fc/{i:04d}.jpg',quality=95)
