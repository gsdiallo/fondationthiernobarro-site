import io

p = '07_Site_Web/FTAB_Site_2026/_ref_shot.js'
s = io.open(p, encoding='utf-8').read()
old = "if (box.result.value && box.result.value !== 'null') {"
new = "if (box.result && box.result.value && String(box.result.value).charAt(0) === '{') {"
assert old in s, 'guard not found'
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8').write(s)
print('guard patched')
