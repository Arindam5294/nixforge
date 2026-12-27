# ⚒ NIXFORGE · evolved block 'select_fallback' (E10) — forged by Swanix 🐸
from forge.blocks import block, retry
from bs4 import BeautifulSoup

@block('select_fallback', side_effect=False, doc='select_fallback(html, selectors:list, all=False, attr=None) -> text or list; tries each selector until a match is found')
def select_fallback(ctx, html, selectors, all=False, attr=None):
    soup = BeautifulSoup(html, 'html.parser')
    for sel in selectors:
        if all:
            elems = soup.select(sel)
            if elems:
                if attr:
                    return [e.get(attr) for e in elems if e.has_attr(attr)]
                return [e.get_text(strip=True) for e in elems]
        else:
            elem = soup.select_one(sel)
            if elem:
                if attr:
                    return elem.get(attr)
                return elem.get_text(strip=True)
    raise ValueError('No selector matched')

def selftest():
    html = "<div><p class='a'>First</p><p class='b'>Second</p></div>"
    result = select_fallback(None, html, ['.nonexistent', '.b'])
    if result != 'Second':
        return False
    result_all = select_fallback(None, html, ['p'], all=True)
    if result_all != ['First', 'Second']:
        return False
    html2 = "<a href='link1'>Link1</a><a href='link2'>Link2</a>"
    result_attr = select_fallback(None, html2, ['a'], all=True, attr='href')
    if result_attr != ['link1', 'link2']:
        return False
    return True