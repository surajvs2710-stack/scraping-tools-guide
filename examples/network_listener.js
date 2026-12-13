/**
 * Network-listening example: list the XHR/fetch requests a page makes, so
 * you can see whether a public API endpoint exists that you can call
 * directly instead of scraping HTML.
 *
 * Only run this against pages you are allowed to access, and respect the
 * site's terms and rate limits.
 *
 * Setup:  npm install patchright   (plus its browser install step, see
 *         upstream docs)
 * Usage:  node examples/network_listener.js https://example.com/
 */
const { chromium } = require('patchright');

async function main() {
  const url = process.argv[2] || 'https://example.com/';
  const browser = await chromium.launch({ headless: true });
  const page = await (await browser.newContext()).newPage();

  const apiCalls = [];
  page.on('request', (req) => {
    const type = req.resourceType();
    if (type === 'xhr' || type === 'fetch') {
      apiCalls.push(`${type.toUpperCase()} ${req.method()} ${req.url()}`);
    }
  });

  const response = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(5000); // let the page's own JS fire its API calls

  console.log(`HTTP ${response.status()} ${url}`);
  console.log(`captured ${apiCalls.length} XHR/fetch calls; unique:`);
  [...new Set(apiCalls)].slice(0, 20).forEach((u) => console.log('  ' + u.slice(0, 160)));

  await browser.close();
}

main().catch((e) => {
  console.error('FATAL:', e.message);
  process.exit(1);
});
