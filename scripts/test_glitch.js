const { chromium } = require('playwright');
const path = require('path');

async function main() {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });

  const errors = [];
  page.on('pageerror', err => errors.push(err.toString()));

  const filePath = 'file://' + path.resolve(__dirname, '../index.html');
  await page.goto(filePath, { waitUntil: 'load', timeout: 15000 });

  console.log('--- Checking Initial Motto: BEWARE OF THE DOG ---');
  const h1Text = await page.innerText('section#hero h1');
  console.log('Hero <h1> text:\n', h1Text);

  if (!h1Text.includes('BEWARE OF THE')) throw new Error('Expected "BEWARE OF THE" in h1');
  if (!h1Text.includes('DOG')) throw new Error('Expected "DOG" in h1');

  let currentWord = await page.innerText('#hero-glitch-word');
  let currentClass = await page.getAttribute('#hero-glitch-word', 'class');
  console.log(`Initial word: "${currentWord}", class: "${currentClass}"`);
  if (currentWord !== 'DOG') throw new Error(`Expected DOG, got ${currentWord}`);
  if (!currentClass.includes('word-red')) throw new Error('Expected word-red class on DOG');

  await page.screenshot({ path: path.resolve(__dirname, '../screenshot_glitch_dog.png') });

  // Helper to wait until word changes
  async function waitForWord(expectedWord, expectedClass, timeoutMs = 15000) {
    const start = Date.now();
    while (Date.now() - start < timeoutMs) {
      const w = await page.innerText('#hero-glitch-word');
      const c = await page.getAttribute('#hero-glitch-word', 'class');
      if (w.trim() === expectedWord) {
        await page.waitForTimeout(120);
        const finalClass = await page.getAttribute('#hero-glitch-word', 'class');
        console.log(`Observed word: "${w.trim()}", settled class: "${finalClass}" in ${Date.now() - start}ms`);
        if (expectedClass && !finalClass.includes(expectedClass)) {
          throw new Error(`Expected class ${expectedClass}, got ${finalClass}`);
        }
        return { word: w, class: finalClass };
      }
      await page.waitForTimeout(100);
    }
    throw new Error(`Timed out waiting for word: ${expectedWord}`);
  }

  console.log('\n--- Waiting for rotation: HEAVY (red) ---');
  await waitForWord('HEAVY', 'word-red');
  await page.screenshot({ path: path.resolve(__dirname, '../screenshot_glitch_heavy.png') });

  console.log('\n--- Waiting for rotation: ROAR (red) ---');
  await waitForWord('ROAR', 'word-red');
  await page.screenshot({ path: path.resolve(__dirname, '../screenshot_glitch_roar.png') });

  console.log('\n--- Waiting for rotation: BRs (Brasil verde & amarelo) ---');
  await waitForWord('BRs', 'word-brasil');
  const brsHtml = await page.innerHTML('#hero-glitch-word');
  console.log('BRs innerHTML:', brsHtml);
  await page.screenshot({ path: path.resolve(__dirname, '../screenshot_glitch_brs.png') });

  console.log('\n--- Waiting for rotation: TRINCA (red) ---');
  await waitForWord('TRINCA', 'word-red');
  await page.screenshot({ path: path.resolve(__dirname, '../screenshot_glitch_trinca.png') });

  console.log('\n--- Waiting for rotation back to: DOG (red) ---');
  await waitForWord('DOG', 'word-red');

  console.log(`\nConsole errors: ${errors.length}`);
  if (errors.length > 0) {
    console.error('Errors:', errors);
    throw new Error('Console errors encountered');
  }

  await browser.close();
  console.log('\n>>> GLITCH MOTTO ENGINE PASSED 100% SUCCESFULLY! <<<');
}

main().catch(err => {
  console.error(err);
  process.exit(1);
});
