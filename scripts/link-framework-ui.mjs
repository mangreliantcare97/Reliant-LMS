import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const appDir = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const frameworkDir = path.resolve(appDir, "..", "frappe", "frappe");
const linkPath = path.join(
	appDir,
	"frontend",
	"node_modules",
	"@framework",
	"frappe"
);

if (!fs.existsSync(frameworkDir)) {
	process.exit(0);
}

fs.mkdirSync(path.dirname(linkPath), { recursive: true });
try {
	if (fs.lstatSync(linkPath).isSymbolicLink()) {
		fs.unlinkSync(linkPath);
	}
} catch {
	// The link does not exist yet.
}
fs.symlinkSync(
	frameworkDir,
	linkPath,
	process.platform === "win32" ? "junction" : "dir"
);
