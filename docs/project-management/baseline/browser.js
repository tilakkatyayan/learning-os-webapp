// Offline Chromium replay. Every browser request is intercepted.
const { chromium } = require("playwright")
const assert = require("node:assert/strict")
const { html, sample, error } = JSON.parse(require("node:fs").readFileSync(0, "utf8"))
const origin = "http://fixture.invalid"
function measure(id, ok, observation) {
  console.log(id, ok ? "PASS" : "FAIL", observation)
}
async function run() {
  const browser = await chromium.launch({ executablePath: "/usr/bin/chromium", headless: true })
  try {
    const page = await browser.newPage({ serviceWorkers: "block" })
    page.setDefaultTimeout(5000)
    const unexpected = []
    let outage = false
    page.on("pageerror", e => unexpected.push(e.name))
    await page.context().route("**/*", route => {
      const req = route.request()
      const url = new URL(req.url())
      if (req.method() === "GET" && url.origin === origin) {
        if (url.pathname === "/") return route.fulfill({ contentType: "text/html; charset=utf-8", body: html })
        if (url.pathname === "/api/health") return route.fulfill({ json: { ok: true, airtable_configured: true } })
        if (url.pathname === "/api/state") return route.fulfill(outage
          ? { status: 502, json: error } : { json: sample })
      }
      unexpected.push([req.method(), url.pathname])
      return route.abort()
    })
    await page.goto(origin)
    await page.waitForSelector("#health .stat")
    const label = await page.innerText("#health .stat")
    const width = await page.$eval(".progress i", el => el.style.width)
    measure("CONF-01", label === width, { label, width })
    const tabs = (await page.locator(".nav button").allTextContents()).map(t => t.replace(/[^A-Za-z]/g, ""))
    const forms = await page.locator("form, input, select, textarea").count()
    console.log("Inventory", tabs, "form controls", forms)
    const tab = name => page.locator(".nav button", { hasText: name }).click()
    await tab("Projects")
    const decision = await page.innerText("#projectDecision")
    const portfolio = await page.innerText("#projectList")
    measure("PROJ-01", portfolio.includes("Model") && decision.includes("Linked project record"), "Portfolio and join")
    const goal = sample.project_decisions[0].goal
    measure("GOAL-01", Boolean(goal) && decision.includes(goal), { goal, decision })
    await tab("Radar")
    const cards = await page.locator("#radarList .project").allInnerTexts()
    measure("RAD-01", cards.length === 12 && cards.every((s, i) => s.startsWith("Item " + i + "\n")), cards.length)
    measure("RAD-02", /relevance 0/.test(cards[0]), cards[0])
    await tab("Home")
    await page.locator("#homeState button").click()
    await page.locator("#missionCard button").click()
    await page.locator("#toast").waitFor()
    measure("MODE-01", (await page.innerText("#missionCard")).includes("Begin Visualize")
      && (await page.innerText("#toast")).includes("placeholder"), "Default mode and placeholder")
    outage = true
    await page.reload()
    await page.waitForSelector("#homeState.error")
    const greeting = await page.innerText("#greeting")
    const hint = (await page.innerText("#homeState")).includes("AIRTABLE_TOKEN")
    measure("ERR-03", !greeting.includes("Loading") && !hint, { greeting, tokenAdvice: hint })
    assert.deepEqual(unexpected, [])
  } finally {
    await browser.close()
  }
}
run().catch(e => { console.error(e); process.exitCode = 1 })
