// Screenshots for the third edition of the presentation (build.py), from a running MediStore
// with the demonstration data. Writes img/<lang>/<name>.jpg and img/common/<name>.jpg.
//
//   BASE=http://localhost:4010 node presentations/partner/shots-v3.js [name ...]
//
// Signs in as the demo owner (system administrator: every page). Read-only: scans into the
// receiving form, plans a restock and opens the rule editor, but never saves or records anything.
// With names, only those shots are taken (e.g. `node shots-v3.js fleet rule-editor`).
const path = require("path");
const fs = require("fs");
const { chromium, devices } = require("playwright");

const base = process.env.BASE || "http://localhost:4010";
const user = process.env.USER_EMAIL || "owner@demo.medistore.test";
const pass = process.env.USER_PASSWORD; // the demo password, from the environment
if (!pass) throw new Error("set USER_PASSWORD");
const VENT_GTIN = process.env.VENT_GTIN || "09506000135021";
const only = process.argv.slice(2);
const VIEW = { width: 1440, height: 900 };

const file = (dir, name) => {
  fs.mkdirSync(path.join(__dirname, "img", dir), { recursive: true });
  return path.join(__dirname, "img", dir, `${name}.jpg`);
};
const snap = (page, dir, name, opts = {}) =>
  page.screenshot({ path: file(dir, name), type: "jpeg", quality: 90, ...opts });

async function signIn(page) {
  await page.goto(base + "/sign-in?locale=en");
  await page.locator(".phx-connected").first().waitFor();
  const form = page.locator("form", { has: page.getByRole("button", { name: "Sign in" }) });
  await form.locator("input[type=email]").fill(user);
  await form.locator("input[type=password]").fill(pass);
  await form.getByRole("button", { name: "Sign in" }).click();
  await page.waitForURL((u) => !u.pathname.startsWith("/sign-in"));
}

async function visit(page, p, lang, wait = 1800) {
  await page.goto(base + p + (p.includes("?") ? "&" : "?") + `locale=${lang}`);
  await page.locator(".phx-connected").first().waitFor();
  await page.waitForTimeout(wait);
}

async function chooseForm(page, form) {
  await page.locator("#report-form-input").selectOption(form);
  await page.waitForTimeout(1800);
}

