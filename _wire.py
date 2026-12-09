import io

p = 'build_pages.py'
s = io.open(p, encoding='utf-8').read()

a = '<link rel="stylesheet" href="assets/css/system.css?v=1.2">'
b = (a
     + '\n  <link rel="stylesheet" href="assets/css/header-menu.css?v=1.0">'
     + '\n  <link rel="stylesheet" href="assets/css/assistant.css?v=1.0">')
assert a in s, 'css link missing'
s = s.replace(a, b)

c = '<script src="assets/js/main.js?v=1.0" defer></script>'
d = c + '\n<script src="assets/js/assistant.js?v=1.0" defer></script>'
assert c in s, 'js tag missing'
s = s.replace(c, d)

e = '"footer": footer_html(),'
f = e + '\n        "assistant": assistant_html(),'
assert e in s, 'footer key missing'
s = s.replace(e, f)

g = '%(body)s\n</main>'
h = '%(body)s\n</main>\n%(assistant)s'
assert g in s, 'main block missing'
s = s.replace(g, h)

io.open(p, 'w', encoding='utf-8').write(s)
print('template patched')
