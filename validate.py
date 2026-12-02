"""Check generated HTML, local links/assets, public PDFs, and privacy boundaries."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
from pypdf import PdfReader
from xml.etree import ElementTree
ROOT=Path(__file__).resolve().parent
class Page(HTMLParser):
 def __init__(self): super().__init__();self.ids=set();self.links=[];self.assets=[];self.h1=0;self.meta=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:
   assert a['id'] not in self.ids, a['id'];self.ids.add(a['id'])
  if tag=='h1':self.h1+=1
  if tag=='meta':self.meta.add(a.get('name',a.get('property')))
  if tag=='a':self.links.append(a.get('href',''))
  if tag in ('script','img'):self.assets.append(a.get('src',''))
  if tag=='link' and a.get('rel')=='stylesheet':self.assets.append(a.get('href',''))
pages={}
urls=[x.text for x in ElementTree.parse(ROOT/'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
paths=[ROOT/'404.html']+[ROOT/urlparse(url).path.lstrip('/')/'index.html' for url in urls]
for path in paths:
 p=Page();p.feed(path.read_text());assert p.h1==1,path
 assert {'description','viewport','og:title','og:description','og:url'}<=p.meta,path
 pages[path.resolve()]=p
for path,p in pages.items():
 for href in p.links+p.assets:
  u=urlparse(href)
  if u.scheme or u.netloc:continue
  target=ROOT/unquote(u.path.lstrip('/')) if u.path.startswith('/') else path.parent/unquote(u.path)
  if target.is_dir():target=target/'index.html'
  assert target.exists(),(path,href)
  if u.fragment and target.resolve() in pages:assert u.fragment in pages[target.resolve()].ids,(path,href)
for path in (ROOT/'assets').glob('*.pdf'):
 r=PdfReader(path);txt=''.join(p.extract_text() or '' for p in r.pages)
 assert '817-9664' not in txt and '(515)' not in txt
 assert 'student id' not in txt.lower()
 if 'Overview' in path.name:assert len(r.pages)==1
print(f'PASS: {len(pages)} pages, local navigation/assets, metadata, PDF privacy and overview length.')
