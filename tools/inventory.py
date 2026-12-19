# Lists every fixed value left in the page's own style rules: not the :root settings, and not the drawer's own
# styles. Every visual value should be a setting in the appearance drawer, so this count should not grow.
# Usage: python3 tools/inventory.py [path/to/index.html]
import re, sys
from pathlib import Path
P = sys.argv[1] if len(sys.argv) > 1 else str(Path(__file__).resolve().parent.parent / 'index.html')
s = open(P, encoding='utf-8').read()
css = s[s.index('<style>\n/* layout'):s.index('/* ---------- the menu, and the drawer')]
body = css[css.index('*,*::before'):]
body = re.sub(r'/\*.*?\*/', '', body, flags=re.S)
LEN = re.compile(r'(?<![\w.#-])-?\d*\.?\d+(?:rem|em|px)\b')
def scan():
    out, pos, stack = [], 0, []
    while True:
        m = re.compile(r'[{}]').search(body, pos)
        if not m: break
        if m.group() == '{':
            head = body[pos:m.start()].strip()
            if head.startswith('@'):
                stack.append(head); pos = m.end(); continue
            end = body.index('}', m.end())
            for d in body[m.end():end].split(';'):
                if ':' not in d: continue
                p, v = d.split(':', 1); p = p.strip(); v = v.strip()
                if p.startswith('--'): continue
                vv = re.sub(r'env\([^)]*\)', '', v)
                kinds = []
                kinds += [('len', x) for x in LEN.findall(vv) if x not in ('0px', '1px', '-1px', '0rem', '0em')]
                if p == 'font':
                    m2 = re.match(r'(\d{3})\s', v)
                    if m2: kinds.append(('wt', m2.group(1)))
                    m3 = re.search(r'/\s*(\d*\.?\d+)(?![\w%])', v)
                    if m3: kinds.append(('lh', m3.group(1)))
                if p == 'font-weight' and re.fullmatch(r'\d{3}', v): kinds.append(('wt', v))
                if p == 'line-height' and re.fullmatch(r'\d*\.?\d+', v): kinds.append(('lh', v))
                if p == 'opacity' and re.fullmatch(r'\d*\.?\d+', v): kinds.append(('op', v))
                kinds += [('col', x) for x in re.findall(r'#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)', v)]
                for k, x in kinds: out.append((' / '.join(stack), head.replace('\n', ' '), p, v, k, x))
            pos = end + 1
        else:
            if stack: stack.pop()
            pos = m.end()
    return out
if __name__ == '__main__':
    out = scan()
    from collections import Counter
    print(len(out), 'values', Counter(k for *_, k, x in out))
    for c, sel, p, v, k, x in out:
        if k != 'len': print(k, '|', ('[' + c + '] ' if c else '') + sel[:60], '|', p + ': ' + v[:80])
