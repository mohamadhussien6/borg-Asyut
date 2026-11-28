// Run with Node 22 and Playwright installed. Start a static HTTP server for the real Web build first.
const { chromium, firefox } = require('playwright');
const fs = require('node:fs/promises');
const path = require('node:path');
const base = process.argv[2] || 'http://127.0.0.1:8765/';
const out = process.argv[3] || 'Artifacts/browser-smoke';
const specs = [
  ['Chrome', chromium, { channel: 'chrome' }],
  ['Edge', chromium, { channel: 'msedge' }],
  ['Firefox', firefox, { firefoxUserPrefs: { 'webgl.force-enabled': true } }]
];
(async () => {
  await fs.mkdir(out, { recursive: true });
  const results = [];
  for (const [name, engine, options] of specs) {
    let browser, page;
    const errors = [], responses = new Set();
    let contentLengthBytes = 0, missingContentLength = 0;
    try {
      browser = await engine.launch({ headless: false, ...options });
      page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
      page.on('pageerror', e => errors.push(e.message));
      page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
      page.on('requestfailed', r => { if (r.url().includes('/Build/')) errors.push('Build request failed: ' + r.url()); });
      page.on('response', r => {
        if (!r.url().includes('/Build/') || responses.has(r.url())) return;
        responses.add(r.url());
        if (!r.ok()) errors.push('Build HTTP status ' + r.status() + ' ' + r.url());
        const length = r.headers()['content-length'];
        if (length) contentLengthBytes += Number(length); else missingContentLength++;
      });
      page.on('dialog', async d => { errors.push(d.message()); await d.dismiss(); });
      await page.goto(base, { waitUntil: 'domcontentloaded' });
      await page.waitForFunction(() => {
        const c = document.querySelector('#unity-canvas'), b = document.querySelector('#unity-loading-bar');
        return c && c.width > 0 && b && getComputedStyle(b).display === 'none';
      }, null, { timeout: 240000 });
      if (!responses.size) throw Error('No Build resources observed');
      const canvas = page.locator('#unity-canvas');
      const box = await canvas.boundingBox();
      if (!box) throw Error('Canvas not visible');
      const shot = label => canvas.screenshot({ path: path.join(out, name + '-' + label + '.png') });
      await shot('menu');
      // Position expressed relative to actual canvas; startup UI is centered.
      await canvas.click({ position: { x: box.width * 0.5, y: box.height * (0.5 - 55 / 720) } });
      await page.waitForTimeout(700);
      await page.keyboard.down('ArrowRight');
      await page.keyboard.down('Space');
      await page.waitForTimeout(350);
      await page.keyboard.up('Space');
      await page.keyboard.up('ArrowRight');
      await page.keyboard.press('Escape');
      await page.waitForTimeout(150);
      await shot('after-input');
      if (errors.length) throw Error(errors.join('\n'));
      results.push({ browser: name, status: 'PASS', scope: 'Loader, resources and input dispatch only; gameplay, visuals and audio require review', build_content_length_bytes: contentLengthBytes, responses_missing_content_length: missingContentLength });
    } catch (error) {
      if (page) await page.screenshot({ path: path.join(out, name + '-failure.png') }).catch(() => {});
      results.push({ browser: name, status: 'FAIL', error: String(error) });
    } finally { if (browser) await browser.close(); }
  }
  await fs.writeFile(path.join(out, 'results.json'), JSON.stringify(results, null, 2) + '\n');
  if (results.some(r => r.status !== 'PASS')) process.exitCode = 1;
})().catch(e => { console.error(e); process.exitCode = 1; });