// name → async (page, lang, dir). Each runs on its own; a failure is reported and skipped.
const desktop = {
  stock: async (p, l, d) => { await visit(p, "/", l, 2500); await snap(p, d, "stock"); },
  receive: async (p, l, d) => {
    await visit(p, "/receive", l);
    const sel = p.locator("#delivery-location");
    await sel.selectOption(await sel.locator("option", { hasText: "Central store" }).first().getAttribute("value"));
    await p.locator("input[name='delivery[reference]']").fill("DN-2026-118");
    for (const sn of ["HT1-55012", "HT1-55013"]) {
      await p.locator("#scan").fill(`(01)${VENT_GTIN}(21)${sn}`);
      await p.locator("#scan").press("Enter");
      await p.locator(`[data-serial='${sn}']`).waitFor();
    }
    await p.waitForTimeout(500);
    await snap(p, d, "receive");
  },
  movements: async (p, l, d) => { await visit(p, "/movements", l, 2500); await snap(p, d, "movements"); },
  "requests-board": async (p, l, d) => { await visit(p, "/requests?view=board&tab=all", l, 2500); await snap(p, d, "requests-board"); },
  request: async (p, l, d) => {
    // A card on the board opens its request (the first one waiting for approval).
    await visit(p, "/requests?view=board", l, 2500);
    await p.getByText(/REQ-/).first().click();
    await p.waitForURL(/\/requests\/[0-9a-f-]{36}/);
    await p.locator("#request-steps").waitFor();
    await p.waitForTimeout(800);
    await snap(p, d, "request");
  },
  catalogue: async (p, l, d) => { await visit(p, "/catalogue", l); await snap(p, d, "catalogue"); },
  design: async (p, l, d) => { await visit(p, "/catalogue/design", l); await snap(p, d, "design"); },
  unit: async (p, l, d) => {
    await visit(p, "/units", l);
    await p.locator("#units").getByRole("link", { name: "Mercedes-Benz Sprinter 316", exact: true }).first().click();
    await p.locator("#unit-status").waitFor();
    await p.waitForTimeout(600);
    await snap(p, d, "unit");
  },
  "work-order": async (p, l, d) => {
    await visit(p, "/maintenance", l);
    await p.locator("#orders-filter select[name=show]").selectOption("all");
    await p.waitForTimeout(600);
    const row = p.locator("#orders tr", { hasText: "IEC 62353" });
    await (await row.count() ? row : p.locator("#orders tr").nth(1)).getByRole("link").first().click();
    await p.locator("#order-outcome").waitFor();
    await p.waitForTimeout(500);
    await snap(p, d, "work-order");
  },
  maintenance: async (p, l, d) => { await visit(p, "/maintenance", l); await snap(p, d, "maintenance"); },
  locations: async (p, l, d) => { await visit(p, "/locations", l, 2500); await snap(p, d, "locations"); },
  fleet: async (p, l, d) => { await visit(p, "/fleet", l, 3500); await snap(p, d, "fleet"); },
  "fleet-nearest": async (p, l, d) => {
    await visit(p, "/fleet", l, 3500);
    const box = await p.locator("#fleet-map").boundingBox();
    await p.mouse.click(box.x + box.width * 0.42, box.y + box.height * 0.42);
    await p.locator("#nearest").waitFor();
    const seal = await p.locator("#item_id option", { hasText: /Chest seal|оклюз/i }).first().getAttribute("value");
    await p.selectOption("#item_id", seal);
    await p.waitForTimeout(1200);
    await p.locator("#nearest").scrollIntoViewIfNeeded();
    await snap(p, d, "fleet-nearest");
  },
  "vehicle-plan": async (p, l, d) => {
    await visit(p, "/fleet", l, 2000);
    await p.locator("a", { hasText: "AMB-7" }).first().click();
    await p.locator("#call-sign").waitFor();
    await p.waitForTimeout(2000);
    await snap(p, d, "vehicle");
    await p.click("#plan-restock");
    await p.locator("#restock-plan").waitFor();
    await p.locator("#restock-plan").scrollIntoViewIfNeeded();
    await p.waitForTimeout(500);
    await snap(p, d, "vehicle-plan");
  },
  kits: async (p, l, d) => { await visit(p, "/kits", l); await snap(p, d, "kits"); },
  rules: async (p, l, d) => { await visit(p, "/rules", l); await snap(p, d, "rules"); },
  "rule-map": async (p, l, d) => {
    await visit(p, "/rules/kit_mandatory_complete", l, 2500);
    await snap(p, d, "rule-map");
    await visit(p, "/rules/request_approval", l, 2500);
    await snap(p, d, "rule-map-approval");
  },
  "rule-editor": async (p, l, d) => {
    await visit(p, "/rules/request_approval/edit", l, 4000);
    await snap(p, d, "rule-editor");
  },
  reports: async (p, l, d) => { await visit(p, "/reports", l); await snap(p, d, "reports"); },
  "report-expiry": async (p, l, d) => {
    await visit(p, "/reports/expiry", l, 2000);
    await chooseForm(p, "stacked-bar");
    await snap(p, d, "report-expiry");
  },
  "report-consumption": async (p, l, d) => {
    await visit(p, "/reports/consumption", l, 2000);
    await chooseForm(p, "bar");
    await snap(p, d, "report-consumption");
  },
  "report-categories": async (p, l, d) => {
    await visit(p, "/reports/categories", l, 2000);
    await chooseForm(p, "sunburst");
    await snap(p, d, "report-categories");
  },
  "report-stock-on": async (p, l, d) => {
    await visit(p, "/reports/stock_on", l, 2000);
    await chooseForm(p, "stacked-bar");
    await snap(p, d, "report-stock-on");
  },
  scheduler: async (p, l, d) => {
    await visit(p, "/settings/jobs", l, 2500);
    await snap(p, d, "scheduler");
    await p.locator("#jobs-timeline").scrollIntoViewIfNeeded();
    await p.evaluate(() => window.scrollBy(0, -60));
    await p.waitForTimeout(800);
    await snap(p, d, "scheduler-timeline");
  },
  settings: async (p, l, d) => { await visit(p, "/settings", l); await snap(p, d, "settings"); },
  profile: async (p, l, d) => { await visit(p, "/settings/me", l); await snap(p, d, "profile"); },
  reference: async (p, l, d) => { await visit(p, "/settings/reference", l); await snap(p, d, "reference"); },
  accounts: async (p, l, d) => { await visit(p, "/accounts", l, 2500); await snap(p, d, "accounts"); },
};

