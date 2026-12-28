from html.parser import HTMLParser
from urllib.parse import urlsplit
class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.links=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids,attrs['id']
            self.ids.add(attrs['id'])
        for attr in ('src','href'):
            if attr in attrs:
                url=urlsplit(attrs[attr])
                assert url.scheme in ('','https','tel'),url
                if not url.scheme and url.path!='intro.mp4':
                    self.links.append(url)

def audit(root):
    pages={}
    for file in root.glob('*/*.html'):
        p=Audit()
        p.feed(file.read_text())
        pages[file]=p
    for file,p in pages.items():
        for url in p.links:
            dest=file.parent/url.path if url.path else file
            if url.path=='./':dest=dest/'index.html'
            assert dest.is_file(),(file,url)
            if url.fragment:assert url.fragment in pages[dest].ids,(file,url)
    print('Checked local links and anchors on',len(pages),'pages')
