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
    for c in q.split(';'):
        r=json.loads(get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='categorymembers',gcmtitle='Category:'+c,gcmtype='file',gcmlimit=50 if ';' in q else 100,prop='imageinfo',iiprop='url|extmetadata|size|mime',iiurlwidth=500,iiextmetadatafilter='LicenseShortName|Artist'))) or '{}')
        for p in (r.get('query',{}).get('pages',{}) or {}).values():
            ii=(p.get('imageinfo') or [{}])[0];m=ii.get('extmetadata',{});g=lambda z:re.sub('<[^>]+>','',(m.get(z,{}) or {}).get('value','')).strip();L=g('LicenseShortName')
            if ii.get('width',0)<1000 or ii.get('mime') not in('image/jpeg','image/png','image/tiff') or not(L.startswith('CC0') or L.startswith('CC BY ') or 'ublic domain' in L or L.startswith('PD') or L=='No restrictions') or p['title'] in seen:continue
            seen.add(p['title']);o.append(dict(t=p['title'],u=ii['url'],th=ii.get('thumburl'),w=ii['width'],h=ii['height'],lic=L,by=g('Artist')[:80]))
        time.sleep(.6)
    o=sorted(o,key=lambda x:-min(x['w'],3000)*(1 if x['w']>x['h'] else .9))[:14]
    for i,x in enumerate(o):
        b=get(x['th'])
        if b:open(f'out/th_{k}_{i}.jpg','wb').write(b)
        time.sleep(.2)
    D[k]=o;print(k,len(o),flush=True);json.dump(D,open('out/cand.json','w'))
