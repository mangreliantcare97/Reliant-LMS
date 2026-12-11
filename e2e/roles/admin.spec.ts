import { test, expect } from "../fixtures";
import type { Page } from "@playwright/test";
import type { Api } from "./session";
import { accounts, apiAs, loginAs, removeQuietly } from "./session";

const suffix = Date.now();
const newMember = `e2e.admin.member.${suffix}@example.com`;

async function openSettings(page: Page, item: string) {
	await page
		.getByRole("navigation", { name: "Main" })
		.locator('[data-slot="sidebar-header"] button')
		.click();
	await page.getByRole("menuitem", { name: "Settings" }).click();
	const panel = page.locator("[data-dismissable-layer]").last();
	await panel.getByText(item, { exact: true }).first().click();
}

test.describe("Administrator", () => {
	let admin: Api;
	let memberName: string | undefined;

	test.beforeAll(async () => {
		admin = await apiAs(accounts.admin);
	});

	test.afterAll(async () => {
		await removeQuietly(admin, "User", memberName);
		await admin.dispose();
	});

	test("signs in and sees the staff surfaces", async ({ page }) => {
		await loginAs(page, accounts.admin);

		await expect(page.getByRole("navigation", { name: "Main" })).toBeVisible();
		await page.goto("/lms/statistics");
		await expect(page.getByRole("main")).toBeVisible();
		await expect(page.getByText("Enrollments", { exact: false }).first()).toBeVisible({
			timeout: 20000,
		});
	});

	test("creates and updates a member from Settings", async ({ page }) => {
		await loginAs(page, accounts.admin);
		await openSettings(page, "Users");

		const panel = page.locator("[data-dismissable-layer]").last();
		await panel.getByRole("button").filter({ hasText: "New" }).first().click();

		const fillMemberField = async (label: string, value: string) => {
			const forId = await page
				.locator("[data-dismissable-layer]")
				.locator("label", { hasText: label })
				.last()
				.getAttribute("for");
			await page.locator(`[id="${forId}"]`).fill(value);
		};
		await fillMemberField("Email", newMember);
		await fillMemberField("First Name", "AdminMade");

		await page.getByTestId("member-save").click();
		// Creating a member opens a one-time credentials dialog.
		const done = page.getByRole("button", { name: "Done", exact: true });
		await done.waitFor({ state: "visible", timeout: 8000 }).catch(() => {});
		if (await done.isVisible().catch(() => false)) await done.click();

		// The list is paginated and does not always refresh on its own; the
		// members search is the reliable way back to a new row.
		await panel.getByRole("textbox", { name: "Search" }).fill(newMember);
		await expect(panel.getByText(newMember).first()).toBeVisible({ timeout: 15000 });

		const [user] = await admin.list("User", { email: newMember }, ["name"]);
		memberName = user?.name as string;
		expect(memberName).toBeTruthy();

		// Update: the member form has its own route, and edits roles.
		await page.goto(`/lms/settings/users/${memberName}`);
		const form = page.getByRole("dialog", { name: "Edit Member" });
		const creatorSwitch = form.getByRole("switch", { name: "Course Creator" });
		await expect(creatorSwitch).toBeVisible({ timeout: 15000 });
		await creatorSwitch.click();
		await form.getByRole("button", { name: "Save", exact: true }).click();

		await expect
			.poll(async () => {
				const roles = await admin.list(
					"Has Role",
					{ parent: memberName },
					["role"]
				);
				return roles.map((role) => role.role).sort();
			})
			.toContain("Course Creator");
	});

	test("no longer offers the job-board Open to / Hiring surfaces", async ({ page }) => {
		await loginAs(page, accounts.admin);

		// Profile edit lost the "Open to" field entirely.
		await page.goto("/lms/user/administrator/edit");
		await expect(page.locator('[data-testid="profile-fields"]')).toBeVisible({
			timeout: 20000,
		});
		await expect(page.getByText("Open to", { exact: true })).toHaveCount(0);
		await expect(page.getByText("Hiring", { exact: true })).toHaveCount(0);

		// The certified members list lost both filters.
		await page.goto("/lms/certified-participants");
		await expect(page.getByText("Certified Members").first()).toBeVisible({
			timeout: 20000,
		});
		await expect(page.getByText("Open to Work", { exact: true })).toHaveCount(0);
		await expect(page.getByText("Hiring", { exact: true })).toHaveCount(0);
	});
});
