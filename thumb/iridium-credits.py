import json, re, os, urllib.request, urllib.parse, html
S = json.load(open("story/iridium.json"))
U = []
for b in S["beats"]:
    for c in b.get("clips", []):
        if c["url"] not in U: U.append(c["url"])
H = {"User-Agent": "video-maker-credits/1.0 (github.com/shaxzodtnb-byte/video-maker)"}
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=30))
def clean(s):
    s = re.sub(r"<[^>]+>", "", s or ""); return html.unescape(re.sub(r"\s+", " ", s)).strip()
pix, wiki, nasa, bad = [], [], [], []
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
            name = urllib.parse.unquote(name)
            q = get("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=extmetadata&titles=" + urllib.parse.quote("File:" + name))
            pg = next(iter(q["query"]["pages"].values()))
            m = pg["imageinfo"][0]["extmetadata"]
            a = clean(m.get("Artist", {}).get("value")) or "unknown"
            l = clean(m.get("LicenseShortName", {}).get("value")) or "see file page"
            wiki.append(f"{name.rsplit('.',1)[0].replace('_',' ')} by {a} ({l}), Wikimedia Commons")
        elif "svs.gsfc.nasa.gov" in u:
            sid = re.search(r"/a0*(\d+)/", u).group(1)
            nasa.append(f"NASA Scientific Visualization Studio, svs.gsfc.nasa.gov/{sid}")
        else:
            bad.append(u)
    except Exception as e:
        bad.append(f"{u} {type(e).__name__}")
def uniq(x):
    o = []
    [o.append(i) for i in x if i not in o]; return o
T = "Footage credits:\n"
T += "\nPixabay:\n" + "\n".join("- " + x for x in uniq(pix))
T += "\n\nNASA:\n" + "\n".join("- " + x for x in uniq(nasa))
T += "\n\nWikimedia Commons:\n" + "\n".join("- " + x for x in uniq(wiki))
open("out/credits.txt", "w").write(T)
open("out/credits_errors.txt", "w").write("\n".join(bad))
print(T); print("ERRORS", len(bad))
