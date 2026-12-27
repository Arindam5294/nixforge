# ⚒ NIXFORGE · evolved block 'regex_extract' (E13) — forged by Swanix 🐸
from forge.blocks import block, retry
import re

@block('regex_extract', side_effect=False, doc='regex_extract(text, pattern, group=0, all=False) -> str or list: returns the matched group or list of groups from the given regex')
def regex_extract(ctx, text: str, pattern: str, group: int = 0, all: bool = False):
    """Extract regex matches from text."""
    regex = re.compile(pattern)
    if all:
        matches = regex.findall(text)
        if isinstance(matches, list) and matches and isinstance(matches[0], tuple):
            return [m[group] if group < len(m) else None for m in matches]
        else:
            return [m for m in matches]
    else:
        m = regex.search(text)
        if not m:
            return None
        try:
            return m.group(group)
        except IndexError:
            return None

def selftest():
    sample = "Order 12345: total $67.89"
    res1 = regex_extract(None, sample, r"Order (\d+)", group=1)
    if res1 != "12345":
        return False
    res2 = regex_extract(None, sample, r"\d+\.\d+", all=True)
    if res2 != ["67.89"]:
        return False
    return True