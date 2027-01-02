"""Validate the canonical HTML pages without overwriting enriched articles."""
from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
import json
from urllib.parse import urlparse
root=Path(__file__).resolve().parents[1]
base="https://media.momentum-habits.com/"
class Page(HTMLParser):
    def __init__(self):
        super().__init__();self.h1=0;self.refs=0;self.links=[];self.images=[];self.canonical=None;self.schema=False;self.ld=None;self.ids=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        if tag=='h1':self.h1+=1
        if tag=='aside' and a.get('class')=='article-references':self.refs+=1
        if tag=='a' and 'href' in a:self.links.append(a['href'])
        if tag=='img':self.images.append(a['src'])
        if tag=='link' and a.get('rel')=='canonical':self.canonical=a.get('href')
        if tag=='script' and a.get('type')=='application/ld+json':self.schema=True
    def handle_data(self,data):
        if self.schema:self.ld=json.loads(data);self.schema=False
pages={}
sitemap=ET.parse(root/'sitemap.xml')
for loc in sitemap.findall('.//{*}loc'):
    path=loc.text.removeprefix(base) or 'index.html'
    p=Page();p.feed((root/path).read_text());pages[path]=p
    assert p.h1==1 and p.canonical==loc.text and p.ld['url']==loc.text,path
    if p.ld['@type']=='Article':assert p.refs==1 and p.ld['datePublished'] and p.ld['author']['name'],path
    for img in p.images:assert (root/img).exists(),(path,img)
for path,p in pages.items():
    for href in p.links:
        u=urlparse(href)
        if u.scheme or u.netloc:continue
        target=u.path.removeprefix('./') or (path if not u.path else 'index.html')
        assert (root/target).is_file(),(path,href)
        if u.fragment and target in pages:assert u.fragment in pages[target].ids,(path,href)
feed=ET.parse(root/'feed.xml')
assert {item.findtext('link') for item in feed.findall('.//item')}=={p.canonical for p in pages.values() if p.ld['@type']=='Article'}
print(f"{len(pages)} pages and RSS validated")
