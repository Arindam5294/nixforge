# ⚒ NIXFORGE · evolved block 'select_fallback' (E8) — forged by Swanix 🐸
from forge.blocks import block, retry
from bs4 import BeautifulSoup

@block('select_fallback', side_effect=False, doc='select_fallback(html, selectors:list, all=False, attr=None) -> text or list: returns the first non‑empty result from the given selectors')
def select_fallback(ctx, html, selectors: list, all: bool = False, attr: str = None):
    if not html or not selectors:
        return [] if all else None

    soup = BeautifulSoup(html, 'html.parser')
    for sel in selectors:
        try:
            elements = soup.select(sel)
        except Exception:
            continue

        if not elements:
            continue

        if all:
            results = []
            for el in elements:
                if attr:
                    val = el.get(attr)
                    if val is not None:
                        results.append(val)
                else:
                    results.append(el.get_text(strip=True))
            if results:
                return results
        else:
            el = elements[0]
            if attr:
                val = el.get(attr)
                if val is not None:
                    return val
            else:
                return el.get_text(strip=True)

    return [] if all else None

def selftest():
    sample_html = '''
    <div class="container">
        <span class="old-title">Fallback Title</span>
        <a class="link" href="https://example.com/target">Click</a>
        <ul class="items">
            <li class="item">One</li>
            <li class="item">Two</li>
        </ul>
    </div>
    '''
    res1 = select_fallback(None, sample_html, ['.non-existent', '.primary-title', '.old-title'])
    assert res1 == 'Fallback Title', f'Expected "Fallback Title", got {res1}'

    res2 = select_fallback(None, sample_html, ['.missing a', '.link'], attr='href')
    assert res2 == 'https://example.com/target', f'Expected href, got {res2}'

    res3 = select_fallback(None, sample_html, ['.missing-item', '.items .item'], all=True)
    assert res3 == ['One', 'Two'], f'Expected ["One", "Two"], got {res3}'

    return True
