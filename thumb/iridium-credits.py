import json, re, os, time, urllib.request, urllib.parse, html
S = json.load(open("story/iridium.json"))
U = []
for b in S["beats"]:
    for c in b.get("clips", []):
        if c["url"] not in U: U.append(c["url"])
H = {"User-Agent": "video-maker-credits/1.0 (github.com/shaxzodtnb-byte/video-maker)"}
def get(u):
    for k in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=30))
        except Exception as e: err = e; time.sleep(5 * (k + 1))
    raise err
def clean(s):
    s = re.sub(r"<[^>]+>", "", s or ""); return html.unescape(re.sub(r"\s+", " ", s)).strip()
pix, wnames, nasa, bad = [], [], [], []
K = os.environ.get("PIXABAY_API_KEY", "")
for u in U:
    try:
        if "pixabay.com" in u:
            vid = re.search(r"/(\d+)(?:-\d+)?_medium", u).group(1)
            h = get(f"https://pixabay.com/api/videos/?key={K}&id={vid}")["hits"][0]
            pix.append(f"{h['user']} (Pixabay, video {vid})")
        elif "wikimedia.org" in u:
            p = urllib.parse.urlparse(u).path.split("/")
            name = p[p.index("thumb") + 3] if "thumb" in p else p[-1]
            wnames.append(urllib.parse.unquote(name).replace("_", " "))
        elif "svs.gsfc.nasa.gov" in u:
            sid = int(re.findall(r"/a(\d{6})/", u)[-1])
            nasa.append(f"NASA Scientific Visualization Studio, svs.gsfc.nasa.gov/{sid}")
        else: bad.append(u)
    except Exception as e: bad.append(f"{u} {type(e).__name__}")
wiki = []
for i in range(0, len(wnames), 20):
    part = wnames[i:i+20]
    q = get("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=extmetadata&titles=" + urllib.parse.quote("|".join("File:" + n for n in part)))
    Q = q["query"]; norm = {x["to"]: x["from"] for x in Q.get("normalized", [])}
    got = {}
    for pg in Q["pages"].values():
        try:
            m = pg["imageinfo"][0]["extmetadata"]
            got[pg["title"]] = (clean(m.get("Artist", {}).get("value")) or "unknown", clean(m.get("LicenseShortName", {}).get("value")) or "see file page")
        except Exception: bad.append("wiki " + pg.get("title", "?"))
    for n in part:
        t = "File:" + n
        a = got.get(t) or next((v for k, v in got.items() if norm.get(k) == t or k.lower() == t.lower()), None)
        if a: wiki.append(f"{n.rsplit('.',1)[0]} by {a[0]} ({a[1]})")
        else: bad.append("wiki missing " + n)
    time.sleep(2)
def uniq(x):
    o = []; [o.append(i) for i in x if i not in o]; return o
T = "Footage credits:\n"
T += "\nPixabay:\n" + "\n".join("- " + x for x in uniq(pix))
T += "\n\nNASA:\n" + "\n".join("- " + x for x in uniq(nasa))
T += "\n\nWikimedia Commons:\n" + "\n".join("- " + x for x in uniq(wiki))
open("out/credits.txt", "w").write(T)
open("out/credits_errors.txt", "w").write("\n".join(bad))
print(T); print("ERRORS", len(bad))
