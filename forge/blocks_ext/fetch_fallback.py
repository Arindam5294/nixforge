# ⚒ NIXFORGE · evolved block 'fetch_fallback' (E9) — forged by Swanix 🐸
import requests
from forge.blocks import block, retry

@block('fetch_fallback', side_effect=False, doc='fetch_fallback(url, alternatives=[], timeout=10) -> str: fetches page text, falling back to alternative URLs on error')
def fetch_fallback(ctx, url, alternatives=None, timeout=10):
    if alternatives is None:
        alternatives = []
    for u in [url] + alternatives:
        try:
            r = requests.get(u, timeout=timeout)
            r.raise_for_status()
            return r.text
        except Exception:
            continue
    raise RuntimeError('All fetch attempts failed')

def selftest():
    try:
        txt = fetch_fallback(None, 'https://example.com', [], 5)
        assert 'Example Domain' in txt
        return True
    except Exception:
        return False