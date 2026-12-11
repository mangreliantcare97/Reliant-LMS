import { test, expect } from "../fixtures";
import type { Page } from "@playwright/test";
import type { Api } from "./session";
import { accounts, apiAs, loginAs, removeQuietly } from "./session";

const suffix = Date.now();
const courseTitle = `E2E Creator Course ${suffix}`;
const chapterTitle = `E2E Chapter ${suffix}`;
const lessonTitle = `E2E Lesson ${suffix}`;
const assignmentTitle = `E2E Creator Assignment ${suffix}`;
const editedAssignmentTitle = `${assignmentTitle} edited`;

let admin: Api;
let courseSlug: string | undefined;
let assignmentName: string | undefined;

// Adding a category is a Moderator's; a Course Creator picks one that exists.
async function pickCategory(page: Page) {
	const main = page.getByRole("main");
	await main.getByRole("button", { name: "Add category" }).click();
	const option = page.getByRole("option").first();
	const name = (await option.innerText()).trim();
	await option.click();
	await expect(main.getByRole("button", { name })).toBeVisible();
	await page.keyboard.press("Escape");
	await expect(page.locator('[data-slot="content-body"]')).toHaveCount(0);
}

const settingsTab = (page: Page) =>
	page
		.getByRole("button")
		.or(page.getByRole("tab"))
		.filter({ hasText: "Settings" });

