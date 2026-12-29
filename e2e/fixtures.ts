import { test as base, expect } from "@playwright/test";

// Cypress fails whatever test is running the instant the page throws an
// uncaught exception — that's what turned the missing-courseName bug into a
// hard test failure instead of a silent no-op. Playwright doesn't do this by
// default, so replicate it: every spec importing `test` from here gets the
// same behavior, with the same one exemption the old cypress/support/e2e.js
// carved out.
//
// "ResizeObserver loop completed with undelivered notifications" is a
// notification that the observer callbacks didn't settle inside one frame,
// not a thrown exception — nothing is broken and the app carries on. It
// fires on the combobox dropdowns that reposition themselves inside a
// dialog, and which test it hits is down to timing.
const IGNORED = /ResizeObserver loop/;

// Console errors and warnings fail the test too, except these app messages,
// each a known app bug to fix rather than noise to keep:
// - CourseDetail renders its Student View link for a lesson just created,
//   before the outline reload gives it a position (resolveTarget returns an
//   empty chapterNumber), and vue-router throws resolving it.
const KNOWN_CONSOLE = [
	/Missing required param "chapterNumber"/,
	// Signing in as an account that is not activated yet is refused with a 401,
	// which the browser logs. The rejection is what the guest spec asserts.
	/Failed to load resource: the server responded with a status of 401 \(Unauthorized\).*\/api\/method\/login/i,
	// Chromium emits this when a WebGPU caller requests a power preference on Windows.
	/The powerPreference option is currently ignored when calling requestAdapter\(\) on Windows/,
];

// The course's preview video is a YouTube embed. Its player, and Chromium on
// its behalf (no source URL), warn that headless has no GPU; neither is the
// app's.
const THIRD_PARTY = /^https:\/\/www\.youtube\.com\//;
const HEADLESS_GPU = /Failed to create WebGPU Context Provider/;

// socket.io opens one upgrade probe per page load. A full-page navigation soon
// after — the specs do several — closes it mid-handshake, and Chromium's
// network stack reports that as this warning. It is the browser talking about a
// connection the app's next page makes again, not an app console call: the
// socket reconnects on load.
const WS_TEARDOWN =
	/WebSocket connection to .* failed: WebSocket is closed before the connection is established/;

// The bench the role suite runs against has no realtime (socket.io) service
// listening, so the SPA's realtime connection is refused. That is the
// deployment, not the page under test.
// The failing resource's own URL is in the console message's location, not in
// its text, so both halves are checked.
const isNoRealtimeFailure = (text: string, source: string) =>
	/socket\.io/.test(source) && /status of 400 \(Bad Request\)/.test(text);

// A lazy-loaded chunk the browser had to re-fetch after the local network
// changed under it. The next navigation loads the same chunk again; no page
// code failed.
const NETWORK_CHANGED =
	/Failed to load resource: net::ERR_NETWORK_CHANGED \(.*\/assets\//;

export const test = base.extend({
	page: async ({ page }, use, testInfo) => {
		const errors: Error[] = [];
		page.on("pageerror", (error) => {
			if (IGNORED.test(error.message)) return;
			errors.push(error);
		});
		// frappe's telemetry client loads from the internet, so whether it
		// arrives depends on the runner's network. Serve it empty instead.
		await page.route("https://pulse.m.frappe.cloud/**", (route) =>
			route.fulfill({ contentType: "application/javascript", body: "" })
		);
		const consoleMessages: string[] = [];
		page.on("console", (msg) => {
			if (msg.type() !== "error" && msg.type() !== "warning") return;
			const text = msg.text();
			const source = msg.location().url;
			if (
				IGNORED.test(text) ||
				KNOWN_CONSOLE.some((re) => re.test(`${text} (${source})`))
			) {
				return;
			}
			if (
				THIRD_PARTY.test(source) ||
				HEADLESS_GPU.test(text) ||
				WS_TEARDOWN.test(text) ||
				isNoRealtimeFailure(text, source) ||
				NETWORK_CHANGED.test(text)
			)
				return;
			consoleMessages.push(`[${msg.type()}] ${text} (${source})`);
		});

		await use(page);

		// dialogLayering.ts keeps a bounded ring of its own restack() calls in
		// window.__dialogLayeringDebug specifically for the covered-overlay bug
		// in HANDOVER-lms-settings-dialog-bug.md, which only ever reproduces in
		// CI. Nothing surfaced it before now: attach it to the HTML report (does
		// what the trace can't — shows every restack(), not just the failing
		// click) and print it to the job log too, since the report artifact
		// needs a manual `gh run download` to inspect.
		if (testInfo.status !== testInfo.expectedStatus) {
			const debugLog = await page
				.evaluate(
					() =>
						(window as unknown as Record<string, unknown>).__dialogLayeringDebug
				)
				.catch(() => undefined);
			if (debugLog) {
				console.log(
					`[dialogLayeringDebug] ${testInfo.title}:`,
					JSON.stringify(debugLog)
				);
				await testInfo.attach("dialog-layering-debug", {
					body: JSON.stringify(debugLog, null, 2),
					contentType: "application/json",
				});
			}
		}

		expect(
			errors,
			`Uncaught exception(s) from the page: ${errors
				.map((e) => e.message)
				.join("; ")}`
		).toEqual([]);
		expect(consoleMessages, "Console errors or warnings from the page").toEqual(
			[]
		);
	},
});

export { expect };
