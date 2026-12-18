// Records the short walkthrough of warehouse scenarios (Ukrainian UI) from a running MediStore
// with the demonstration data. Each scenario is its own browser context and its own clip;
// build.sh then puts the Ukrainian title in the corner and joins the clips.
//
//   BASE=http://localhost:4010 OUT=/some/dir node video/warehouse-scenarios/record.js [scene numbers]
//
// It CHANGES the data (receives, issues, approves, writes off, corrects): dump the database
// first and restore it afterwards. It also saves Ukrainian as each demo account's language.
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");

const base = process.env.BASE || "http://localhost:4010";
const OUT = process.env.OUT || path.join(__dirname, "out");
const PASS = process.env.USER_PASSWORD; // the demo password, from the environment
if (!PASS) throw new Error("set USER_PASSWORD");
const VIEW = { width: 1280, height: 800 };
const only = process.argv.slice(2).map(Number);

const ROLE = {
  store: ["store@demo.medistore.test", "Комірник (завідувач складу, уповноважена особа)"],
  picker: ["picker@demo.medistore.test", "Комплектувальник"],
  accountant: ["accountant@demo.medistore.test", "Бухгалтер з обліку запасів"],
  viewer: ["viewer@demo.medistore.test", "Аналітик запасів"],
  auditor: ["auditor@demo.medistore.test", "Аудитор"],
};

// A GTIN of the demo catalogue (Emergency bandage, tracked by lot), as in the browser tests.
const gtin = (n) => {
  const body = "09506000" + String(1340 + n).padStart(5, "0");
  const sum = [...body].reverse().reduce((a, d, i) => a + Number(d) * (i % 2 === 0 ? 3 : 1), 0);
  return body + ((10 - (sum % 10)) % 10);
};
const LOT = "LOT-2611";
const CALL = "ВИКЛИК-0457";
const DAMAGED = "BRN-2601"; // Burn dressing at Central store, available

// A visible pointer: Playwright's video shows no mouse.
const pointer = () => {
  const show = (x, y) => {
    let d = document.getElementById("__pointer");
    if (!d) {
      d = document.createElement("div");
      d.id = "__pointer";
      Object.assign(d.style, {
        position: "fixed", width: "24px", height: "24px", margin: "-12px 0 0 -12px",
        borderRadius: "50%", background: "rgba(234,88,12,.30)", border: "2px solid rgba(234,88,12,.95)",
        zIndex: 2147483647, pointerEvents: "none", transition: "transform .15s",
      });
      document.documentElement.appendChild(d);
    }
    d.style.left = x + "px";
    d.style.top = y + "px";
    return d;
  };
  addEventListener("mousemove", (e) => {
    show(e.clientX, e.clientY);
    try { sessionStorage.setItem("__pointer", JSON.stringify([e.clientX, e.clientY])); } catch {}
  }, true);
  addEventListener("mousedown", () => {
    const d = document.getElementById("__pointer");
    if (d) { d.style.transform = "scale(.55)"; setTimeout(() => (d.style.transform = ""), 200); }
  }, true);
  addEventListener("DOMContentLoaded", () => {
    try { const p = JSON.parse(sessionStorage.getItem("__pointer")); if (p) show(p[0], p[1]); } catch {}
  });
};

const wait = (p, ms) => p.waitForTimeout(ms);
async function go(p, url, ms = 1200) {
  await p.goto(base + url);
  await p.locator(".phx-connected").first().waitFor();
  await wait(p, ms);
}
// Moves the pointer to the element, then clicks it.
async function click(p, loc, ms = 500) {
  await loc.waitFor({ state: "attached", timeout: 15000 });
  await loc.scrollIntoViewIfNeeded({ timeout: 3000 }).catch(() => {});
  const box = await loc.boundingBox();
  if (box) await p.mouse.move(box.x + box.width / 2, box.y + box.height / 2, { steps: 18 });
  await wait(p, 250);
  await loc.click({ timeout: 10000 });
  await wait(p, ms);
}
async function type(p, loc, text, ms = 300) {
  await click(p, loc, 100);
  await loc.fill("");
  await loc.pressSequentially(text, { delay: 55 });
  // A live form may rewrite the field while it is typed (a trailing space, the caret): put the
  // whole text in if it came out different.
  if ((await loc.inputValue().catch(() => text)) !== text) await loc.fill(text);
  await wait(p, ms);
}
async function choose(p, select, text) {
  await click(p, select, 100);
  const value = await select.locator("option", { hasText: text }).first().getAttribute("value");
  await select.selectOption(value);
  await wait(p, 600);
}
const tree = (p) => p.getByTestId("place-tree");
async function place(p, name) {
  const row = tree(p).locator(".ms-tree-row").filter({
    has: p.locator(".ms-tree-name", { hasText: new RegExp(`^${name}$`) }),
  });
  await click(p, row.first(), 1500);
}
const gridSearch = (p) => p.getByTestId("stock-explorer").getByRole("searchbox", { name: /Пошук: товар/ });
const lines = (p) => p.getByTestId("stock-grid").locator(".wx-row");
const requestRows = (p) => p.getByTestId("list-requests").locator(".wx-row");