test.describe("Course Creator", () => {
	test.describe.configure({ mode: "serial" });
	test.setTimeout(180_000);

	test.beforeAll(async () => {
		admin = await apiAs(accounts.admin);
	});

	test.afterAll(async () => {
		if (courseSlug) {
			await admin
				.post("lms.lms.api.delete_course", { course: courseSlug })
				.catch(() => undefined);
		}
		await removeQuietly(admin, "LMS Assignment", assignmentName);
		for (const course of await admin.list("LMS Course", { title: courseTitle })) {
			await removeQuietly(admin, "LMS Course", course.name as string);
		}
		for (const assignment of await admin.list("LMS Assignment", {
			title: editedAssignmentTitle,
		})) {
			await removeQuietly(admin, "LMS Assignment", assignment.name as string);
		}
		await admin.dispose();
	});

	test("creates a course and saves it as a draft", async ({ page }) => {
		await loginAs(page, accounts.creator);
		await page.goto("/lms/courses");

		await page
			.locator("header")
			.getByRole("button", { name: "New course" })
			.click();
		await page.waitForURL(/\/lms\/courses\/new$/);

		const main = page.getByRole("main");
		await main.getByRole("textbox", { name: "Course title" }).fill(courseTitle);
		await main.getByRole("button", { name: /Write it yourself/ }).click();
		await expect(main.getByRole("textbox", { name: "Course title" })).toHaveValue(
			courseTitle
		);
		await pickCategory(page);
		await main
			.getByRole("textbox", { name: /^Short introduction/ })
			.fill("A course made by the role-suite course creator.");
		// The About section is required too: Save only rings it and stays put.
		const about = main.locator(".ProseMirror").first();
		await about.click();
		await about.fill("What this course covers, and who it is for.");

		await page
			.locator("header")
			.getByRole("button", { name: "Save", exact: true })
			.click();

		await page.waitForURL(/\/lms\/courses\/(?!new(?:$|[/?#]))[^/?#]+(#.*)?$/, {
			timeout: 20000,
		});
		courseSlug = new URL(page.url()).pathname.split("/").pop() as string;

		// Publishing is a Moderator's, checked on the page before the API.
		await expect(
			page.locator("header").getByRole("button", { name: /^Publish$/ })
		).toHaveCount(0);
		const [saved] = await admin.list(
			"LMS Course",
			{ name: courseSlug },
			["published", "title"]
		);
		expect([saved.title, Number(saved.published)]).toEqual([courseTitle, 0]);
	});

	test("adds a chapter and a lesson", async ({ page }) => {
		await loginAs(page, accounts.creator);
		await page.goto(`/lms/courses/${courseSlug}`);

		await page
			.getByRole("button", { name: "Content", exact: true })
			.or(page.getByRole("tab", { name: "Content", exact: true }))
			.click();

		const createChapter = page.getByRole("button", { name: "Create chapter" });
		await expect(createChapter).toBeVisible({ timeout: 20000 });
		await createChapter.click();

		const chapterDialog = page
			.locator("[data-dismissable-layer]")
			.filter({ has: page.locator("label", { hasText: "Title" }) });
		await chapterDialog
			.locator("label")
			.filter({ hasText: "Title" })
			.locator("xpath=..")
			.locator("input")
			.fill(chapterTitle);
		await chapterDialog.getByTestId("chapter-save").click();
		await expect(page.getByText(chapterTitle, { exact: true })).toBeVisible({
			timeout: 20000,
		});

		await page.getByRole("button", { name: "Add Lesson" }).click();
		const titleField = page.locator("textarea.lesson-title");
		await expect(page.getByTestId("outline-draft-lesson")).toBeVisible({
			timeout: 20000,
		});
		await titleField.fill(lessonTitle);
		await expect(
			page.getByTestId("outline-lesson").filter({ hasText: lessonTitle })
		).toBeVisible({ timeout: 20000 });
	});

	test("authors an All Files assignment, edits it, and checks the list filter", async ({
		page,
	}) => {
		await loginAs(page, accounts.creator);
		await page.goto("/lms/assignments/new");

		await page.getByRole("textbox", { name: "Title" }).fill(assignmentTitle);

		const submissionType = page.getByRole("combobox", {
			name: "Submission Type",
		});
		await submissionType.click();
		await page.getByRole("option", { name: "All Files" }).click();

		// An assignment belongs to a course, and only a published one is offered.
		await admin.post("frappe.client.set_value", {
			doctype: "LMS Course",
			name: courseSlug,
			fieldname: "published",
			value: 1,
		});
		await page.getByRole("combobox", { name: "Course" }).click();
		await page.getByRole("option", { name: courseTitle }).click();

		// Typed, not assigned: the editor's model is what Save validates.
		const question = page
			.getByTestId("assignment-question-label")
			.locator("xpath=..")
			.locator("div.ProseMirror");
		await question.click();
		await page.keyboard.type("Upload any file you like.");

		await page
			.getByRole("dialog")
			.last()
			.getByRole("button", { name: "Create", exact: true })
			.click();
		await expect(page.getByText("Assignment created successfully")).toBeVisible({
			timeout: 20000,
		});

		const [created] = await admin.list(
			"LMS Assignment",
			{ title: assignmentTitle },
			["name", "type"]
		);
		expect(created).toBeTruthy();
		expect(created.type).toBe("All Files");
		assignmentName = created.name as string;

		// The list's type filter offers the option, and finds the assignment.
		await page.goto("/lms/assignments");
		await page.getByRole("combobox", { name: /Submission Type|Type/ }).click();
		await page.getByRole("option", { name: "All Files" }).click();
		await expect(page.getByText(assignmentTitle).first()).toBeVisible({
			timeout: 20000,
		});

		// Update through the author form.
		await page.goto(`/lms/assignments/edit/${assignmentName}`);
		const title = page.getByRole("textbox", { name: "Title" });
		await expect(title).toHaveValue(assignmentTitle, { timeout: 20000 });
		await title.fill(editedAssignmentTitle);
		await page.getByTestId("assignment-save").click();
		await expect(page.getByText("Assignment updated successfully")).toBeVisible({
			timeout: 20000,
		});
	});

	test("deletes the course", async ({ page }) => {
		await loginAs(page, accounts.creator);
		await page.goto(`/lms/courses/${courseSlug}`);
		await settingsTab(page).click();

		await page
			.locator("header")
			.getByRole("button", { name: "Course options" })
			.click({ timeout: 20000 });
		await page.getByRole("menuitem", { name: "Delete" }).click();
		await page
			.getByRole("dialog", { name: "Delete course" })
			.getByRole("button", { name: "Delete" })
			.click();

		await expect(page).toHaveURL(/\/lms\/courses(\/|$)/, { timeout: 20000 });
		await expect
			.poll(async () => {
				const rows = await admin.list("LMS Course", { name: courseSlug });
				return rows.length;
			})
			.toBe(0);
		courseSlug = undefined;
	});
});
