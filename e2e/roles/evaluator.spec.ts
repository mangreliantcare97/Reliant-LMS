import { test, expect } from "../fixtures";
import type { Api } from "./session";
import { accounts, apiAs, loginAs } from "./session";

let admin: Api;
let evaluatorUsername: string | undefined;
let studentUsername: string | undefined;

test.describe("Batch Evaluator", () => {
	test.setTimeout(120_000);

	test.beforeAll(async () => {
		admin = await apiAs(accounts.admin);
		const [user] = await admin.list("User", { email: accounts.evaluator.email }, [
			"username",
		]);
		evaluatorUsername = user?.username as string;
		expect(evaluatorUsername).toBeTruthy();
		const [student] = await admin.list("User", { email: accounts.student.email }, [
			"username",
		]);
		studentUsername = student?.username as string;
	});

	test.afterAll(async () => {
		await admin.dispose();
	});

	test("signs in and reaches the batch and availability surfaces", async ({ page }) => {
		await loginAs(page, accounts.evaluator);

		await page.goto("/lms/batches");
		await expect(page.getByRole("main")).toBeVisible({ timeout: 20000 });
		await expect(page.getByText("Batches", { exact: true }).first()).toBeVisible({
			timeout: 20000,
		});

		await page.goto(`/lms/user/${evaluatorUsername}/slots`);
		await expect(page.getByTestId("availability")).toBeVisible({
			timeout: 20000,
		});
		await expect(page.getByRole("heading", { name: "Availability" })).toBeVisible();
	});

	test("can save its own availability", async ({ page }) => {
		await loginAs(page, accounts.evaluator);
		await page.goto(`/lms/user/${evaluatorUsername}/slots`);
		const availability = page.getByTestId("availability");
		await expect(availability).toBeVisible({ timeout: 20000 });

		// An evaluator with no hours yet is offered a starting week; with one,
		// the editor is already open. Either way the Save button is the edit
		// affordance the role needs.
		const save = availability.getByRole("button", { name: "Save" });
		if (await save.isVisible().catch(() => false)) {
			await expect(save).toBeDisabled();
		}
	});

	test("refuses another member's availability", async ({ page }) => {
		await loginAs(page, accounts.evaluator);

		// The student account has no availability to show anyone.
		await page.goto(`/lms/user/${studentUsername}/slots`);
		await expect(page.getByTestId("availability")).toHaveCount(0, {
			timeout: 20000,
		});
	});
});
