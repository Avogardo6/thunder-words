const assert = require('node:assert/strict');
const { resolve } = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

async function main() {
  const url = pathToFileURL(resolve(__dirname, '../index.html')).href;
  const browser = await chromium.launch({
    channel: process.env.CHROME_CHANNEL || undefined,
    chromiumSandbox: process.platform === 'darwin'
  });
  try {
    const page = await browser.newPage({ offline: true });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    // Keep the test independent of the host clipboard.
    await page.addInitScript(() => {
      Object.defineProperty(navigator, 'clipboard', {
        value: { writeText: async text => { window.copied = text; } }
      });
    });
    await page.goto(url);
    const read = () => page.locator('li b').allTextContents();
    for (const [width, height] of [[1280,800],[390,844],[320,568],[430,765],[500,810],[1920,1080]]) {
      await page.setViewportSize({width, height});
      assert.ok(await page.evaluate(() => document.body.scrollWidth <= innerWidth));
      assert.ok(await page.evaluate(() => [...document.images].every(img => img.naturalWidth > 0)));
    }
    assert.equal((await read()).length, 4);
    await page.click('#go');
    const words = await read();
    await page.locator('li button').first().click();
    assert.equal(await page.evaluate(() => window.copied), words[0]);
    await page.click('#all');
    assert.equal(await page.evaluate(() => window.copied), words.join('\n'));
    await page.click('#why');
    assert.equal(await page.locator('.entry').count(), 4);
    await page.keyboard.press('Escape');
    await page.click('#edit');
    await page.fill('#pool','雷霆');
    await page.click('#apply');
    assert.match(await page.innerText('#error'), /至少/);
    await page.fill('#pool','西瓜奶茶');
    await page.fill('#fav','');
    await page.click('#apply');
    await page.evaluate(() => {
      for (let i = 0; i < 100; i++) {
        document.querySelector('#go').click();
        const words = [...document.querySelectorAll('li b')].map(el => el.textContent);
        const patterns = [/^[西瓜奶茶]{2}$/, /^[西瓜奶茶]{3}$/, /^[西瓜奶茶]{2}([西瓜奶茶])\1[西瓜奶茶]$/, /^[西瓜奶茶]{2}是个啥[西瓜奶茶]{2}$/];
        if (!words.every((w, j) => patterns[j].test(w))) throw Error(words.join(' / '));
      }
    });
    await page.click('#sound');
    const latest = await read();
    await page.reload();
    assert.deepEqual(await read(), latest);
    assert.equal(await page.innerText('#sound'), '音效关');
    await page.click('#history');
    const history = page.locator('.history');
    assert.equal(await history.count(), 30);
    const previous = await history.nth(1).innerText();
    await history.nth(1).click();
    assert.ok(previous.includes((await read()).join('、')));
    assert.deepEqual(errors, []);
    console.log('PASS');
  } finally {
    await browser.close();
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
