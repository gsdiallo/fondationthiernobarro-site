import io

p = '07_Site_Web/FTAB_Site_2026/_ref_shot.js'
s = io.open(p, encoding='utf-8').read()
old = """    if (s.clickIdx !== undefined) {
      const expr ="""
new = """    if (s.clickIdx !== undefined) {
      await cdp.send('Page.navigate', { url: s.file });
      await sleep(2500);
      const expr ="""
assert old in s
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(s)
print('navigate before click')
