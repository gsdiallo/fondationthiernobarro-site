import io

p = '07_Site_Web/FTAB_Site_2026/_ref_shot.js'
src = io.open(p, encoding='utf-8').read()

i = src.index('const shots')
j = src.index('];', i)
new = """const shots = [
    { file: 'https://gsdiallo.github.io/gohub-site/a-propos/index.html', name: 'ref-apropos', width: 1440, height: 900, scroll: 0, hoverIdx: 0 },
    { file: 'https://gsdiallo.github.io/gohub-site/offres.html', name: 'ref-offres', width: 1440, height: 900, scroll: 0, hoverIdx: 1 },
    { file: 'https://gsdiallo.github.io/gohub-site/index.html', name: 'ref-home-t8', width: 1440, height: 900, scroll: 0, wait: 8000 },
  ];"""
src = src[:i] + new + src[j + 2:]

src = src.replace("""    await cdp.send('Page.navigate', { url: `http://127.0.0.1:${port}/${s.file}` });
    await sleep(1400);""", """    const url = s.file.indexOf('http') === 0 ? s.file : `http://127.0.0.1:${port}/${s.file}`;
    await cdp.send('Page.navigate', { url });
    await sleep(s.wait || 1400);""")

src = src.replace("""  const errs = await cdp.send('Runtime.evaluate', { expression: 'JSON.stringify(window.__errs||[])', returnByValue: true });
  console.log('errors:', errs.result && errs.result.value);
""", "")
src = src.replace("console.log('shot', s.name);", "console.log('shot', s.name);")
io.open(p, 'w', encoding='utf-8').write(src)
print('patched')
