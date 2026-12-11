#!/bin/bash
# Runs the SPA's Vite dev server with live reload against the Docker demo backend
# on http://localhost:8000. Open http://localhost:8080/lms to use it.
#
# frappe-ui's dev proxy walks up from the process directory looking for a bench
# (sites/ + apps/) and its loop never ends at a Windows drive root, so vite hangs
# when this repo is not inside a bench. Starting vite from a bench-shaped
# directory in the repo avoids that walk.
set -euo pipefail

app_root="$(cd "$(dirname "$0")/.." && pwd)"
frontend="$app_root/frontend"
bench_shaped="$app_root/.lms-vite-dev"

if [ ! -x "$frontend/node_modules/.bin/vite" ]; then
	echo "frontend dependencies are missing; run: cd frontend && yarn install" >&2
	exit 1
fi

mkdir -p "$bench_shaped/sites" "$bench_shaped/apps"

# Tailwind finds its config, and resolves relative `content` globs, from the
# process directory, which is now the shim. Re-export the app's config with
# absolute globs so the preset and app classes are still generated.
cat > "$bench_shaped/tailwind.config.mjs" <<'EOF'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import app from '../frontend/tailwind.config.js'

const frontend = path.resolve(
	path.dirname(fileURLToPath(import.meta.url)),
	'../frontend'
)
export default {
	...app,
	content: (app.content ?? []).map((glob) =>
		typeof glob === 'string' && glob.startsWith('.')
			? path.resolve(frontend, glob)
			: glob
	),
}
EOF

cd "$bench_shaped"

# The standalone config stubs the bench file frontend/src/socket.js imports by a
# path that only resolves inside <bench>/apps/lms.
node "$frontend/node_modules/vite/bin/vite.js" "$frontend" \
	--config "$app_root/docker/vite.standalone.config.mjs" "$@"
