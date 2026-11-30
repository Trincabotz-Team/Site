const { chromium } = require('playwright');
const path = require('path');

async function main() {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });

  const errors = [];
  page.on('pageerror', err => errors.push(err.toString()));

  const filePath = 'file://' + path.resolve(__dirname, '../index.html');
  await page.goto(filePath, { waitUntil: 'load', timeout: 15000 });

  console.log('--- Testing Initial Language (PT) ---');
  let htmlLang = await page.getAttribute('html', 'lang');
  let btnLabel = await page.innerText('#lang-toggle-label');
  let heroTitle2 = await page.innerText('[data-i18n="hero_title_2"]');
  let navAbout = await page.innerText('[data-i18n="nav_about"]');
  let searchPh = await page.getAttribute('#project-search-input', 'placeholder');
  console.log(`HTML lang: ${htmlLang}, Button: ${btnLabel}`);
  console.log(`Hero Title 2: ${heroTitle2}`);
  console.log(`Nav About: ${navAbout}`);
  console.log(`Search Placeholder: ${searchPh}`);

  if (btnLabel !== 'PT') throw new Error(`Expected PT, got ${btnLabel}`);
  if (!heroTitle2.includes('COMBATE')) throw new Error('Expected Portuguese combat title');

  await page.screenshot({ path: path.resolve(__dirname, '../screenshot_lang_pt.png') });

  console.log('\n--- Testing Switch to English (EN) ---');
  await page.click('#lang-toggle-btn');
  await page.waitForTimeout(300);

  htmlLang = await page.getAttribute('html', 'lang');
  btnLabel = await page.innerText('#lang-toggle-label');
  let heroTitle1 = await page.innerText('[data-i18n="hero_title_1"]');
  heroTitle2 = await page.innerText('[data-i18n="hero_title_2"]');
  navAbout = await page.innerText('[data-i18n="nav_about"]');
  searchPh = await page.getAttribute('#project-search-input', 'placeholder');
  console.log(`HTML lang: ${htmlLang}, Button: ${btnLabel}`);
  console.log(`Hero Title: ${heroTitle1} ${heroTitle2}`);
  console.log(`Nav About: ${navAbout}`);
  console.log(`Search Placeholder: ${searchPh}`);

  if (btnLabel !== 'EN') throw new Error(`Expected EN, got ${btnLabel}`);
  if (htmlLang !== 'en') throw new Error(`Expected lang=en, got ${htmlLang}`);
  if (navAbout.toUpperCase() !== 'ABOUT') throw new Error(`Expected About, got ${navAbout}`);

  await page.screenshot({ path: path.resolve(__dirname, '../screenshot_lang_en.png') });

  // Test Robot Modal in EN
  await page.evaluate(() => openRobotModal('asterion'));
  await page.waitForTimeout(300);
  let modalContent = await page.innerText('#robot-modal-content');
  const upperModal = modalContent.toUpperCase();
  console.log('\nModal in EN:');
  console.log('Contains "WEAPON / PRINCIPLE":', upperModal.includes('WEAPON / PRINCIPLE'));
  console.log('Contains "ARMOR / MATERIAL":', upperModal.includes('ARMOR / MATERIAL'));
  console.log('Contains "SPECIFICATIONS & MANUFACTURING":', upperModal.includes('SPECIFICATIONS & MANUFACTURING'));

  if (!upperModal.includes('WEAPON / PRINCIPLE')) throw new Error('Expected English weapon label in modal');

  await page.screenshot({ path: path.resolve(__dirname, '../screenshot_modal_en.png') });
  await page.evaluate(() => closeRobotModal());
  await page.waitForTimeout(200);

  console.log('\n--- Testing Switch to Spanish (ES) ---');
  await page.click('#lang-toggle-btn');
  await page.waitForTimeout(300);

  htmlLang = await page.getAttribute('html', 'lang');
  btnLabel = await page.innerText('#lang-toggle-label');
  heroTitle1 = await page.innerText('[data-i18n="hero_title_1"]');
  heroTitle2 = await page.innerText('[data-i18n="hero_title_2"]');
  navAbout = await page.innerText('[data-i18n="nav_about"]');
  searchPh = await page.getAttribute('#project-search-input', 'placeholder');
  console.log(`HTML lang: ${htmlLang}, Button: ${btnLabel}`);
  console.log(`Hero Title: ${heroTitle1} ${heroTitle2}`);
  console.log(`Nav About: ${navAbout}`);
  console.log(`Search Placeholder: ${searchPh}`);

  if (btnLabel !== 'ES') throw new Error(`Expected ES, got ${btnLabel}`);
  if (htmlLang !== 'es') throw new Error(`Expected lang=es, got ${htmlLang}`);
  if (navAbout.toUpperCase() !== 'ACERCA') throw new Error(`Expected Acerca, got ${navAbout}`);

  await page.screenshot({ path: path.resolve(__dirname, '../screenshot_lang_es.png') });

  // Test Robot Modal in ES
  await page.evaluate(() => openRobotModal('celeritas'));
  await page.waitForTimeout(300);
  let modalContentEs = await page.innerText('#robot-modal-content');
  const upperModalEs = modalContentEs.toUpperCase();
  console.log('\nModal in ES:');
  console.log('Contains "ARMA / PRINCIPIO":', upperModalEs.includes('ARMA / PRINCIPIO'));
  console.log('Contains "BLINDAJE / MATERIAL":', upperModalEs.includes('BLINDAJE / MATERIAL'));
  console.log('Contains "ESPECIFICACIONES & MANUFACTURA":', upperModalEs.includes('ESPECIFICACIONES & MANUFACTURA'));

  if (!upperModalEs.includes('BLINDAJE / MATERIAL')) throw new Error('Expected Spanish armor label in modal');

  await page.screenshot({ path: path.resolve(__dirname, '../screenshot_modal_es.png') });
  await page.evaluate(() => closeRobotModal());
  await page.waitForTimeout(200);

  console.log('\n--- Testing Cycle Back to PT ---');
  await page.click('#lang-toggle-btn');
  await page.waitForTimeout(300);
  btnLabel = await page.innerText('#lang-toggle-label');
  console.log(`Button after 3rd click: ${btnLabel}`);
  if (btnLabel !== 'PT') throw new Error(`Expected PT after cycle, got ${btnLabel}`);

  console.log('\n--- Testing Mobile Viewport Dock Labels ---');
  await page.setViewportSize({ width: 375, height: 812 });
  await page.waitForTimeout(200);
  let dockPt = await page.innerText('#mobile-dock');
  console.log('Mobile Dock PT:', dockPt.replace(/\n+/g, ' ').trim());

  await page.click('#lang-toggle-btn'); // to EN
  await page.waitForTimeout(200);
  let dockEn = await page.innerText('#mobile-dock');
  console.log('Mobile Dock EN:', dockEn.replace(/\n+/g, ' ').trim());

  await page.click('#lang-toggle-btn'); // to ES
  await page.waitForTimeout(200);
  let dockEs = await page.innerText('#mobile-dock');
  console.log('Mobile Dock ES:', dockEs.replace(/\n+/g, ' ').trim());

  console.log(`\nConsole errors: ${errors.length}`);
  if (errors.length > 0) {
    console.error('Console errors:', errors);
    throw new Error('Console errors encountered');
  }

  await browser.close();
  console.log('\n>>> ALL TRILINGUAL I18N TESTS PASSED 100%! <<<');
}

main().catch(err => {
  console.error(err);
  process.exit(1);
});
