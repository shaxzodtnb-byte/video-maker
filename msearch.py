import json,sys,os,urllib.request,urllib.parse,subprocess
J=json.load(open(sys.argv[1]));os.makedirs('out',exist_ok=True)
API='https://commons.wikimedia.org/w/api.php'
UA={'User-Agent':'video-maker/1.0 (github shaxzodtnb-byte)'}
def q(p):
    return json.load(urllib.request.urlopen(urllib.request.Request(API+'?'+urllib.parse.urlencode(p),headers=UA),timeout=60))
res=[];seen=set()
for s in J['queries']:
    try:
        r=q(dict(action='query',format='json',generator='search',gsrsearch=s+' filetype:audio',gsrnamespace=6,gsrlimit=J.get('n',8),prop='imageinfo',iiprop='url|extmetadata|size|mediatype'))
    except Exception as e:print('ERR',s,e);continue
    for p in (r.get('query',{}).get('pages',{}) or {}).values():
        ii=p.get('imageinfo',[{}])[0];m=ii.get('extmetadata',{})
        if p['title'] in seen:continue
        seen.add(p['title'])
        g=lambda k:(m.get(k,{}) or {}).get('value','')
        res.append(dict(q=s,title=p['title'],url=ii.get('url'),lic=g('LicenseShortName'),artist=g('Artist')[:120],dur=ii.get('duration'),size=ii.get('size')))
json.dump(res,open('out/music.json','w'),indent=1)
for x in res:print(x['lic'],'|',x['dur'],'|',x['title'][:90])
# download picks
for i,u in enumerate(J.get('get',[])):
    subprocess.run(['curl','-sL','-A',UA['User-Agent'],'-o',f'out/m{i}'+os.path.splitext(u)[1],u])
