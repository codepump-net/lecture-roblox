const {chromium} = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const base = process.env.DECK_URL || 'http://127.0.0.1:4317';
const output = process.env.REVIEW_OUTPUT || path.join(require('node:os').tmpdir(), 'lecture-roblox-slides-review');
const ready = page => page.waitForFunction(() => !!document.querySelector('[data-web-deck]')?.__webDeck);

(async () => {
  fs.mkdirSync(output, {recursive: true});
  const browser = await chromium.launch({channel: 'chrome', headless: true});
  const errors = [];
  try {
    const page = await browser.newPage({viewport: {width: 1312, height: 818}, locale: 'ko-KR'});
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(base + '/');
    await page.evaluate(() => document.fonts.ready);
    assert.equal(await page.locator('.lecture-grid a').count(), 4);
    await page.screenshot({path: path.join(output, 'archive.png')});
    await page.locator('.lecture-grid a').nth(1).click();
    await ready(page);
    await page.keyboard.press('ArrowRight');
    await page.waitForURL(/#\/2$/);
    await page.keyboard.press('End');
    await page.waitForURL(/#\/8$/);
    await page.keyboard.press('Home');
    await page.waitForURL(/#\/1$/);
    await page.locator('[data-locale="en"]').click();
    assert.equal(await page.locator('html').getAttribute('lang'), 'en');
    await page.reload();
    await ready(page);
    assert.equal(await page.locator('html').getAttribute('lang'), 'en');
    await page.locator('[data-locale="ko"]').click();
    await page.goto(base + '/lectures/02/index.html#/4');
    await ready(page);
    assert.equal(await page.locator('.wd-slide.is-active').getAttribute('data-wd-slide'), 'variables');
    await page.keyboard.press('f');
    await page.waitForFunction(() => !!document.fullscreenElement);
    await page.keyboard.press('f');
    await page.waitForFunction(() => !document.fullscreenElement);
    // Verify the print control invokes the browser print entry point.
    await page.evaluate(() => {window.__printCalled = false; window.print = () => {window.__printCalled = true;};});
    await page.getByRole('button', {name: '인쇄 또는 PDF로 저장', exact: true}).click();
    assert.equal(await page.evaluate(() => window.__printCalled), true);
    await page.screenshot({path: path.join(output, 'slide-ui.png')});
    await page.getByRole('link', {name: '전체 강의 보기', exact: true}).click();
    await page.waitForURL(base + '/');
    await page.goto(pathToFileURL(path.resolve(__dirname, '../lectures/01/index.html')).href);
    await ready(page);
    assert.equal(await page.locator('[data-wd-slide]').count(), 9);
    await page.keyboard.press('ArrowRight');
    await page.waitForURL(/#\/2$/);
    assert.equal(await page.locator('.wd-slide.is-active').getAttribute('data-wd-slide'), 'session-plan');
    await page.goto(base + '/');
    await page.setViewportSize({width: 390, height: 844});
    await page.screenshot({path: path.join(output, 'archive-mobile.png'), fullPage: true});
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth), false);
    assert.deepEqual(errors, []);
    const report = {navigation: 'PASS', languagePersistence: 'PASS', deepLink: 'PASS',
      fullscreen: 'PASS', printDispatch: 'PASS', homeLink: 'PASS', localFile: 'PASS', archiveMobile: 'PASS', errors};
    fs.writeFileSync(path.join(output, 'interactions.json'), JSON.stringify(report, null, 2));
    console.log(report);
  } finally { await browser.close(); }
})().catch(error => {console.error(error); process.exitCode = 1;});
