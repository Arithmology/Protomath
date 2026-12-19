# Builds _walk.html, a test copy of the course with the developer hooks on (window.__pm) and storage keys of its
# own, so a walk never touches a reader's saved progress. Open it at http://127.0.0.1:8765/_walk.html.
from pathlib import Path

root = Path(__file__).resolve().parent.parent
s = (root / 'index.html').read_text(encoding='utf-8')
assert s.count('const DEV = false;') == 1, 'index.html must say const DEV = false; exactly once'
t = s.replace('const DEV = false;', 'const DEV = true;', 1)
a, b = t.count("'protomath."), t.count("'inventing-mathematics.")
t = t.replace("'protomath.", "'pm-test.").replace("'inventing-mathematics.", "'im-test.")
assert 'protomath.' not in t and 'inventing-mathematics' not in t
(root / '_walk.html').write_text(t, encoding='utf-8')
print('test copy written; new-name keys moved:', a, ' old-name keys moved:', b)
