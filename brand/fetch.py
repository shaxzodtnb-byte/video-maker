"""Fetch the first large free image from Wikimedia Commons for each query in a list."""
import json,sys,os,re,urllib.request,urllib.parse
J=json.load(open(sys.argv[1]));os.makedirs('out',exist_ok=True)
UA={'User-Agent':'video-maker/1.0 (https://github.com/shaxzodtnb-byte/video-maker)'}
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
info=[]
for k,q in J['images'].items():
    d=json.loads(get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=10,prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth=2000))))
    for v in sorted(d.get('query',{}).get('pages',{}).values(),key=lambda v:v['index']):
        i=v['imageinfo'][0];m=i.get('extmetadata',{})
        if i['mime']!='image/jpeg' or i['width']<1600:continue
        open(f'out/{k}.jpg','wb').write(get(i['thumburl']))
        info.append(dict(key=k,title=v['title'],page=i['descriptionurl'],licence=re.sub('<[^>]+>','',m.get('LicenseShortName',{}).get('value','')),artist=re.sub('<[^>]+>','',m.get('Artist',{}).get('value',''))[:100]))
        print(k,v['title']);break
json.dump(info,open('out/credits.json','w'),indent=1)
