"""Search Pixabay for every query in a search file and draw the results as one picture to choose from."""
import json,sys,os,io,subprocess,urllib.request,urllib.error,urllib.parse
from PIL import Image,ImageDraw,ImageFont
K=os.environ.get('PIXABAY_API_KEY')
if not K:raise SystemExit('PIXABAY_API_KEY is not set: Settings > Secrets and variables > Actions')
J=json.load(open(sys.argv[1]));name=os.path.splitext(os.path.basename(sys.argv[1]))[0];os.makedirs('out',exist_ok=True)
def get(u,h={}):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0',**h}),timeout=60).read()
R=[];n=J.get('per_query',6);tall=J.get('orientation','landscape')=='portrait'
for q in J['queries']:
    try:d=json.loads(get('https://pixabay.com/api/videos/?'+urllib.parse.urlencode(dict(key=K,q=q[:100],video_type='film',safesearch='true',per_page=max(3,n*4)))))
    except urllib.error.HTTPError as e:raise SystemExit(f'Pixabay refused the search: HTTP {e.code}') from None
    found=[]
    for v in d['hits']:
        f=[x for x in (v['videos'].get(k) for k in ('medium','large','small')) if x and x.get('url') and x.get('size')]
        f=[x for x in f if (x['height']>x['width'])==tall]
        if f:found.append(dict(query=q,id=v['id'],dur=v['duration'],page=v['pageURL'],by=v['user'],tags=v['tags'],url=f[0]['url'],size=[f[0]['width'],f[0]['height']],small=(v['videos'].get('tiny') or f[0])['url']))
    R+=found[:n]
json.dump(R,open(f'out/{name}.json','w'),indent=1,ensure_ascii=False)
F=ImageFont.truetype('voice/Poppins-Bold.ttf',15);w,h=300,169;S=Image.new('RGB',(n*(w+6),len(J['queries'])*(2*h+50)),'#111');d=ImageDraw.Draw(S)
for r,q in enumerate(J['queries']):
    y=r*(2*h+50);d.text((6,y+2),q,font=F,fill='#ffe08a')
    for c,v in enumerate([x for x in R if x['query']==q]):
        x=c*(w+6);d.text((x+4,y+22),f"{v['id']}  {v['dur']}s",font=F,fill='#fff')
        for k,p in enumerate((.2,.8)):
            try:
                b=subprocess.run(['ffmpeg','-v','error','-ss',str(v['dur']*p),'-i',v['small'],'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True,timeout=60).stdout
                im=Image.open(io.BytesIO(b)).convert('RGB');im.thumbnail((w,h));S.paste(im,(x,y+44+k*h))
            except Exception as e:print('no picture',v['id'],type(e).__name__)

rh=2*h+50
for p in range(0,len(J['queries']),8):S.crop((0,p*rh,S.width,min(S.height,(p+8)*rh))).save(f'out/{name}_{p//8}.jpg',quality=85)
print('READY',len(R),'clips')
