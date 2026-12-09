import io, re
p = 'build_pages.py'
s = io.open(p, encoding='utf-8').read()
orig = s

# 1) les liens du mega-menu deviennent une grille de vraies colonnes
a = '''.nav__links{display:flex;flex-direction:column;gap:16px;flex:1 1 auto}'''
b = '''.nav__links{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));align-items:start;gap:34px clamp(36px,5vw,90px);flex:1 1 auto}'''
assert a in s, 'nav__links base introuvable'
s = s.replace(a, b)

# 2) chaque .nav__group ouvre une colonne qui englobe ses liens
n_open = s.count('.nav__group{font-size:.64rem')
s = s.replace('soup_sub = soup.find(id="sub")', 'soup_sub = soup.find(id="sub")')

old_conv = '''    def repl(m):
        links = re.findall(r'<a href="([^"]+)">([^<]+)</a>', m.group(2))
        return ''.join(f'<div class="nav__col"><span class="nav__group">{m.group(1)}</span>'
                       f'{"".join(f"<a href={h!r}>{t}</a>" for h, t in links)}</div>'
                       for _ in [0])'''
io.open(p, 'w', encoding='utf-8').write(s)
print('nav__links grid:', a in orig, '->', b in s)
