import fs from "node:fs";
import path from "node:path";
import { test as setup } from "@playwright/test";
import { apiBaseURL, authFile, baseURL, benchHeaders } from "./config";
import { csrfToken } from "./helpers";

// Every spec used to call cy.login() before nearly every `it()`, re-authenticating
// dozens of times per run for no reason — Cypress can only run one spec file at a
// time anyway, so nothing was ever gained by it. This runs once per run: the
// storage state it writes is shared read-only by every spec via
// playwright.config.ts's `e2e` project, and specs that need their own fixtures (a
// course, a quiz, an instructor) create those themselves in `test.beforeAll`.
setup("authenticate", async ({ playwright }) => {
	const user = process.env.PLAYWRIGHT_TEST_USER || "frappe@example.com";
	const password = process.env.PLAYWRIGHT_ADMIN_PASSWORD || "admin";

	// Not the `request` fixture: its base URL is the browser's by-name origin,
	// which Node cannot resolve (see e2e/config.ts). This context reaches the
	// bench on loopback and names the site in a Host header, so the session it
	// mints belongs to the site the browser then loads.
	const request = await playwright.request.newContext({
		baseURL: apiBaseURL,
		extraHTTPHeaders: benchHeaders,
	});

	// Playwright's APIRequestContext doesn't fail-on-status-code the way
	// Cypress's cy.request() does by default: an unchecked 401 here would
	// still write an unauthenticated admin.json, and every spec sharing it
	// would then fail downstream with confusing symptoms (redirected to
	// /login, elements not found) instead of one clear setup failure.
	const response = await request.post("/api/method/login", {
		form: { usr: user, pwd: password },
	});
	if (!response.ok()) {
		throw new Error(
			`Login as ${user} failed: ${response.status()} ${await response.text()}`
		);
	}

	// Login leaves the session without a CSRF token; the first page render
	// mints one (frappe.sessions.get_csrf_token). Left to the specs, two
	// workers opening /lms at once on this shared session each minted their
	// own, the later write won, and the other page failed every POST with
	// CSRFTokenError. Minting it here, before any worker starts, means every
	// page reuses the same token.
	await csrfToken(request);

	const state = await request.storageState();
	await request.dispose();

	// The login ran on loopback, so its host-only cookies name 127.0.0.1. The
	// browser loads the site by name, and a cookie is only sent to the host it
	// was issued for, so point them at the site's own host.
	const siteHost = new URL(baseURL).hostname;
	for (const cookie of state.cookies) cookie.domain = siteHost;

	// The onboarding help modal opens on every fresh page until the browser
	// remembers the checklist as done, and it covers what the specs click.
	state.origins.push({
		origin: new URL(baseURL).origin,
		localStorage: [
			{ name: `isOnboardingStepsCompletedlearning${user}`, value: "true" },
		],
	});
	fs.mkdirSync(path.dirname(authFile), { recursive: true });
	fs.writeFileSync(authFile, JSON.stringify(state));
});
