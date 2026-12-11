import { test, expect } from "../fixtures";
import type { Page } from "@playwright/test";
import type { Api } from "./session";
import { accounts, apiAs, loginAs, removeQuietly } from "./session";

const suffix = Date.now();

async function openSettings(page: Page, item: string) {
	await page
		.getByRole("navigation", { name: "Main" })
		.locator('[data-slot="sidebar-header"] button')
		.click();
	await page.getByRole("menuitem", { name: "Settings" }).click();
	const panel = page.locator("[data-dismissable-layer]").last();
	await panel.getByText(item, { exact: true }).first().click();
}

// A sign-up as the gate makes it: disabled, flagged, password already set.
async function seedPendingSignup(admin: Api, name: string) {
	return admin.insert({
		doctype: "User",
		email: `${name}.${suffix}@example.com`,
		first_name: name,
		user_type: "Website User",
		enabled: 0,
		signup_pending: 1,
		new_password: "Pending@123",
		send_welcome_email: 0,
		roles: [{ role: "LMS Student" }],
	});
}

test.describe("Moderator", () => {
	let admin: Api;
	const approved = `e2e.pending.approve.${suffix}`;
	const rejected = `e2e.pending.reject.${suffix}`;
	let approvedName: string | undefined;
	let rejectedName: string | undefined;

	test.beforeAll(async () => {
		admin = await apiAs(accounts.admin);
	});

	test.afterAll(async () => {
		await removeQuietly(admin, "User", approvedName);
		await removeQuietly(admin, "User", rejectedName);
		await admin.dispose();
	});

	test("signs in and reaches Settings", async ({ page }) => {
		await loginAs(page, accounts.moderator);
		await openSettings(page, "Users");
		await expect(
			page.locator("[data-dismissable-layer]").last().getByText("New Member", {
				exact: true,
			})
		).toHaveCount(0);
		await page.keyboard.press("Escape");
	});

	test("activates a waiting sign-up", async ({ page }) => {
		approvedName = await seedPendingSignup(admin, approved);

		await loginAs(page, accounts.moderator);
		await openSettings(page, "Pending approvals");

		const row = page
			.locator("[data-dismissable-layer]")
			.last()
			.locator("li")
			.filter({ hasText: approved });
		await expect(row).toBeVisible({ timeout: 20000 });
		await expect(row.getByText("Password set — activate to sign in")).toBeVisible();

		await row.getByRole("button", { name: "Activate" }).click();
		await expect(page.getByText("can now sign in.")).toBeVisible({
			timeout: 15000,
		});

		const [user] = await admin.list(
			"User",
			{ email: `${approved}.${suffix}@example.com` },
			["enabled", "signup_pending"]
		);
		expect([Number(user.enabled), Number(user.signup_pending)]).toEqual([1, 0]);
	});

	test("rejects a waiting sign-up and deletes the account", async ({ page }) => {
		rejectedName = await seedPendingSignup(admin, rejected);

		await loginAs(page, accounts.moderator);
		await openSettings(page, "Pending approvals");

		const row = page
			.locator("[data-dismissable-layer]")
			.last()
			.locator("li")
			.filter({ hasText: rejected });
		await expect(row).toBeVisible({ timeout: 20000 });
		await row.getByRole("button", { name: "Reject" }).click();

		const dialog = page
			.getByRole("dialog")
			.filter({ hasText: "Reject" })
			.last();
		await expect(dialog).toBeVisible();
		await dialog.getByRole("button", { name: "Reject" }).click();

		await expect(page.getByText("was rejected.")).toBeVisible({
			timeout: 15000,
		});
		await expect
			.poll(async () => {
				const [user] = await admin.list(
					"User",
					{ email: `${rejected}.${suffix}@example.com` },
					["name"]
				);
				return user ? "exists" : "gone";
			})
			.toBe("gone");
	});
});
