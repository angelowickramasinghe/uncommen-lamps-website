"""Create a portable preview and a source handoff without browser/session data."""
from pathlib import Path
import base64,json,re,zipfile,mimetypes
root=Path(__file__).resolve().parent
dist=root/'dist'
html=(dist/'index.html').read_text()
css=(dist/'style.css').read_text()
js=(dist/'app.js').read_text()
html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+css+'</style>')
html=html.replace('<script src="app.js" defer></script>','<script>'+js+'</script>')
# Catalogue data is above the script. Inline scripts execute before body markup,
# so defer startup until the complete document has been parsed.
html=html.replace('<script>'+js+'</script>','<script>document.addEventListener("DOMContentLoaded",function(){\n'+js+'\n});</script>')
for f in sorted((dist/'assets').iterdir()):
 mime=mimetypes.guess_type(f.name)[0] or 'application/octet-stream'
 data='data:'+mime+';base64,'+base64.b64encode(f.read_bytes()).decode()
 html=html.replace('assets/'+f.name,data)
icon='data:image/svg+xml;base64,'+base64.b64encode((dist/'favicon.svg').read_bytes()).decode()
html=html.replace('href="favicon.svg"','href="'+icon+'"')
preview=root/'UNCOMMEN-LAMPS-Preview.html'
preview.write_text(html)
assert not re.search(r'(?:src|href)="(?:assets/|style.css|app.js|favicon.svg)',html)
assert 'data:image/webp;base64,' in html
readme=root/'START-HERE.txt'
readme.write_text('UNCOMMEN LAMPS.lk\n\n1. Open UNCOMMEN-LAMPS-Preview.html in Safari or Chrome.\n   It contains the complete website, 100 catalogue entries across 10 style categories, the logo and included product images. The Tripod & Shelf floor lamp photo needs internet.\n\n2. Editable website files are in dist/. Editing and expansion instructions are in README.md.\n\n3. This is a working catalogue preview, not a live checkout. The .lk domain is not registered or connected by this package.\n\n4. Each design links to its original MakerWorld model. Commercial/image permissions and Ender 3 V3 SE production tests are still pending.\n\n5. Saved favourites and selections stay in the browser. Downloading a selection does not send an inquiry.\n')
archive=root.parent/'UNCOMMEN-LAMPS-Website.zip'
include=[preview,readme,root/'README.md',root/'model-research.json',root/'build.mjs',root/'package.py',root/'CATALOGUE-CATEGORIES.csv']+list(dist.rglob('*'))
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for f in include:
  if f.is_file():z.write(f,'UNCOMMEN-LAMPS/'+str(f.relative_to(root)))
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
print('Created',archive.name,archive.stat().st_size,'bytes')
print('Standalone preview',preview.stat().st_size,'bytes')
