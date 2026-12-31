"""Bounded, read-only public SEO baseline; no indexing decisions or writes to site."""
import argparse,json,time,re,urllib.request,urllib.error
from html.parser import HTMLParser
from pathlib import Path

class Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta = {}
        self.canonical = []
        self.h1 = 0
        self.title = ''
        self.intitle = False
        self.inhead = False

    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag == 'head': self.inhead = True
        if tag=='meta': self.meta[a.get('name',a.get('property',''))]=a.get('content','')
        if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a.get('href'))
        if tag=='h1':self.h1+=1
        if tag == 'title' and self.inhead: self.intitle = True
    def handle_endtag(self,tag):
        if tag=='title':self.intitle=False
        if tag == 'head': self.inhead = False
    def handle_data(self,data):
        if self.intitle:self.title+=data

def probe(url):
    start=time.monotonic()
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'EnergoStor-SEO-Audit/1.0'}),timeout=25) as r:
            data=r.read(2000000);s=data.decode('utf-8','replace');p=Head();p.feed(s)
            return dict(url=url,final_url=r.url,status=r.status,elapsed_seconds=round(time.monotonic()-start,3),bytes=len(data),title=p.title,h1_count=p.h1,canonical=p.canonical,meta=p.meta,x_robots=r.headers.get('X-Robots-Tag'),content_type=r.headers.get('Content-Type'),structured_data_in_raw_html=len(re.findall('application/ld\\+json',s)),note='Raw HTML only; not a browser or field CWV measurement')
    except urllib.error.HTTPError as e:
        # A real 404/410 is evidence of correct removal, not a network failure.
        return dict(url=url,final_url=e.url,status=e.code,elapsed_seconds=round(time.monotonic()-start,3),x_robots=e.headers.get('X-Robots-Tag'),content_type=e.headers.get('Content-Type'))
    except (urllib.error.URLError,TimeoutError) as e:return dict(url=url,error=str(e))

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--output',required=True);args=a.parse_args()
    routes=['/','/catalog','/brands','/vendors','/about','/partneram','/contacts','/news','/robots.txt','/sitemap.xml','/sitemap-news.xml','/seo-audit-nonexistent-20261129']
    results=[]
    for route in routes:
        results.append(probe('https://energostor.ru'+route));time.sleep(.25)
    p=Path(args.output);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'checked':len(results),'errors':sum('error' in x for x in results)},ensure_ascii=False))
