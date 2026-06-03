import urllib.request, time, re
from urllib.error import HTTPError, URLError

url = 'http://127.0.0.1:8000/r/'
print('Waiting briefly for server...')
time.sleep(0.5)
print('Fetching', url)
try:
    resp = urllib.request.urlopen(url)
    html = resp.read().decode('utf-8', errors='replace')
    print('--- HTML (first 8000 chars) ---')
    print(html[:8000])
    imgs = re.findall(r"<img[^>]+src=[\'\"]([^\'\"]+)", html)
    print('\nFound image src attributes:')
    for src in imgs:
        print(src)
except HTTPError as e:
    try:
        body = e.read().decode('utf-8', errors='replace')
    except Exception:
        body = '<no body>'
    print('HTTPError', e.code)
    print('--- Error page HTML ---')
    print(body)
except URLError as e:
    print('URLError:', e)
except Exception as e:
    print('Error fetching page:', e)
