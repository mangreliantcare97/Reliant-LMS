// Vite config for `docker/live-frontend.sh`, for a checkout that is not inside a
// Frappe bench: `frontend/src/socket.js` imports
// `../../../../sites/common_site_config.json`, which lands above this repo and
// stops dev with "Failed to resolve import". Everything else is the app's config.
import fs from "node:fs";
import path from "node:path";
import baseConfig from "../frontend/vite.config.js";

const STUB_ID = "\0lms-standalone-common-site-config";

// The bench file when there is one (a worktree beside a bench), otherwise the
// socketio port the demo compose file publishes.
function commonSiteConfig() {
	return {
		name: "lms-standalone-common-site-config",
		enforce: "pre",
		resolveId(source) {
			if (source.endsWith("sites/common_site_config.json")) return STUB_ID;
		},
		load(id) {
			if (id !== STUB_ID) return;
			const file = path.resolve(
				import.meta.dirname,
				"../sites/common_site_config.json"
			);
			const config = fs.existsSync(file)
				? JSON.parse(fs.readFileSync(file, "utf8"))
				: { socketio_port: 9000 };
			return [
				`export const socketio_port = ${JSON.stringify(
					config.socketio_port ?? 9000
				)}`,
				`export default ${JSON.stringify(config)}`,
			].join("\n");
		},
	};
}

// Frappe chooses the site from the Host header, and the dev shell is opened at
// localhost:8080, where that header names no site: every /api call answers
// "localhost does not exist". Naming the demo site explicitly sends the dev
// server's requests to the same site the Docker stack serves on :8000.
const SITE = process.env.LMS_DEV_SITE || "lms.localhost";

// Runs after frappe-ui's proxy plugin has registered its entries, so the header
// reaches every proxied path, not just the /scorm one this file adds.
function proxySiteHeader() {
	return {
		name: "lms-standalone-proxy-site-header",
		enforce: "post",
		config(config) {
			for (const options of Object.values(config.server?.proxy ?? {})) {
				options.headers = {
					...options.headers,
					"X-Frappe-Site-Name": SITE,
				};
			}
		},
	};
}

export default async function config(env) {
	const resolved = await baseConfig(env);
	resolved.plugins.push(commonSiteConfig(), proxySiteHeader());
	return resolved;
}