const state = {}; // shared between scenes (the write-off request's address)

// [title, role, run(page)]; the first `go` of each scene starts the clip.
const scenes = [
  ["Вхід у систему", "store", async (p) => {
    await go(p, "/sign-in?locale=uk");
    const f = p.locator("form", { has: p.locator("input[type=password]") }).first();
    await type(p, f.locator("input[type=email]"), ROLE.store[0]);
    await type(p, f.locator("input[type=password]"), PASS);
    await click(p, f.locator("button").last(), 0);
    await p.waitForURL((u) => !u.pathname.startsWith("/sign-in"));
    await p.locator(".phx-connected").first().waitFor();
    await wait(p, 2500);
  }, { signedOut: true }],

  ["Огляд залишків: місця, фільтри, пошук", "store", async (p) => {
    await go(p, "/", 1500);
    await place(p, "Central store");
    await wait(p, 1000);
    await click(p, p.locator('[data-quick="expired"]'), 1800);
    await click(p, p.locator('[data-quick="quarantine"]'), 1800);
    await click(p, p.locator('[data-quick="all"]'), 800);
    const search = gridSearch(p);
    await type(p, search, "Haemostatic", 2200);
  }],

  ["Приймання поставки за штрихкодом GS1", "store", async (p) => {
    await go(p, "/receive", 1000);
    await choose(p, p.locator("#delivery-location"), "Central store");
    await type(p, p.locator("input[name='delivery[reference]']"), "ВН-2026-1123");
    await type(p, p.locator("#scan"), `(01)${gtin(4)}(17)290331(10)${LOT}`, 200);
    await p.locator("#scan").press("Enter");
    await p.locator("#line-form").waitFor();
    await wait(p, 1500);
    await type(p, p.locator("#line-form input[name='line[quantity]']"), "20", 600);
    await click(p, p.locator("#line-form").getByRole("button", { name: "Прийняти" }), 1000);
    await p.locator("#received").getByText(LOT).waitFor();
    await wait(p, 2000);
    await go(p, "/", 1200);
    await type(p, gridSearch(p), LOT, 2500);
  }],

  ["Випуск з карантину: погодження уповноваженою особою", "store", async (p) => {
    await go(p, "/requests", 1500);
    await click(p, requestRows(p).filter({ hasText: "Випустити з карантину" }).first(), 0);
    await p.waitForURL(/\/requests\/[0-9a-f-]{36}/);
    await wait(p, 1500);
    await type(p, p.locator("#decision-form textarea"), "Документи поставки перевірено");
    await click(p, p.locator("#approve"), 1500);
    await click(p, p.locator("#execute"), 2500);
  }],

  ["Видача бригаді для використання", "store", async (p) => {
    await go(p, "/", 1200);
    await place(p, "Ambulance 7");
    const gauze = lines(p).filter({ hasText: "Haemostatic gauze" }).first();
    await click(p, gauze.locator("[data-action=issue]"), 1500);
    await type(p, p.locator("#movement_quantity"), "1");
    await type(p, p.locator("#movement_reference"), CALL);
    await click(p, p.getByRole("button", { name: "Записати" }), 2500);
  }],

  ["Блокування пошкодженого товару", "store", async (p) => {
    await go(p, "/", 1200);
    await place(p, "Central store");
    await type(p, gridSearch(p), DAMAGED, 1500);
    const line = lines(p).filter({ hasText: DAMAGED }).first();
    await click(p, line.locator("[data-action=block]"), 1500);
    await type(p, p.locator("#movement_quantity"), "3");
    await type(p, p.locator("#movement_reason"), "Пошкоджена упаковка");
    await click(p, p.getByRole("button", { name: "Записати" }), 2500);
  }],

  ["Запит на списання пошкодженого товару", "picker", async (p) => {
    await go(p, "/", 1200);
    await place(p, "Central store");
    await type(p, gridSearch(p), DAMAGED, 1500);
    const blocked = lines(p).filter({ hasText: DAMAGED }).filter({ has: p.locator("[data-request=write_off]") }).first();
    await click(p, blocked.locator("[data-request=write_off]"), 0);
    await p.waitForURL(/requests\/new/);
    await wait(p, 1500);
    await type(p, p.locator("#form_quantity"), "3");
    await type(p, p.locator("#form_reason"), "Пошкоджена упаковка, не придатне до використання");
    await click(p, p.getByRole("button", { name: "Зберегти" }), 0);
    await p.waitForURL(/\/requests\/[0-9a-f-]{36}$/);
    state.writeOff = new URL(p.url()).pathname;
    await wait(p, 3000);
  }],

  ["Погодження списання бухгалтером", "accountant", async (p) => {
    await go(p, "/requests?tab=open", 1500);
    const row = requestRows(p).filter({ hasText: "Списати" }).filter({ hasText: "Burn dressing" }).first();
    await click(p, row, 0);
    await p.waitForURL(/\/requests\/[0-9a-f-]{36}/);
    await wait(p, 1500);
    await type(p, p.locator("#decision-form textarea"), "Погоджено, акт списання № 12");
    await click(p, p.locator("#approve"), 2500);
  }],

  ["Виконання списання", "executor", async (p) => {
    await go(p, state.writeOff, 2000);
    await click(p, p.locator("#execute"), 3000);
  }],

  ["Журнал рухів і виправлення помилки", "store", async (p) => {
    await go(p, "/movements", 2500);
    const grid = p.getByTestId("list-movements");
    const issued = grid.locator(".wx-row", { hasText: CALL }).first();
    await click(p, issued.locator("[data-row-menu]"), 600);
    await click(p, p.getByRole("menuitem", { name: "Виправити" }).filter({ visible: true }), 1200);
    await type(p, p.locator("#panel-form input[name*=reason], #panel-form textarea").first(), "Видано помилково");
    await click(p, p.locator("#panel-form").getByRole("button", { name: "Зберегти" }), 3000);
  }],

  ["Звіт: горизонт строків придатності", "viewer", async (p) => {
    await go(p, "/reports", 1500);
    await click(p, p.locator("main a[href='/reports/expiry']"), 0);
    await p.locator(".phx-connected").first().waitFor();
    await wait(p, 3000);
    await p.mouse.wheel(0, 400);
    await wait(p, 2500);
  }],

  ["Контроль: журнал і стан запитів", "auditor", async (p) => {
    await go(p, "/movements", 3000);
    await go(p, "/requests?view=board&tab=all", 3500);
  }],
];

