"""Search Pixabay for every query in a search file and draw the results as one picture to choose from."""
import json,sys,os,io,re,subprocess,urllib.request,urllib.error,urllib.parse
from PIL import Image,ImageDraw,ImageFont
K=os.environ.get('PIXABAY_API_KEY');J=json.load(open(sys.argv[1]));J.setdefault('queries',[])
if J['queries'] and not K:raise SystemExit('PIXABAY_API_KEY is not set: Settings > Secrets and variables > Actions')
name=os.path.splitext(os.path.basename(sys.argv[1]))[0];os.makedirs('out',exist_ok=True)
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
# public footage and pictures: NASA's visualization studio, and Wikimedia Commons (free licences only)
def svs(q):
    o=[]
    d=json.loads(get('https://svs.gsfc.nasa.gov/api/search/?'+urllib.parse.urlencode(dict(search=q,limit=40))))
    for r in d.get('results',[]):
        if len(o)>=n:break
        try:g=json.loads(get(f"https://svs.gsfc.nasa.gov/api/{r['id']}/"))
        except Exception as e:print('svs',r['id'],type(e).__name__);continue
        m=[i.get('instance') or i for x in g.get('media_groups',[]) for i in x.get('items',[])]
        m=[x for x in m if str(x.get('url','')).lower().endswith(('.mp4','.webm','.mov')) and (x.get('width') or 0)>=1280 and (x.get('width') or 0)<=3840]
        m.sort(key=lambda x:(not x['url'].endswith('.mp4'),abs((x.get('width') or 0)-1920)))
        if not m:continue
        u=m[0]['url'];L=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',u],capture_output=True,text=True,timeout=90).stdout.strip()
        try:L=float(L)
        except ValueError:continue
        o.append(dict(query=q,id=r['id'],dur=round(L,1),page=f"https://svs.gsfc.nasa.gov/{r['id']}/",by='NASA SVS',tags=g.get('title',''),url=u,size=[m[0].get('width'),m[0].get('height')],small=u,others=[x['url'] for x in m[1:9]]))
    return o
def commons(q):
    UA={'User-Agent':'video-maker/1.0 (https://github.com/shaxzodtnb-byte/video-maker)'}
    d=json.loads(get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=n*3,prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth=1920)),UA));o=[]
    for v in sorted(d.get('query',{}).get('pages',{}).values(),key=lambda v:v['index']):
        i=v['imageinfo'][0];m=i.get('extmetadata',{});c=lambda k:re.sub('<[^>]+>','',m.get(k,{}).get('value','')).strip()
        vid=i['mime'].startswith('video') or i['mime']=='application/ogg'
        if not(vid or i['mime'] in('image/jpeg','image/png','image/tiff')) or i['width']<900:continue
        o.append(dict(query=q,id=v['pageid'],dur=round(i.get('duration',0) or 0,1),page=i['descriptionurl'],by=c('Artist')[:120],licence=c('LicenseShortName'),tags=v['title'],url=i['url'] if vid else i.get('thumburl') or i['url'],size=[i['width'],i['height']],small=i['url'] if vid else i.get('thumburl')))
    return o[:n]
for kind,fn in(('svs',svs),('commons',commons)):
    for q in J.get(kind,[]):
        try:r=fn(q)
        except Exception as e:print(kind,q,type(e).__name__,e);r=[]
        print(kind,q,len(r),flush=True);R+=[dict(x,query=f'{kind}: {q}') for x in r];J['queries'].append(f'{kind}: {q}')
json.dump(R,open(f'out/{name}.json','w'),indent=1,ensure_ascii=False)
F=ImageFont.truetype('voice/Poppins-Bold.ttf',15);w,h=300,169;S=Image.new('RGB',(n*(w+6),len(J['queries'])*(2*h+50)),'#111');d=ImageDraw.Draw(S)
for r,q in enumerate(J['queries']):
    y=r*(2*h+50);d.text((6,y+2),q,font=F,fill='#ffe08a')
    for c,v in enumerate([x for x in R if x['query']==q]):
        x=c*(w+6);d.text((x+4,y+22),f"{v['id']}  {v['dur']}s {v.get('licence','')}",font=F,fill='#fff')
        for k,p in enumerate((.2,.8)):
            try:
                b=subprocess.run(['ffmpeg','-v','error','-user_agent','video-maker/1.0 (https://github.com/shaxzodtnb-byte/video-maker)','-ss',str(v['dur']*p),'-i',v['small'],'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True,timeout=60).stdout
                im=Image.open(io.BytesIO(b)).convert('RGB');im.thumbnail((w,h));S.paste(im,(x,y+44+k*h))
            except Exception as e:print('no picture',v['id'],type(e).__name__)

rh=2*h+50
for p in range(0,len(J['queries']),8):S.crop((0,p*rh,S.width,min(S.height,(p+8)*rh))).save(f'out/{name}_{p//8}.jpg',quality=85)
print('READY',len(R),'clips')
