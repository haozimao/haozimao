from pathlib import Path
from urllib.request import Request, urlopen
import re, json, os

def get(url):
    headers = {"User-Agent":"haozimao-profile"}
    if url.startswith("https://api.github.com/") and os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    return urlopen(Request(url, headers=headers), timeout=30).read().decode()

def svg(name, height, body, width=900):
    Path(f"assets/{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">{body}</svg>\n', encoding="utf8")

wave = """<defs><linearGradient id="g" x2="1" y2=".25"><stop stop-color="#7147ed"/><stop offset=".48" stop-color="#327bf3"/><stop offset="1" stop-color="#13cfbd"/></linearGradient></defs>
<g fill="url(#g)">
<path opacity=".18" d="M0 0H900V69C620 195 270 5 0 109Z"/>
<path opacity=".38" d="M0 0H900V96C575 19 245 175 0 67Z"/>
<path d="M0 0H900V55C690 160 329 -14 0 89Z"/></g>"""
svg("header",126,wave)
svg("footer",100,'<g transform="translate(900 100) scale(-1 -.79)">'+wave+'</g>')
hello = """<style>text{font:bold 34px 'Courier New',monospace;fill:#247bd8} @media(prefers-color-scheme:dark){text{fill:#59caff}}</style>"""
for i,msg in enumerate(["Hi, I'm haozi!", "Python Developer", "TCP/IP · MySQL"]):
    w = len(msg)*21
    times = [0,.15,.28,.33,1]
    times = [t+i/3 for t in times[:-1]]+[1]
    vals = [0,w,w,0,0]
    if i:
        times.insert(0,0)
        vals.insert(0,0)
    def anim(attr,offset):
        return f'<animate attributeName="{attr}" values="{";".join(str(v+offset) for v in vals)}" keyTimes="{";".join(str(round(t,5)) for t in times)}" begin="-2s" dur="12s" repeatCount="indefinite"/>'
    x = 450-w/2
    hello += f'<clipPath id="l{i}"><rect x="{x}" width="{w if not i else 0}" height="80">{anim("width",0)}</rect></clipPath><text x="{x}" y="50" textLength="{w}" lengthAdjust="spacingAndGlyphs" clip-path="url(#l{i})">{msg}</text>'
    hello += f'<rect width="3" height="37" y="20" x="{x}" fill="#19bdb5" opacity="0">{anim("x",x)}<animate attributeName="opacity" calcMode="discrete" values="0;1;1;0;0" keyTimes="0;{i/3+.001};{i/3+.324};{i/3+.33};1" begin="-2s" dur="12s" repeatCount="indefinite"/></rect>'
svg("hello",80,hello)
user = json.loads(get("https://api.github.com/users/haozimao"))
stats = """<style>text{font-family:Arial,sans-serif;text-anchor:middle;fill:#536682}.num{font-size:38px;font-weight:bold;fill:#237cdc}@media(prefers-color-scheme:dark){text{fill:#b0bfd3}.num{fill:#60cbff}}</style><path stroke="#8596af" opacity=".35" d="M320 23v64M580 23v64"/>"""
for x,label,v in [(190,"Public repositories",user["public_repos"]),(450,"Followers",user["followers"]),(710,"On GitHub since",user["created_at"][:4])]:
    stats += f'<text class="num" x="{x}" y="50">{v}</text><text x="{x}" y="82" font-size="19">{label}</text>'
svg("stats",110,stats)
html = get("https://github.com/users/haozimao/contributions")
days = re.findall(r'data-date="([0-9-]+)"[^>]*data-level="([0-4])"',html)
assert len(days)>=360
from datetime import date
start = date.fromisoformat(min(days)[0])
grid = '<style>.c0{fill:#ebeff5}@media(prefers-color-scheme:dark){.c0{fill:#202936}}</style>'
colors = ["#ebeff5","#86ebda","#32cfb7","#0eafa2","#007988"]
for d,l in sorted(days):
    n = (date.fromisoformat(d)-start).days + (start.weekday()+1)%7
    grid += f'<rect class="c{l}" x="{n//7*16+2}" y="{n%7*16+2}" width="13" height="13" rx="3" fill="{colors[int(l)]}"/>'
cols = n//7+1
path = "M0 0"+"".join(f'H{(cols-1)*16 if i%2==0 else 0}'+("v16" if i<6 else "") for i in range(7))
path += "".join(f'H{0 if i%2==0 else (cols-1)*16}'+("v-16" if i else "") for i in range(6,-1,-1))
for i in range(9,-1,-1):
    grid += f'<g><animateMotion path="{path}" begin="{-2+i*.066}s" dur="48s" repeatCount="indefinite"/><rect x="1" y="1" width="15" height="15" rx="5" fill="{"#6744ed" if i==0 else "#317ef3"}" opacity="{1-i*.08}"/>'
    if not i:
        grid+='<circle cx="5" cy="6" r="1.6" fill="white"/><circle cx="11" cy="6" r="1.6" fill="white"/>'
    grid+='</g>'
svg("snake",112,grid,cols*16)


