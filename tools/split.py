"""Turns the single-file build into index.html plus data/*.bin, because GitHub rejects files over 100 MB.
Usage: python tools/split.py <build.html>
Files are named by content hash, so a new version only re-downloads what changed."""
import base64, hashlib, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
s = pathlib.Path(sys.argv[1]).read_text(encoding='utf8', newline='')
d = root / 'data'; d.mkdir(exist_ok=True); keep = set(); total = 0
def out(m):
    global total
    if len(m[3]) < 300_000: return m[0]
    b = base64.b64decode(m[3], validate=True); n = hashlib.sha256(b).hexdigest()[:16] + '.bin'
    if not (d / n).exists(): (d / n).write_bytes(b)
    keep.add(n); total += len(b)
    return f'<script type="text/plain" data-b="{m[1]}" data-n="{m[2]}" data-u="data/{n}" data-z="{len(b)}"></script>'
s = re.sub(r'<script type="text/plain" data-b="([^"]+)" data-n="(\d+)">([A-Za-z0-9+/=]*)</script>', out, s)
def one(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
one('async function __pak(){', '''async function __haal(e){var u=e.dataset.u,z=+e.dataset.z,p=document.querySelector('#laad p'),T=__haal;T.z=(T.z||0)+z;T.k=T.k||0;for(var t=0;;t++){var k=0;try{var a=await fetch(u);if(!a.ok)throw new Error(a.status);var r=a.body.getReader(),o=new Uint8Array(z);for(;;){var q=await r.read();if(q.done)break;o.set(q.value,k);k+=q.value.length;T.k+=q.value.length;if(p)p.textContent=T.k<T.z?'Downloaden: '+Math.floor(T.k/1e6)+' van '+Math.ceil(T.z/1e6)+' MB':'Uitpakken'}if(k!==z)throw new Error('onvolledig');return o}catch(x){T.k-=k;if(t>2){if(p)p.textContent='Downloaden mislukt. Kijk je internet na en herlaad de pagina.';throw x}await new Promise(function(f){setTimeout(f,1500*(t+1))})}}}async function __pak(){''')
one("s=e.textContent,b;e.remove();if(Uint8Array.fromBase64)", "s=e.textContent,b;e.remove();if(e.dataset.u)b=await __haal(e);else if(Uint8Array.fromBase64)")
(root / 'index.html').write_text(s, encoding='utf8', newline='')
for f in d.glob('*.bin'):
    if f.name not in keep: f.unlink()
print('index', round(len(s.encode()) / 1e6, 1), 'MB, data', round(total / 1e6, 1), 'MB in', len(keep), 'files, largest', round(max(f.stat().st_size for f in d.glob('*.bin')) / 1e6, 1))
