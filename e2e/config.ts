// CYPRESS_BASE_URL is kept as a fallback purely so nothing else in the bench
// (helper scripts, docs) needs to change name at the same time as the test
// framework does.
const configuredBaseURL =
	process.env.PLAYWRIGHT_BASE_URL || process.env.CYPRESS_BASE_URL;

// The browser and Node resolve the site's name differently, so they reach the
// bench differently.
//
// Chromium maps `*.localhost` to loopback itself (RFC 6761), so the browser can
// use the site's own name. Node has no such rule, and `lms.localhost` is a real
// domain in public DNS: a lookup there leaves the machine, so setup died with
// ENOTFOUND (or, worse, would log in to someone else's host). API request
// contexts therefore talk to loopback and carry the site name in a Host header.
// The browser cannot take that header instead — Chromium aborts the request with
// ERR_INVALID_ARGUMENT — which is why the default is a loopback API origin
// beside a by-name browser origin rather than one URL for both.
//
// A bench whose own name does resolve (CI's lms.test:8000) is left alone: the
// split only applies when the base URL is loopback or absent.
const LOOPBACK = "127.0.0.1";
const DEFAULT_SITE = "lms.localhost";

const isLoopback = (host: string) => host === LOOPBACK || host === "localhost";
const port = process.env.PLAYWRIGHT_PORT || "8000";
const siteName = process.env.PLAYWRIGHT_SITE_NAME || DEFAULT_SITE;

const configured = new URL(configuredBaseURL || `http://${siteName}:${port}`);
const browserPort = configured.port || port;
// The default URL is by name, so it needs the split; an explicit one only when it
// is loopback (there the browser is pointed at the site name instead).
const split = !configuredBaseURL || isLoopback(configured.hostname);

/** What the browser opens: the site by name, which Chromium resolves to loopback. */
export const baseURL = split
	? `http://${siteName}:${browserPort}`
	: configured.origin;

/** What Node's APIRequestContext opens, with {@link benchHeaders} naming the site. */
export const apiBaseURL = split
	? `http://${LOOPBACK}:${browserPort}`
	: configured.origin;

/** The site Frappe should resolve; empty when the base URL's host already names it. */
export const benchHeaders: Record<string, string> = split
	? { Host: siteName }
	: {};

export const authFile = "playwright/.auth/admin.json";
