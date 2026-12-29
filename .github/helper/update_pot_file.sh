#!/bin/bash
set -e
cd ~ || exit

echo "Setting Up Bench..."

pip install frappe-bench
bench init frappe-bench --skip-assets --skip-redis-config-generation --python "$(which python)" --frappe-branch "${FRAPPE_BRANCH:-${BASE_BRANCH}}"
cd ./frappe-bench || exit

echo "Get LMS..."
bench get-app --skip-assets lms "${GITHUB_WORKSPACE}"

echo "Generating POT file..."
bench generate-pot-file --app lms

cd ./apps/lms || exit

echo "Configuring git user..."
git config user.email "developers@erpnext.com"
git config user.name "frappe-pr-bot"

echo "Setting the correct git remote..."
# Here, the git remote is a local file path by default. Let's change it to this repository.
git remote set-url upstream "https://github.com/${GITHUB_REPOSITORY}.git"

echo "Creating a new branch..."
isodate=$(date -u +"%Y-%m-%d")
branch_name="pot_${BASE_BRANCH}_${isodate}"
git checkout -b "${branch_name}"

echo "Commiting changes..."
git add lms/locale/main.pot
git commit -m "chore: update POT file"

gh auth setup-git
if git ls-remote --exit-code --heads upstream "${branch_name}" >/dev/null 2>&1; then
  git fetch upstream "${branch_name}"
  git push --force-with-lease="refs/heads/${branch_name}:FETCH_HEAD" -u upstream "${branch_name}"
else
  git push -u upstream "${branch_name}"
fi

echo "Creating a PR..."
if gh pr list --repo "${GITHUB_REPOSITORY}" --head "${branch_name}" --state open --json number --jq '.[0].number' | grep -q .; then
  echo "PR already exists for ${branch_name}"
else
  gh pr create --fill --base "${BASE_BRANCH}" --head "${branch_name}" -R "${GITHUB_REPOSITORY}"
fi