"""Collect public stats of YouTube channels with yt-dlp: every video's views and length, full details and transcripts of the top ones."""
import json,sys,os,subprocess,glob,re,urllib.parse
J=json.load(open(sys.argv[1]));os.makedirs('out',exist_ok=True)
def ydl(*a,timeout=600):
    r=subprocess.run(['yt-dlp','--no-warnings','--ignore-errors',*a],capture_output=True,text=True,timeout=timeout)
    if not r.stdout.strip() or r.stdout.strip()=='null':print('ERR',a[-1],r.stderr[-300:].replace('\n',' | '))
    return r.stdout
R={}
# "searches": {"label": "query"} -> most viewed long videos uploaded this month (or "period": week/year) for each query
SP={'week':'CAMSBAgDEAE%3D','month':'CAMSBAgEEAE%3D','year':'CAMSBAgFEAE%3D',
    # same, but only videos under 4 minutes (Shorts)
    'short_week':'CAMSBggDEAEYAQ%3D%3D','short_month':'CAMSBggEEAEYAQ%3D%3D','short_year':'CAMSBggFEAEYAQ%3D%3D'}
def num(t):
    m=re.match(r'([\d.,]+)\s*([KMB]?)',t.replace(',',''));
    return int(float(m.group(1))*{'':1,'K':1e3,'M':1e6,'B':1e9}[m.group(2)]) if m else None
def shorts_page(h):
    """The Shorts tab page lists view counts that yt-dlp's flat list leaves out (about the newest 48 Shorts)."""
    import urllib.request
    q=urllib.request.Request(f'https://www.youtube.com/{h}/shorts',headers={'User-Agent':'Mozilla/5.0','Accept-Language':'en-US,en;q=0.9','Cookie':'CONSENT=YES+1'})
    try:html=urllib.request.urlopen(q,timeout=60).read().decode('utf-8','ignore')
    except Exception as e:print('shortspage',h,e);return {}
    out={}
    for m in re.finditer(r'"shortsLockupViewModel":\{"entityId":"shorts-shelf-item-([\w-]{11})","accessibilityText":"(?:[^"\\]|\\.)*?, ([\d.,]+)\s*(thousand|million|billion)? views? - play Short"',html):
        out[m.group(1)]=int(float(m.group(2).replace(',',''))*{None:1,'thousand':1e3,'million':1e6,'billion':1e9}[m.group(3)])
    if not out:open(f'out/page_{h[1:]}.html','w').write(html)
    print('shortspage',h,len(out),len(html),flush=True);return out
if J.get('searches'):
    S={}
    for k,q in J['searches'].items():
        u='https://www.youtube.com/results?search_query='+urllib.parse.quote(q)+'&sp='+SP[J.get('period','month')]
        o=ydl('--flat-playlist','-J','--playlist-end',str(J.get('per',25)),u)
        try:d=json.loads(o)
        except Exception:d=None
        if not d:print('nosearch',k);continue
        S[k]=[dict(id=e.get('id'),title=e.get('title'),views=e.get('view_count'),dur=e.get('duration'),channel=e.get('channel') or e.get('uploader'),subs=e.get('channel_follower_count')) for e in d.get('entries',[]) if e]
        print(k,len(S[k]),flush=True)
    json.dump(S,open('out/searches.json','w'),indent=1,ensure_ascii=False)
for h in J.get('channels',[]):
    C={'handle':h,'tabs':{}}
    for tab in J.get('tabs',['videos','shorts']):
        o=ydl('--flat-playlist','-J',f'https://www.youtube.com/{h}/{tab}')
        try:d=json.loads(o)
        except Exception:d=None
        if not d:print('no',h,tab);continue
        C['title']=d.get('channel') or d.get('title');C['followers']=d.get('channel_follower_count');C['channel_id']=d.get('channel_id')
        C['tabs'][tab]=[dict(id=e.get('id'),title=e.get('title'),views=e.get('view_count'),dur=e.get('duration')) for e in d.get('entries',[]) if e]
        if tab=='shorts':
            P=shorts_page(h)
            for x in C['tabs'][tab]:
                if x['views'] is None:x['views']=P.get(x['id'])
        print(h,tab,len(C['tabs'][tab]),flush=True)
    # full details for the newest N and the most viewed N long videos
    v=C['tabs'].get('videos',[]);n=J.get('detail',8)
    if not n:R[h]=C;continue
    pick=list(dict.fromkeys([x['id'] for x in v[:n]]+[x['id'] for x in sorted(v,key=lambda x:-(x['views'] or 0))[:n]]))
    C['detail']=[]
    for vid in pick:
        o=ydl('-J','--skip-download',f'https://www.youtube.com/watch?v={vid}',timeout=180)
        try:d=json.loads(o)
        except Exception:d=None
        if not d:continue
        C['detail'].append({k:d.get(k) for k in('id','title','upload_date','view_count','like_count','comment_count','duration','tags','categories','description','chapters','thumbnail')})
    print(h,'details',len(C['detail']),flush=True)
    # transcripts of the top T by views
    T=J.get('subs',3)
    for x in sorted(v,key=lambda x:-(x['views'] or 0))[:T]+v[:J.get('subs_new',2)]:
        ydl('--skip-download','--write-auto-subs','--write-subs','--sub-langs','en.*,en','--sub-format','vtt','-o',f'out/sub_{x["id"]}.%(ext)s',f'https://www.youtube.com/watch?v={x["id"]}',timeout=180)
    R[h]=C
for f in glob.glob('out/sub_*.vtt'):
    t=[];last=''
    for l in open(f,encoding='utf-8',errors='ignore'):
        l=re.sub('<[^>]+>','',l).strip()
        if not l or '-->' in l or l.startswith(('WEBVTT','Kind:','Language:')) or l==last:continue
        t.append(l);last=l
    open(f[:-4].split('.')[0]+'.txt','w').write(' '.join(t))
json.dump(R,open('out/channels.json','w'),indent=1,ensure_ascii=False)
print('READY',{h:{k:len(v) for k,v in c['tabs'].items()} for h,c in R.items()})
