import urllib.request, re, os, json, html
from urllib.parse import urljoin
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'}
os.makedirs('logos',exist_ok=True)
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30)
def save(name,url):
    try:
        r=get(url);data=r.read();ct=r.headers.get('Content-Type','')
        ext='svg' if 'svg' in ct or url.lower().endswith('.svg') else 'png' if 'png' in ct else 'webp' if 'webp' in ct else 'jpg'
        open(f'logos/{name}.{ext}','wb').write(data);return f'{name}.{ext} ({len(data)} bytes) <- {url}'
    except Exception as e:return f'{name} FAILED {url}: {e}'
wiki={'oncf':'Logo-oncf.png','saint-gobain':'Saint-Gobain_Logo_2025.png','krups':'Krups_Logo.svg','cih':'Cih-bank.png','paypal':'PayPal.svg'}
log=[]
for n,f in wiki.items():log.append(save(n,'https://commons.wikimedia.org/wiki/Special:FilePath/'+f))
sites={'attijari':'https://www.attijariwafabank.com/fr','japngo':'https://japngo.ma','gameover':'https://gameover.ma','microcodes':'https://microcodes.ma','shiru':'https://glovoapp.com/ma/fr/casablanca/stores/shiru','walili':'https://www.walili.ma','qotrob':'https://qotrob.ma'}
for n,u in sites.items():
    try:
        page=get(u).read().decode('utf-8','ignore');cands=[]
        for m in re.finditer(r'<img[^>]+>',page,re.I):
            tag=m.group(0)
            if re.search(r'logo',tag,re.I):
                s=re.search(r'(?:data-src|src)=["\']([^"\']+)',tag)
                if s and not s.group(1).startswith('data:'):cands.append(s.group(1))
        for pat in [r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)',r'<link[^>]+rel=["\']apple-touch-icon[^>]+href=["\']([^"\']+)']:
            s=re.search(pat,page,re.I)
            if s:cands.append(s.group(1))
        if not cands:log.append(f'{n}: no candidates on {u}');continue
        for k,c in enumerate(cands[:3]):log.append(save(f'{n}-{k}',urljoin(u,html.unescape(c))))
    except Exception as e:log.append(f'{n}: page FAILED {u}: {e}')
open('logos/_log.txt','w').write('\n'.join(log));print('\n'.join(log))
