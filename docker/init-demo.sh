#!/bin/bash
# Local demo: same stack as init.sh, but the mounted working tree is installed as
# the lms app (instead of cloning upstream), so the running site reflects local changes.
set -euo pipefail

cd /home/frappe

# bench serve binds 127.0.0.1 by default, which Docker's port mapping cannot reach.
#
# The web process also opts out of DEV_SERVER, which `bench start` exports
# (bench/utils/system.py): while it is set, Frappe attaches a full Python
# traceback to every error response, whatever developer_mode or the site's
# allow_error_traceback say. Opting out makes the demo answer the way a deployed
# site does -- status and message, no internals.
if [ -f /home/frappe/frappe-bench/Procfile ]; then
	sed -i \
		-e 's|web: bench serve  --port 8000|web: env DEV_SERVER=0 bench serve --host 0.0.0.0 --port 8000|' \
		-e 's|web: bench serve --host|web: env DEV_SERVER=0 bench serve --host|' \
		/home/frappe/frappe-bench/Procfile
fi

if [ -f /home/frappe/frappe-bench/sites/lms.localhost/site_config.json ]; then
	echo "Bench already initialised, starting"
	cd frappe-bench
	exec bench start
fi

# A named volume mounted at frappe-bench leaves an empty directory behind, which
# bench init refuses to use.
rmdir /home/frappe/frappe-bench 2>/dev/null || true

# Some bench images already put their Node on PATH and only set NODE_VERSION;
# older ones need this prepend.
if [ -n "${NODE_VERSION_DEVELOP:-}" ]; then
	export PATH="${NVM_DIR}/versions/node/v${NODE_VERSION_DEVELOP}/bin/:${PATH}"
fi

if [ ! -d frappe-bench/apps/frappe ]; then
	echo "Creating bench..."
	# The bench-data volume is mounted at frappe-bench and cannot be removed, so
	# bench init must accept the existing (empty) directory.
	bench init --skip-redis-config-generation --ignore-exist frappe-bench
fi

cd frappe-bench

bench set-mariadb-host mariadb
bench set-redis-cache-host redis://redis:6379
bench set-redis-queue-host redis://redis:6379
bench set-redis-socketio-host redis://redis:6379

sed -i '/redis/d' ./Procfile
sed -i '/watch/d' ./Procfile
# Bind the dev server to all interfaces so Docker's port mapping reaches it.
sed -i 's|web: bench serve  --port 8000|web: env DEV_SERVER=0 bench serve --host 0.0.0.0 --port 8000|' ./Procfile

if [ ! -d apps/payments ]; then
	bench get-app payments
fi

echo "Installing the mounted working tree as apps/lms..."
mkdir -p apps/lms
tar -C /workspace -cf - \
	--exclude=node_modules \
	--exclude=.git \
	--exclude=.freebuff \
	--exclude=lms/public/frontend \
	--exclude=lms/www/_lms.html \
	. | tar -C apps/lms -xf -
# apps.txt has no trailing newline, so append one before adding the app name.
if ! grep -qx lms sites/apps.txt; then
	sed -i -e '$a\' sites/apps.txt
	echo lms >>sites/apps.txt
fi
./env/bin/pip install -e apps/lms

bench new-site lms.localhost \
	--force \
	--mariadb-root-password 123 \
	--admin-password admin \
	--no-mariadb-socket

bench --site lms.localhost install-app payments
bench --site lms.localhost install-app lms
# Whether an API error carries a Python traceback is decided by System Settings'
# allow_error_traceback (frappe.utils.response.is_traceback_allowed), not by
# developer_mode, and a fresh site has it on.
bench --site lms.localhost execute frappe.db.set_single_value \
	--args '["System Settings", "allow_error_traceback", 0]'
# Neither developer_mode nor ignore_csrf is turned on here on purpose.
#
# developer_mode=1 makes Frappe return Python tracebacks to the caller, so an
# unauthenticated 4xx/5xx leaks internals. A developer who needs it can set it on
# their own throwaway site; it must never be baked into a shared configuration.
#
# The SPA served by bench (this container, port 8000) is rendered through
# www/_lms.html, which injects boot.csrf_token as window.csrf_token, so its POSTs
# carry a real X-Frappe-CSRF-Token and CSRF stays enforced. Only the standalone
# Vite dev server (docker/live-frontend.sh, port 8080) serves an HTML shell with no
# injected token; a developer using that one may set ignore_csrf on their own
# local site. Never on a site anyone else can reach.

echo "Creating demo data..."
# --args is eval'd and splatted, so the dict has to be a one-element list of args.
bench --site lms.localhost execute lms.demo.demo_data.create_demo_data \
	--args '[{"email": "Administrator"}]'

echo "Building assets..."
bench build --app lms

# The realtime server calls the site back at the caller's Origin
# (realtime/utils.js get_url) unless webserver_host is set. Inside this
# container `lms.localhost` does not resolve, so every socket connection
# failed its check and every Flow conversation said "Live updates are
# unavailable". Loopback is the site's own address in here.
bench set-config webserver_host 127.0.0.1

bench use lms.localhost
bench --site lms.localhost clear-cache

echo "Starting..."
exec bench start
