"""Search Pexels for every query in a search file and draw the results as one picture to choose from."""
import json,sys,os,io,urllib.request,urllib.parse
from PIL import Image,ImageDraw,ImageFont
K=os.environ.get('PEXELS_API_KEY')
if not K:raise SystemExit('PEXELS_API_KEY is not set: Settings > Secrets and variables > Actions')
J=json.load(open(sys.argv[1]));name=os.path.splitext(os.path.basename(sys.argv[1]))[0];os.makedirs('out',exist_ok=True)
def get(u,h={}):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0',**h}),timeout=60).read()
R=[];n=J.get('per_query',6)
for q in J['queries']:
    d=json.loads(get('https://api.pexels.com/v1/videos/search?'+urllib.parse.urlencode(dict(query=q,orientation=J.get('orientation','landscape'),per_page=n)),{'Authorization':K}))
    for v in d['videos']:
        fs=sorted([f for f in v['video_files'] if f.get('file_type')=='video/mp4' and (f.get('height') or 0)<=1200],key=lambda f:-(f.get('height') or 0))
        if fs:R.append(dict(query=q,id=v['id'],dur=v['duration'],page=v['url'],by=v['user']['name'],url=fs[0]['link'],image=v['image'],frames=[p['picture'] for p in v.get('video_pictures',[])]))
json.dump(R,open(f'out/{name}.json','w'),indent=1,ensure_ascii=False)
F=ImageFont.truetype('voice/Poppins-Bold.ttf',15);w,h=300,169;S=Image.new('RGB',(n*(w+6),len(J['queries'])*(2*h+50)),'#111');d=ImageDraw.Draw(S)
for r,q in enumerate(J['queries']):
    y=r*(2*h+50);d.text((6,y+2),q,font=F,fill='#ffe08a')
    for c,v in enumerate([x for x in R if x['query']==q]):
        fr=v['frames'] or [v['image']];x=c*(w+6);d.text((x+4,y+22),f"{v['id']}  {v['dur']}s",font=F,fill='#fff')
        for k,u in enumerate((fr[len(fr)//5],fr[len(fr)*4//5])):
            try:S.paste(Image.open(io.BytesIO(get(u))).convert('RGB').resize((w,h)),(x,y+44+k*h))
            except Exception as e:print('no picture',v['id'],e)
S.save(f'out/{name}.jpg',quality=85);print('READY',len(R),'clips')
