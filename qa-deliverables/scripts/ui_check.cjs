const { chromium } = require("@playwright/test");
const fs = require("fs");
const path = require("path");

const BASE = "http://lms.localhost:8000";
const EMAIL = "qa.course.tester@example.com";
const PASSWORD = "Qa!2026Learner#Lms";
const OUT = path.join("qa-deliverables", "reports", "screenshots");
fs.mkdirSync(OUT, { recursive: true });

async function login(page) {
	await page.goto(BASE + "/login", {
		waitUntil: "domcontentloaded",
		timeout: 60000,
	});
	await page.fill("#login_email", EMAIL);
	await page.fill("#login_password", PASSWORD);
	await Promise.all([
		page.waitForURL(/\/lms/, { timeout: 60000 }).catch(() => {}),
		page.click('button.btn-login, button[type="submit"]'),
	]);
	await page.waitForTimeout(4000);
}

async function snap(browser, name, viewport, isMobile) {
	const context = await browser.newContext({
		viewport,
		isMobile,
		deviceScaleFactor: 1,
	});
	const page = await context.newPage();
	const consoleErrors = [];
	page.on("console", (m) => {
		if (m.type() === "error") consoleErrors.push(m.text().slice(0, 200));
	});
	page.on("pageerror", (e) =>
		consoleErrors.push("pageerror: " + String(e).slice(0, 200))
	);
	const result = { name, viewport, pages: [] };
	try {
		await login(page);
		result.urlAfterLogin = page.url();
		for (const [label, url] of [
			["course", BASE + "/lms/courses/care-induction"],
			["lesson", BASE + "/lms/courses/care-induction/learn/1-1"],
			["knowledge-check", BASE + "/lms/courses/care-induction/learn/1-2"],
		]) {
			await page.goto(url, { waitUntil: "domcontentloaded", timeout: 60000 });
			await page.waitForTimeout(5000);
			const metrics = await page.evaluate(() => ({
				title: document.title,
				h1: (document.querySelector("h1")?.innerText || "").slice(0, 120),
				bodyText: (document.body.innerText || "").slice(0, 300),
				scrollWidth: document.documentElement.scrollWidth,
				innerWidth: window.innerWidth,
				hasQuiz: !!document.querySelector(
					'.quiz, [class*="quiz"], [data-quiz]'
				),
			}));
			const file = path.join(OUT, `care-induction-${label}-${name}.png`);
			await page.screenshot({ path: file });
			result.pages.push({
				label,
				url: page.url(),
				screenshot: file.replace(/\\/g, "/"),
				overflowX: metrics.scrollWidth > metrics.innerWidth + 1,
				metrics,
			});
		}
	} catch (e) {
		result.error = String(e).slice(0, 500);
	}
	result.consoleErrors = consoleErrors.slice(0, 10);
	await context.close();
	return result;
}

(async () => {
	const browser = await chromium.launch({
		headless: true,
		channel: "chrome",
		args: [
			"--host-resolver-rules=MAP lms.localhost 127.0.0.1",
			"--disable-features=msEdgeTranslate",
		],
	});
	const results = [];
	results.push(
		await snap(browser, "desktop", { width: 1366, height: 900 }, false)
	);
	results.push(
		await snap(browser, "mobile", { width: 390, height: 844 }, true)
	);
	await browser.close();
	fs.writeFileSync(
		path.join("qa-deliverables", "reports", "ui-check.json"),
		JSON.stringify(results, null, 2)
	);
	for (const r of results) {
		console.log(
			"UI_RESULT",
			r.name,
			r.error || "ok",
			"pages",
			r.pages.length,
			"consoleErrors",
			(r.consoleErrors || []).length
		);
		for (const p of r.pages || [])
			console.log(
				"PAGE",
				r.name,
				p.label,
				p.url,
				"overflowX=",
				p.overflowX,
				"h1=",
				p.metrics.h1,
				"quiz=",
				p.metrics.hasQuiz
			);
		for (const e of r.consoleErrors || [])
			console.log("CONSOLE_ERR", r.name, e);
	}
})();
