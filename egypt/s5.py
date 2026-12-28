"""Wikimedia Commons categories -> public domain / CC0 / CC BY pictures only (no search engine). out/cand.json + thumbnails"""
import json,os,sys,time,urllib.request,urllib.parse,urllib.error,re
sys.path.insert(0,'egypt');from q import Q
UA={'User-Agent':'video-maker/1.0 (https://github.com/shaxzodtnb-byte/video-maker)'}
def get(u):
    for i in range(5):
        try:return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code not in(429,503):return None
            w=min(60,int(e.headers.get('retry-after') or 5));print('wait',w,flush=True);time.sleep(w)
        except Exception:time.sleep(3)
D={};os.makedirs('out',exist_ok=True)
for l in Q.split('\n'):
    k,q=l.split('|');o=[];seen=set()
    for lic in('unrestricted','attribution'):
        u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=f'{q} filetype:bitmap haslicense:{lic}',gsrnamespace=6,gsrlimit=8,prop='imageinfo',iiprop='url|extmetadata|size|mime',iiurlwidth=500));r={}
        for a_ in range(25):
            r=json.loads(get(u) or '{}')
            if 'error' not in r and ('query' in r or 'batchcomplete' in r):break
            time.sleep(4)
        for p in sorted((r.get('query',{}).get('pages',{}) or {}).values(),key=lambda p:p.get('index',0)):
            ii=p['imageinfo'][0];m=ii['extmetadata'];g=lambda z:re.sub('<[^>]+>','',(m.get(z,{}) or {}).get('value','')).strip()
            if ii['width']<900 or p['title'] in seen:continue
            seen.add(p['title']);o.append(dict(t=p['title'],u=ii['url'],th=ii.get('thumburl'),w=ii['width'],h=ii['height'],lic=g('LicenseShortName'),by=g('Artist')[:80]))
    for i,x in enumerate(o):
        b=get(x['th'])
        if b:open(f'out/th_{k}_{i}.jpg','wb').write(b)
        time.sleep(.2)
    D[k]=o;print(k,len(o),flush=True);json.dump(D,open('out/cand.json','w'))
