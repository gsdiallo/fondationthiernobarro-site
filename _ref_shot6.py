import io

p = '07_Site_Web/FTAB_Site_2026/_ref_shot.js'
s = io.open(p, encoding='utf-8').read()

k = s.index("    if (s.clickIdx !== undefined) {")
end = s.index("      await sleep(700);\n    }", k) + len("      await sleep(700);\n    }")
repl = """    if (s.clickIdx !== undefined) {
      await cdp.send('Page.navigate', { url: s.file });
      await sleep(2500);
      const expr = "(() => { const root = document.querySelectorAll('.nav__item.has-panel')[" + s.clickIdx + "]; root.classList.add('is-open'); const link = root.querySelector('.nav__link'); if (link) link.setAttribute('aria-expanded', 'true'); return 'ok'; })()";
      await cdp.send('Runtime.evaluate', { expression: expr, returnByValue: true });
      await sleep(700);
    }"""
s = s[:k] + repl + s[end:]
io.open(p, 'w', encoding='utf-8').write(s)
print('forced is-open')
