"""Turns the single-file build into index.html plus data/*.bin, because GitHub rejects files over 100 MB.
Usage: python tools/split.py <build.html>       the Dutch version, index.html
       python tools/split.py <build.html> en    the English version, en/index.html; all share data/
       python tools/split.py <build.html> samen the Dutch online multiplayer test, samen/index.html
The build is windows-1252 text that holds raw bytes ("=" escapes the next byte, stored + 64), so it is handled as latin-1.
GitHub Pages always serves HTML as UTF-8, so index.html is written as UTF-8 with the same characters.
Files are named by content hash, so a new version only re-downloads what changed."""
import hashlib, pathlib, re, shutil, sys
root = pathlib.Path(__file__).resolve().parent.parent
sub = sys.argv[2] if len(sys.argv) > 2 else ''; assert sub in ('', 'en', 'samen'), sub
en = sub == 'en'; page = root / sub / 'index.html'; up = '../' if sub else ''
s = pathlib.Path(sys.argv[1]).read_bytes().decode('latin-1')
d = root / 'data'; d.mkdir(exist_ok=True); keep = set(); total = 0
def raw(t): return re.sub(rb'=(.)', lambda m: bytes([(m[1][0] - 64) & 255]), t.encode('latin-1'), flags=re.S)
def out(m):
    global total
    if len(m[3]) < 300_000: return m[0]
    b = raw(m[3]); n = hashlib.sha256(b).hexdigest()[:16] + '.bin'
    if not (d / n).exists(): (d / n).write_bytes(b)
    keep.add(n); total += len(b)
    return f'<script type="text/plain" data-b="{m[1]}" data-n="{m[2]}" data-u="{up}data/{n}" data-z="{len(b)}"></script>'
s = re.sub(r'<script type="text/plain" data-b="([^"]+)" data-n="(\d+)">(.*?)</script>', out, s, flags=re.S)
def one(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
one('async function __pak(){', '''async function __haal(e){var u=e.dataset.u,z=+e.dataset.z,p=document.querySelector('#laad p'),T=__haal;T.z=(T.z||0)+z;T.k=T.k||0;for(var t=0;;t++){var k=0;try{var a=await fetch(u);if(!a.ok)throw new Error(a.status);var r=a.body.getReader(),o=new Uint8Array(z);for(;;){var q=await r.read();if(q.done)break;o.set(q.value,k);k+=q.value.length;T.k+=q.value.length;if(p)p.textContent=T.k<T.z?'Downloaden: '+Math.floor(T.k/1e6)+' van '+Math.ceil(T.z/1e6)+' MB':'Uitpakken'}if(k!==z)throw new Error('onvolledig');return o}catch(x){T.k-=k;if(t>2){if(p)p.textContent='Downloaden mislukt. Kijk je internet na en herlaad de pagina.';throw x}await new Promise(function(f){setTimeout(f,1500*(t+1))})}}}async function __pak(){''')
one('b=__ruw(s);s=null;', 'b=e.dataset.u?await __haal(e):__ruw(s);s=null;')
one('<title>', '''<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23e8b80c'/%3E%3Ccircle cx='16' cy='16' r='9' fill='none' stroke='%23141517' stroke-width='5'/%3E%3C/svg%3E">\n<title>''')
one('charset="windows-1252"', 'charset="utf-8"')
if en:
    one("'Downloaden: '", "'Downloading: '"); one("' van '+Math", "' of '+Math"); one("'Uitpakken'", "'Unpacking'"); one("'Downloaden mislukt. Kijk je internet na en herlaad de pagina.'", "'Download failed. Check your internet connection and reload the page.'")
def ch(c):  # windows-1252 the way browsers read it: the 5 undefined bytes stay control characters
    try: return bytes([c]).decode('cp1252')
    except UnicodeDecodeError: return chr(c)
s = s.translate({c: ch(c) for c in range(128, 160)})
s = s.replace('foto\u00e2\u20ac\u2122s', "foto's")  # a wrongly encoded apostrophe in the 9.2 credits
page.parent.mkdir(exist_ok=True); page.write_bytes(s.encode('utf-8'))
tiles = pathlib.Path(sys.argv[1]).resolve().parent / 'tegels'  # from version 9.2 on, map tiles sit next to the build
if tiles.is_dir(): shutil.rmtree(page.parent / 'tegels', ignore_errors=True); shutil.copytree(tiles, page.parent / 'tegels')
for q in (root / 'index.html', root / 'en' / 'index.html', root / 'samen' / 'index.html'):  # keep what the other versions still use
    if q.exists(): keep |= set(re.findall(r'data-u="(?:\.\./)?data/([0-9a-f]+\.bin)"', q.read_text('utf-8')))
for f in d.glob('*.bin'):
    if f.name not in keep: f.unlink()
print('index', round(page.stat().st_size / 1e6, 1), 'MB, data', round(total / 1e6, 1), 'MB; data/ holds', len(keep), 'files, largest', round(max(f.stat().st_size for f in d.glob('*.bin')) / 1e6, 1))
