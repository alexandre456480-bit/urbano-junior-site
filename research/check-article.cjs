const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const article = JSON.parse(fs.readFileSync(path.join(__dirname, '../dist/content/blog.json'), 'utf8')).articles[0];
const base = 'http://127.0.0.1:4173/';

(async () => {
  const browser = await chromium.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  const results = [];
  for (const width of [320, 390, 768, 1440]) {
    const page = await browser.newPage({ viewport: { width, height: 900 } });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('response', response => { if (response.status() >= 400) errors.push(`${response.status()} ${response.url()}`); });
    await page.goto(base + article.href, { waitUntil: 'networkidle' });
    await page.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].map(async image => { image.loading = 'eager'; await image.decode(); }));
    });
    assert.equal(await page.locator('h1').count(), 1);
    assert.equal(await page.locator('h1').textContent(), article.title);
    assert.equal(await page.locator('.article-prose img').count(), 3);
    assert.equal(await page.locator('.article-cover img').count(), 1);
    assert.equal(await page.locator('.article-prose h3').filter({ hasText: '?' }).count(), 9);
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth > innerWidth), false);
    assert.equal(await page.evaluate(() => document.querySelector('.breadcrumbs').getBoundingClientRect().bottom <= document.querySelector('h1').getBoundingClientRect().top), true);
    assert.equal(await page.locator('.article-toc').evaluate(element => getComputedStyle(element).position), 'static');
    assert.deepEqual(await page.evaluate(() => [...document.querySelectorAll('.article-toc a')].filter(a => !document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a => a.hash)), []);
    const schema = await page.locator('script[type="application/ld+json"]').textContent();
    assert.ok(JSON.parse(schema)['@graph'].some(entity => entity['@type'] === 'BlogPosting'));
    if (width === 390) {
      await page.locator('.menu-toggle').click();
      assert.equal(await page.locator('.menu-toggle').getAttribute('aria-expanded'), 'true');
      await page.keyboard.press('Escape');
      assert.equal(await page.locator('.menu-toggle').getAttribute('aria-expanded'), 'false');
    }
    if ([390, 1440].includes(width)) await page.screenshot({ path: path.join(__dirname, `article-${width}.png`), fullPage: true });
    assert.deepEqual(errors, []);
    results.push({ width, overflow: false, imagesDecoded: true, tocAnchors: true, schema: true, errors });
    await page.close();
  }
  const page = await browser.newPage();
  await page.goto(base + 'blog.html');
  assert.equal(await page.locator('.blog-card').count(), 1);
  assert.equal(await page.locator('.blog-empty').count(), 0);
  await page.locator('[data-blog-filter="sob-medida"]').click();
  assert.equal(await page.locator('.blog-card:visible').count(), 1);
  await page.locator('.blog-card-bottom a').click();
  assert.ok(page.url().endsWith(article.href));
  await browser.close();
  fs.writeFileSync(path.join(__dirname, 'qa-article.json'), JSON.stringify({ results, blogCardNavigation: true }, null, 2));
  console.log('PASS: article at 4 widths, images, anchors, schema, mobile menu, blog filter and navigation.');
})().catch(error => { console.error(error); process.exit(1); });
