// Prints deck.html (build.py) to PDF and every slide to PNG (for video.sh), with Playwright's Chromium.
//
//   node presentations/mem-mini-app/render.js [png-dir]
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");
const png = process.argv[2] || path.join(__dirname, "frames");

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
  await page.goto("file://" + path.join(__dirname, "deck.html"));
  await page.waitForLoadState("networkidle");
  await page.evaluate(() => document.fonts.ready);
  const pdf = path.join(__dirname, "MediMilStock-MEM-mini-app-uk.pdf");
  await page.pdf({ path: pdf, width: "1920px", height: "1080px", printBackground: true, preferCSSPageSize: true });
  console.log("wrote", pdf);
  fs.mkdirSync(png, { recursive: true });
  const slides = await page.locator("section.slide").all();
  for (let i = 0; i < slides.length; i++) {
    await slides[i].screenshot({ path: path.join(png, `slide-${String(i + 1).padStart(2, "0")}.png`) });
  }
  console.log("wrote", slides.length, "PNG to", png);
  await browser.close();
})();
