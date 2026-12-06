from pathlib import Path
import base64,json,sys
p=Path(__file__).resolve().parent.parent
h=(p/'index.html').read_text(); refs=json.loads((p/'assets'/'sources.json').read_text());assets={};cache={}
for name,ref in refs.items():
 if ref not in cache:
  f=p/ref
  cache[ref]='data:image/webp;base64,'+base64.b64encode(f.read_bytes()).decode()
 assets[name]=cache[ref]
for f in ('style.css','edition.css','store.css','photo.css','landing.css','supplied-photos.css','gyaru.css'):
 h=h.replace(f'<link rel="stylesheet" href="{f}">','<style>'+ (p/f).read_text()+'</style>')
loader=''';const __blobCache={};window.__ASSETS={};for(const [k,v] of Object.entries(__refs)){Object.defineProperty(window.__ASSETS,k,{enumerable:true,get(){if(!__blobCache[v]){const raw=atob(__embedded[v].split(',')[1]),bytes=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);__blobCache[v]=URL.createObjectURL(new Blob([bytes],{type:'image/webp'}));delete __embedded[v]}return __blobCache[v]}})};'''
h=h.replace('<script src="assets-map.js"></script>','<script>const __embedded='+json.dumps(cache,separators=(',',':'))+';const __refs='+json.dumps(refs,separators=(',',':'))+loader+'</script>').replace('<script src="vendor-config.js"></script>','<script>window.__fashionVendor=false;window.__BMC_SINGLE_FILE=true;</script>')
for f in ('store.js','app.js'):
 h=h.replace(f'<script defer src="{f}"></script>','');h=h.replace('</body>','<script>'+ (p/f).read_text()+'</script></body>')
out=Path(sys.argv[1]) if len(sys.argv)>1 else p.parent/'BABYMETALCLUB-Gyaru-Demo.html';out.write_text(h)
print(out,out.stat().st_size)
