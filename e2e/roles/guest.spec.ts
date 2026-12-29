import { test, expect } from "../fixtures";
import type { Api } from "./session";
import { accounts, apiAs, removeQuietly } from "./session";

// A visitor with no session: /lms is closed to them, sign-up makes an account
// that waits for staff, and the sign-in page offers no email-link login.
test.describe("Guest", () => {
	// The sign-up, refusal and activation tests share the account made by the
	// first; a retry must rerun the chain with the same worker state.
	test.describe.configure({ mode: "serial" });
	// No session at all: the e2e project ships the staff storage state, and a
	// guest is the one role that must run without it.
	test.use({ storageState: { cookies: [], origins: [] } });

	let admin: Api;
	const suffix = Date.now();
	const email = `e2e.guest.${suffix}@example.com`;
	const password = "Guest@12345";
	const fullName = `Guest ${suffix}`;
	let userName: string | undefined;

	test.beforeAll(async () => {
		admin = await apiAs(accounts.admin);
	});

	test.afterAll(async () => {
		await removeQuietly(admin, "User", userName);
		await admin.dispose();
	});

	test("sends a visitor to the login page", async ({ page }) => {
		await page.goto("/lms/courses");

		await expect(page).toHaveURL(/\/login\?redirect-to=/);
		// Each login card (login, signup, forgot, email link) carries its own copy.
		await expect(
			page.getByText("Welcome! Please sign in to continue.").first()
		).toBeVisible();
	});

	test("offers no email-link sign in", async ({ page }) => {
		await page.goto("/login");

		await expect(
			page.getByRole("button", { name: "Continue", exact: true })
		).toBeVisible();
		// The email-link card is still in the page's markup; what matters is
		// that nothing offers it. Login with an email link was removed.
		await expect(page.locator("button.btn-login-with-email-link:visible")).toHaveCount(0);
		await expect(page.getByText("Send login link")).toBeHidden();
	});

	test("signs up with a password and waits for activation", async ({ page }) => {
		await page.goto("/login");
		await page.getByRole("link", { name: "Sign up" }).first().click();

		await page.locator("#signup_fullname").fill(fullName);
		await page.locator("#signup_email").fill(email);
		await page.locator("#signup_password").fill(password);
		await page.locator("#signup_confirm_password").fill(password);
		await page.getByRole("button", { name: "Sign up" }).click();

		await expect(
			page.getByText(
				"Your account has been created. An instructor or moderator must activate it before you can sign in."
			)
		).toBeVisible({ timeout: 15000 });

		// The account is made but disabled, and flagged for staff to look at.
		// The User's own name is not the address here (the site names users
		// with a generated id), so the row is found by its email field.
		await expect
			.poll(
				async () => {
					const [user] = await admin.list(
						"User",
						{ email },
						["name", "enabled", "signup_pending"]
					);
					return user
						? [Number(user.enabled), Number(user.signup_pending)]
						: ["missing"];
				},
				{ timeout: 20000 }
			)
			.toEqual([0, 1]);

		const [user] = await admin.list("User", { email }, ["name"]);
		userName = user?.name as string;
		expect(userName).toBeTruthy();
	});

	test("refuses to sign an unapproved account in", async ({ page }) => {
		await page.goto("/login");
		await page.locator("#login_email").fill(email);
		await page.locator("#login_password").fill(password);
		await page.getByRole("button", { name: "Continue", exact: true }).click();

		// Nothing about the session changes: the account waits for staff.
		await expect(page).toHaveURL(/\/login/);
		await expect(page.locator("#login_email")).toBeVisible();
		await expect
			.poll(async () => {
				const [user] = await admin.list(
					"User",
					{ email },
					["enabled", "signup_pending"]
				);
				return user ? Number(user.enabled) : "missing";
			})
			.toBe(0);
	});

	test("lets the account in once staff activate it", async ({ page }) => {
		await admin.post("lms.lms.user.approve_signup", { user: userName as string });

		await page.goto("/login");
		await page.locator("#login_email").fill(email);
		await page.locator("#login_password").fill(password);
		await page.getByRole("button", { name: "Continue", exact: true }).click();

		await expect(page).toHaveURL(/\/lms(\/|$|\?)/, { timeout: 30000 });
		await expect(page.getByRole("main")).toBeVisible({ timeout: 30000 });

		const [user] = await admin.list("User", { email }, ["enabled", "signup_pending"]);
		expect([Number(user.enabled), Number(user.signup_pending)]).toEqual([1, 0]);
	});
});
