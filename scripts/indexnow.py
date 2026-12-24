"""Tell IndexNow search engines (Bing, Yandex, Seznam, Naver) that the pages in the sitemap changed.

Run after scripts/publish.sh:  /opt/homebrew/bin/python3 -I scripts/indexnow.py
The key file content/<key>.txt is served at the site root, which proves the site is ours.
"""
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://signs-19.ahmetunaz.workers.dev'
key = (ROOT / 'content' / 'indexnow-key.txt').read_text().strip()
urls = re.findall(r'<loc>([^<]+)</loc>', (ROOT / 'site' / 'sitemap.xml').read_text())
body = json.dumps({'host': BASE.split('//')[1], 'key': key, 'keyLocation': f'{BASE}/{key}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body,
                             headers={'Content-Type': 'application/json; charset=utf-8'})
with urllib.request.urlopen(req, timeout=30) as r:
    print(r.status, len(urls), 'URLs sent')
