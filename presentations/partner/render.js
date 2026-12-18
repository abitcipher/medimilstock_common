// Prints the presentation HTML (build.py) to PDF with Playwright's Chromium.
//
//   node presentations/partner/render.js
const path = require("path");
const { chromium } = require("playwright");

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const lang of ["en", "uk"]) {
    await page.goto("file://" + path.join(__dirname, `medistore-${lang}.html`));
    await page.waitForLoadState("networkidle");
    await page.evaluate(() => document.fonts.ready); // Manrope, Inter, JetBrains Mono (Google Fonts)
    const file = path.join(__dirname, `MediStore-partner-presentation-${lang}.pdf`);
    await page.pdf({ path: file, format: "A4", landscape: true, printBackground: true, preferCSSPageSize: true });
    console.log("wrote", file);
  }
  await browser.close();
})();