// Shots that do not depend on the interface language.
const common = {
  beam: async (p) => {
    await p.goto(base + "/dev/dashboard/home");
    await p.waitForTimeout(3000);
    await snap(p, "common", "beam");
    await p.goto(base + "/dev/dashboard/processes?limit=50&sort_by=memory");
    await p.waitForTimeout(3000);
    await snap(p, "common", "beam-processes");
  },
  api: async (p) => {
    await p.goto(base + "/api/json/swaggerui");
    await p.waitForTimeout(3500);
    await snap(p, "common", "api");
  },
  rtl: async (p) => { await visit(p, "/", "yi", 2500); await snap(p, "common", "rtl"); },
};

const want = (n) => only.length === 0 || only.includes(n);

async function runAll(page, table, args) {
  for (const [name, fn] of Object.entries(table)) {
    if (!want(name)) continue;
    try { await fn(page, ...args); console.log("ok", args[1] || "common", name); }
    catch (e) { console.log("FAIL", args[1] || "common", name, e.message.split("\n")[0]); }
  }
}

(async () => {
  const browser = await chromium.launch();
  for (const lang of ["en", "uk"]) {
    const ctx = await browser.newContext({ viewport: VIEW, deviceScaleFactor: 1.5, colorScheme: "light" });
    const page = await ctx.newPage();
    await signIn(page);
    await runAll(page, desktop, [lang, lang]);
    await ctx.close();

    // Dark theme (the theme follows the system unless the person chose one).
    if (want("dark")) {
      const dark = await browser.newContext({ viewport: VIEW, deviceScaleFactor: 1.5, colorScheme: "dark" });
      const dp = await dark.newPage();
      await signIn(dp);
      try {
        await visit(dp, "/fleet", lang, 3500); await snap(dp, lang, "dark-fleet");
        await visit(dp, "/reports/categories", lang, 2000); await chooseForm(dp, "treemap"); await snap(dp, lang, "dark-report");
        console.log("ok", lang, "dark");
      } catch (e) { console.log("FAIL", lang, "dark", e.message.split("\n")[0]); }
      await dark.close();
    }

    // The crew's phone.
    if (want("phone")) {
      const phone = await browser.newContext({ ...devices["Pixel 7"], colorScheme: "light" });
      const pp = await phone.newPage();
      await signIn(pp);
      try {
        await visit(pp, "/fleet", lang, 1500);
        await pp.locator("a", { hasText: "AMB-12" }).first().click();
        await pp.locator("#call-sign").waitFor();
        await pp.waitForTimeout(2000);
        await snap(pp, lang, "phone");
        await visit(pp, "/requests", lang, 2000); await snap(pp, lang, "phone-requests");
        await visit(pp, "/reports/expiry", lang, 2500); await snap(pp, lang, "phone-report");
        console.log("ok", lang, "phone");
      } catch (e) { console.log("FAIL", lang, "phone", e.message.split("\n")[0]); }
      await phone.close();
    }
  }

  if (Object.keys(common).some(want)) {
    const ctx = await browser.newContext({ viewport: VIEW, deviceScaleFactor: 1.5, colorScheme: "light" });
    const page = await ctx.newPage();
    await signIn(page);
    await runAll(page, common, []);
    await ctx.close();
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
