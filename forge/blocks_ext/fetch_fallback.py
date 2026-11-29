# ⚒ NIXFORGE · evolved block 'fetch_fallback' (E9) — forged by Swanix 🐸
from forge.blocks import block, retry
import requests

@block('fetch_fallback', side_effect=False, doc='fetch_fallback(url, alternatives=[], timeout=10) -> str: fetches page text, falling back to alternative URLs on error')
def fetch_fallback(ctx, url, alternatives=None, timeout=10):
    if alternatives is None:
        alternatives = []
    urls = [url] + alternatives
    for u in urls:
        try:
            resp = requests.get(u, timeout=timeout)
            resp.raise_for_status()
            return resp.text
        except requests.RequestException:
            continue
    raise RuntimeError('All fetch attempts failed')

def selftest():
    bad = 'http://nonexistent.invalid'
    good = 'https://example.com'
    result = fetch_fallback(None, bad, [good])
    assert 'Example Domain' in result
    return True