import urllib.request, re, os, html, time
from urllib.parse import urljoin
BUA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36','Accept-Language':'fr-FR,fr;q=0.9'}
WUA={'User-Agent':'HFAgencySiteLogoFetcher/1.0 (https://mcloviinn777.github.io/elhassan-ftouhi)'}
os.makedirs('logos',exist_ok=True);log=[]
def get(u,h=BUA,t=40):return urllib.request.urlopen(urllib.request.Request(u,headers=h),timeout=t)
def save(name,url,h=BUA):
    try:
        r=get(url,h);data=r.read();ct=r.headers.get('Content-Type','')
        if len(data)<300 or 'text/html' in ct:return f'{name} SKIP not image {url}'
        ext='svg' if 'svg' in ct or url.lower().split('?')[0].endswith('.svg') else 'png' if 'png' in ct else 'webp' if 'webp' in ct else 'jpg'
        open(f'logos/{name}.{ext}','wb').write(data);return f'{name}.{ext} ({len(data)} bytes) <- {url}'
    except Exception as e:return f'{name} FAILED {url}: {e}'
wiki={'oncf':'Logo-oncf.png','saint-gobain':'Saint-Gobain_Logo_2025.png','krups':'Krups_Logo.svg','cih':'Cih-bank.png','paypal':'PayPal.svg'}
for n,f in wiki.items():log.append(save(n,'https://commons.wikimedia.org/wiki/Special:FilePath/'+f+'?width=800',WUA));time.sleep(2)
wvl={'attijari-wvl':'attijariwafa-bank','cih-wvl':'cih-bank','oncf-wvl':'oncf','paypal-wvl':'paypal-3','saint-gobain-wvl':'saint-gobain','krups-wvl':'krups'}
for n,s in wvl.items():log.append(save(n,f'https://cdn.worldvectorlogo.com/logos/{s}.svg'))
sites={'microcodes':'https://www.microcodes.ma','walili':'https://walili.ma','primos':'https://primos.ma','b40':'https://b40.ma','qotrob':'https://www.qotrob.com','shiru':'https://shiru.ma','attijari':'https://www.attijariwafabank.com'}
for n,u in sites.items():
    try:
        page=get(u,t=45).read().decode('utf-8','ignore');cands=[]
        for m in re.finditer(r'<img[^>]+>',page,re.I):
            tag=m.group(0)
            if re.search(r'logo',tag,re.I):
                s=re.search(r'(?:data-src|src)=["\']([^"\']+)',tag)
                if s and not s.group(1).startswith('data:'):cands.append(s.group(1))
        for pat in [r'<link[^>]+rel=["\']apple-touch-icon[^>]+href=["\']([^"\']+)',r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)']:
            s=re.search(pat,page,re.I)
            if s:cands.append(s.group(1))
        if not cands:log.append(f'{n}: no candidates on {u}');continue
        seen=[]
        for c in cands:
            if c not in seen:seen.append(c)
        for k,c in enumerate(seen[:3]):log.append(save(f'{n}-{k}',urljoin(u,html.unescape(c))))
    except Exception as e:log.append(f'{n}: page FAILED {u}: {e}')
open('logos/_log2.txt','w').write('\n'.join(log));print('\n'.join(log))