async function signIn(browser, role) {
  const context = await browser.newContext({ viewport: VIEW });
  const p = await context.newPage();
  await go(p, "/sign-in?locale=uk", 300);
  const f = p.locator("form", { has: p.locator("input[type=password]") }).first();
  await f.locator("input[type=email]").fill(ROLE[role][0]);
  await f.locator("input[type=password]").fill(PASS);
  await f.locator("button").last().click();
  await p.waitForURL((u) => !u.pathname.startsWith("/sign-in"));
  await go(p, "/?locale=uk", 300); // saves Ukrainian as the account's language
  const file = path.join(OUT, `.auth-${role}.json`);
  await context.storageState({ path: file });
  await context.close();
  return file;
}

// Who may execute the approved write-off: the requester (picker) or the storekeeper.
async function executor(browser, auth) {
  for (const role of ["picker", "store"]) {
    const c = await browser.newContext({ viewport: VIEW, storageState: auth[role] });
    const p = await c.newPage();
    await go(p, state.writeOff, 300);
    const can = await p.locator("#execute").count();
    await c.close();
    if (can) return role;
  }
  throw new Error("nobody can execute the write-off");
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const auth = {};
  for (const role of Object.keys(ROLE)) auth[role] = await signIn(browser, role);

  const made = [];
  for (const [i, [title, roleKey, run, opts = {}]] of scenes.entries()) {
    const n = i + 1;
    if (only.length && !only.includes(n)) continue;
    const role = roleKey === "executor" ? await executor(browser, auth) : roleKey;
    const context = await browser.newContext({
      viewport: VIEW,
      storageState: opts.signedOut ? undefined : auth[role],
      recordVideo: { dir: OUT, size: VIEW },
      locale: "uk-UA",
    });
    await context.addInitScript(pointer);
    const t0 = Date.now();
    const page = await context.newPage();
    // The clip starts when the first page is up (no blank frames).
    let ready = null;
    page.once("load", () => (ready = Date.now()));
    try {
      await run(page);
      await wait(page, 800);
    } catch (e) {
      console.error(`scene ${n} (${title}) failed:`, e.message.split("\n")[0]);
      await page.screenshot({ path: path.join(OUT, `fail-${n}.png`) });
    }
    await context.close();
    const video = await page.video().path();
    const file = path.join(OUT, `scene-${String(n).padStart(2, "0")}.webm`);
    fs.renameSync(video, file);
    made.push({ n, title, role: ROLE[role][1], file, trim: Math.max(0, ((ready || t0) - t0) / 1000 + 0.3) });
    console.log(`scene ${n}: ${title} (${role})`);
  }
  await browser.close();
  const index = path.join(OUT, "scenes.json");
  const old = fs.existsSync(index) ? JSON.parse(fs.readFileSync(index)) : [];
  const merged = [...old.filter((s) => !made.some((m) => m.n === s.n)), ...made].sort((a, b) => a.n - b.n);
  fs.writeFileSync(index, JSON.stringify(merged, null, 2));
})();
