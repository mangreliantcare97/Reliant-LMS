#!/bin/bash

# Provision a bench for Playwright e2e on pilot. Full init
# (frontend toolchain included), real asset build, site served by pilot's
# web on :8000. Fresh provision every run; nothing is cached.
#
# Expects from the caller: FRAPPE_BRANCH, SITE.

set -eo pipefail

FRAPPE_BRANCH="${FRAPPE_BRANCH:-develop}"
SITE="${SITE:-lms.test}"
BENCH_NAME="frappe-bench"
BENCH_PATH="$HOME/pilot/benches/$BENCH_NAME"
DB_HOST="127.0.0.1"
DB_PORT="3306"
DB_ROOT_PASSWORD="${DB_ROOT_PASSWORD:-123}"

export PATH="$HOME/pilot/bin:$HOME/.local/bin:$PATH"
printf '%s\n' "$HOME/pilot/bin" "$HOME/.local/bin" >> "$GITHUB_PATH"

curl -fsSL "https://raw.githubusercontent.com/frappe/pilot/develop/install.sh" | sh -s -- --ci

pilot new "$BENCH_NAME" --frappe-branch "$FRAPPE_BRANCH"
# Assets are built once before the tests; the watcher's island rebuild reloads
# the web process mid-run and fails in-flight browser requests.
pilot -b "$BENCH_NAME" set-bench-config watch_apps_js false
pilot -b "$BENCH_NAME" set-bench-config reload_python false
pilot -b "$BENCH_NAME" set-bench-config admin_allow_site_to_pilot_communication false
pilot -b "$BENCH_NAME" set-bench-config mariadb_existing true
pilot -b "$BENCH_NAME" set-bench-config mariadb_host "$DB_HOST"
pilot -b "$BENCH_NAME" set-bench-config mariadb_port "$DB_PORT"
pilot -b "$BENCH_NAME" set-bench-config mariadb_admin_user root
pilot -b "$BENCH_NAME" set-bench-config mariadb_password "$DB_ROOT_PASSWORD"
# The full role suite issues more than the default 5,000 web requests; the
# runner recycles at that limit and refuses in-flight connections during
# re-exec. Let this short-lived bench run without recycling mid-suite.
python3 - "$BENCH_PATH/bench.toml" <<'EOF'
import re
import sys
from pathlib import Path

path = Path(sys.argv[1])
text = path.read_text()
for key in ("restart_after_requests", "restart_after_jobs"):
	text, count = re.subn(rf"(?m)^{key}\s*=.*$", f"{key} = 0", text)
	if count == 0:
		text = text.replace("[lite_mode]\n", f"[lite_mode]\n{key} = 0\n", 1)
path.write_text(text)
EOF
pilot -b "$BENCH_NAME" init

cd "$BENCH_PATH"

uv pip install --python env/bin/python -e "apps/frappe[test]"

pilot -b "$BENCH_NAME" start > "$RUNNER_TEMP/pilot.log" 2>&1 &
curl --fail --silent --show-error --retry 30 --retry-connrefused --retry-delay 1 \
  http://127.0.0.1:7000/api/v1/health

printf '[client]\nskip-ssl\n' > ~/.my.cnf
mariadb --host "$DB_HOST" --port "$DB_PORT" -u root -p"$DB_ROOT_PASSWORD" -e "SET GLOBAL character_set_server = 'utf8mb4'"
mariadb --host "$DB_HOST" --port "$DB_PORT" -u root -p"$DB_ROOT_PASSWORD" -e "SET GLOBAL collation_server = 'utf8mb4_unicode_ci'"

# shellcheck disable=SC2086
pilot get-app https://github.com/frappe/payments --skip-assets
# shellcheck disable=SC2086
pilot get-app "${GITHUB_WORKSPACE}" --branch "${GITHUB_SHA}" --skip-assets
# shellcheck disable=SC2086
pilot new-site "$SITE" --admin-password admin --apps frappe payments --skip-assets
SITE_NAME="$SITE" python3 - <<'EOF'
import json, os
path = os.path.join("sites", os.environ["SITE_NAME"], "site_config.json")
with open(path) as f:
    config = json.load(f)
config.update(
    {
        "allow_tests": True,
        "enable_ui_tests": True,
        "auto_email_id": "test@example.com",
        "mail_server": "smtp.example.com",
        "mail_login": "test@example.com",
        "mail_password": "test",
        "host_name": "http://lms.test:8000",
        "monitor": 1,
        "server_script_enabled": True,
        "mute_emails": True,
    }
)
with open(path, "w") as f:
    json.dump(config, f, indent=1)
EOF
pilot install-app "$SITE" lms
# Install JS dependencies before linking, so pilot build sees them installed and
# does not re-run yarn install over the link.
(cd apps/lms && yarn install --frozen-lockfile)
# @framework/ui resolves through node_modules/@framework/ui, so its relative
# ../../../../frappe imports resolve under @framework/frappe.
ln -s ../../../../frappe/frappe apps/lms/frontend/node_modules/@framework/frappe
# Never prebuilt: e2e must exercise this checkout's frontend, not a download.
pilot build --apps lms --force
curl --fail --silent --show-error --retry 30 --retry-delay 2 --retry-all-errors \
  --output /dev/null "http://$SITE:8000/api/method/ping"
