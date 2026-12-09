import io

p = '07_Site_Web/FTAB_Site_2026/_ref_shot.js'
s = io.open(p, encoding='utf-8').read()

i = s.index('const shots')
j = s.index('];', i)
new = """const shots = [
    { file: 'https://gsdiallo.github.io/gohub-site/a-propos/index.html', name: 'ref-panel-open', width: 1440, height: 900, scroll: 0, clickIdx: 0 },
    { file: 'https://gsdiallo.github.io/gohub-site/offres.html', name: 'ref-panel-offres', width: 1440, height: 900, scroll: 0, clickIdx: 1 },
    { file: 'https://gsdiallo.github.io/gohub-site/index.html', name: 'ref-assistant-open', width: 1440, height: 900, scroll: 0, wait: 7000, clickAssistant: true },
  ];"""
s = s[:i] + new + s[j + 2:]

k = s.index("    if (s.hover || s.hoverIdx) {")
end = s.index("      await sleep(500);\n    }", k) + len("      await sleep(500);\n    }")

repl = """    if (s.clickIdx !== undefined) {
      const expr = "(() => { const el = document.querySelectorAll('.nav__item.has-panel')[" + s.clickIdx + "].querySelector('.nav__link'); const r = el.getBoundingClientRect(); return JSON.stringify({x: r.left + r.width/2, y: r.top + r.height/2}); })()";
      const box = await cdp.send('Runtime.evaluate', { expression: expr, returnByValue: true });
      const pt = JSON.parse(box.result.value);
      await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: pt.x, y: pt.y, button: 'none' });
      await sleep(250);
      await cdp.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: pt.x, y: pt.y, button: 'left', clickCount: 1 });
      await cdp.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: pt.x, y: pt.y, button: 'left', clickCount: 1 });
      await sleep(700);
    }
    if (s.clickAssistant) {
      const expr = "(() => { const el = document.querySelector('.gh-launcher'); if (!el) return 'null'; const r = el.getBoundingClientRect(); return JSON.stringify({x: r.left + r.width/2, y: r.top + r.height/2}); })()";
      const box = await cdp.send('Runtime.evaluate', { expression: expr, returnByValue: true });
      if (box.result.value && box.result.value !== 'null') {
        const pt = JSON.parse(box.result.value);
        await cdp.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: pt.x, y: pt.y, button: 'left', clickCount: 1 });
        await cdp.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: pt.x, y: pt.y, button: 'left', clickCount: 1 });
        await sleep(1200);
      } else { console.log('assistant launcher not found'); }
    }"""
s = s[:k] + repl + s[end:]
io.open(p, 'w', encoding='utf-8').write(s)
print('patched clicks')
