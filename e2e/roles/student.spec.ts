import path from "node:path";
import { fileURLToPath } from "node:url";
import { test, expect } from "../fixtures";
import type { Api } from "./session";
import { accounts, apiAs, loginAs, removeQuietly, usernameOf } from "./session";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

// The learner joins a published course that is already on the site. The seed
// adds one lesson to it that carries an "All Files" assignment, and removes
// both again afterwards, so the course is left as it was found.
const course = "spot-a-phishing-email";
const chapter = "0001 Spot a phishing email";
const assignmentTitle = "E2E All Files Assignment";
const lessonTitle = "E2E assignment lesson";
const readingLesson = "0018 Why phishing works";

let admin: Api;
let student: { name: string; username: string } | undefined;
let assignment: string | undefined;
let lesson: string | undefined;
let enrollment: string | undefined;

const jsonContent = (text: string, assignmentName: string) =>
	JSON.stringify({
		time: Date.now(),
		version: "2.28.2",
		blocks: [
			{ id: "e2e-p", type: "paragraph", data: { text } },
			{
				id: "e2e-a",
				type: "assignment",
				data: { assignment: assignmentName },
			},
		],
	});

async function cleanup() {
	if (!admin) return;
	const member = student?.name;
	if (member) {
		for (const submission of await admin.list(
			"LMS Assignment Submission",
			{ member },
			["name"]
		)) {
			await removeQuietly(admin, "LMS Assignment Submission", submission.name as string);
		}
		for (const progress of await admin.list("LMS Course Progress", { member }, ["name"])) {
			await removeQuietly(admin, "LMS Course Progress", progress.name as string);
		}
	}
	await removeQuietly(admin, "LMS Enrollment", enrollment);
	if (lesson) {
		// The chapter lists lessons in a child table; the row goes with it.
		const doc = (await admin.get("frappe.client.get", {
			doctype: "Course Chapter",
			name: chapter,
		})) as { lessons?: { lesson: string }[] };
		await admin
			.setValue("Course Chapter", chapter, {
				lessons: (doc.lessons ?? [])
					.filter((row) => row.lesson !== lesson)
					.map((row) => ({ lesson: row.lesson })),
			})
			.catch(() => undefined);
		await removeQuietly(admin, "Course Lesson", lesson);
	}
	await removeQuietly(admin, "LMS Assignment", assignment);
}

test.describe("LMS Student", () => {
	test.describe.configure({ mode: "serial" });
	// The reading lesson records itself complete after a 28 s dwell timer.
	test.setTimeout(120_000);

	test.beforeAll(async () => {
		admin = await apiAs(accounts.admin);
		const found = await usernameOf(admin, accounts.student.email);
		if (!found) throw new Error("student account missing");
		student = found;

		// A previous run's leftovers, so the seed below stays unique.
		const [oldAssignment] = await admin.list("LMS Assignment", {
			title: assignmentTitle,
		});
		if (oldAssignment) {
			for (const submission of await admin.list(
				"LMS Assignment Submission",
				{ assignment: oldAssignment.name },
				["name"]
			)) {
				await removeQuietly(
					admin,
					"LMS Assignment Submission",
					submission.name as string
				);
			}
			await removeQuietly(admin, "LMS Assignment", oldAssignment.name as string);
		}
		const [oldLesson] = await admin.list("Course Lesson", { title: lessonTitle });
		if (oldLesson) await removeQuietly(admin, "Course Lesson", oldLesson.name as string);
		// An enrolment and any progress of this student in the course go too, so
		// the seed below starts from a clean slate.
		for (const row of await admin.list("LMS Course Progress", { member: student.name }, ["name"])) {
			await removeQuietly(admin, "LMS Course Progress", row.name as string);
		}
		for (const row of await admin.list(
			"LMS Enrollment",
			{ member: student.name, course },
			["name"]
		)) {
			await removeQuietly(admin, "LMS Enrollment", row.name as string);
		}

		assignment = await admin.insert({
			doctype: "LMS Assignment",
			title: assignmentTitle,
			question: "<p>Upload any file type.</p>",
			type: "All Files",
			course,
			grade_assignment: 1,
		});
		// Content is Editor.js JSON: the assignment block is what places the
		// assessment on the lesson, and saving the lesson writes the placement.
		lesson = await admin.insert({
			doctype: "Course Lesson",
			title: lessonTitle,
			chapter,
			course,
			body: "Upload any file below.",
			content: jsonContent("Upload any file below.", assignment),
		});
		const chapterDoc = (await admin.get("frappe.client.get", {
			doctype: "Course Chapter",
			name: chapter,
		})) as { lessons?: { lesson: string }[] };
		await admin.setValue("Course Chapter", chapter, {
			lessons: [
				...(chapterDoc.lessons ?? []).map((row) => ({ lesson: row.lesson })),
				{ lesson },
			],
		});
		enrollment = await admin.insert({
			doctype: "LMS Enrollment",
			course,
			member: student.name,
		});
	});

	test.afterAll(async () => {
		await cleanup();
		await admin.dispose();
	});

	test("signs in and sees the enrolled course", async ({ page }) => {
		await loginAs(page, accounts.student);

		await page.goto(`/lms/courses/${course}`);
		await expect(page.getByRole("heading", { name: "Spot a phishing email" }).first()).toBeVisible({
			timeout: 20000,
		});
		await expect(page.getByText(lessonTitle)).toBeVisible({ timeout: 20000 });
	});

	test("opens a reading lesson and completes it", async ({ page }) => {
		await loginAs(page, accounts.student);
		await page.goto(`/lms/courses/${course}/learn/1-1`);

		await expect(
			page.getByText("Phishing is the most common way an attack", { exact: false })
		).toBeVisible({ timeout: 20000 });

		// A reading lesson completes on its own once the dwell timer runs out
		// (28 s on this course). The page says so when it lands.
		await expect(page.getByText("Lesson complete", { exact: true })).toBeVisible({
			timeout: 60000,
		});

		const [row] = await admin.list(
			"LMS Course Progress",
			{ member: student?.name, lesson: readingLesson, status: "Complete" },
			["name"]
		);
		expect(row).toBeTruthy();
	});

	test("submits any file type to an All Files assignment", async ({ page }) => {
		await loginAs(page, accounts.student);
		await page.goto(`/lms/courses/${course}/learn/1-6`);

		await expect(page.getByText("You can upload any file type")).toBeVisible({
			timeout: 20000,
		});

		// A plain .txt is a file type no document/PDF picker would accept.
		await page
			.locator('input[type="file"]')
			.first()
			.setInputFiles(path.join(__dirname, "..", "fixtures", "any-file.txt"));
		// The attachment appears once the upload lands; Submit before that is
		// refused as an empty submission.
		await expect(page.getByRole("link", { name: "any-file.txt" })).toBeVisible({
			timeout: 20000,
		});
		await page.getByRole("button", { name: "Submit", exact: true }).click();

		await expect(page.getByText("Assignment submitted successfully")).toBeVisible({
			timeout: 20000,
		});

		const [submission] = await admin.list(
			"LMS Assignment Submission",
			{ assignment, member: student?.name },
			["name", "assignment_attachment"]
		);
		expect(submission).toBeTruthy();
		expect(submission.assignment_attachment).toContain("any-file");
	});

	test("edits their own profile, with no job-board field", async ({ page }) => {
		await loginAs(page, accounts.student);
		await page.goto(`/lms/user/${student?.username}/edit`);

		await expect(page.locator('[data-testid="profile-fields"]')).toBeVisible({
			timeout: 20000,
		});
		await expect(page.getByText("Open to", { exact: true })).toHaveCount(0);

		const headline = page.getByRole("textbox", { name: "Headline" });
		await headline.fill("Security-aware learner");
		await page.getByTestId("profile-save").click();
		await expect(page.getByText("Profile updated successfully")).toBeVisible({
			timeout: 20000,
		});

		const [user] = await admin.list("User", { email: accounts.student.email }, [
			"headline",
		]);
		expect(user.headline).toBe("Security-aware learner");
	});

	test("views the certified members list as a learner", async ({ page }) => {
		await loginAs(page, accounts.student);
		await page.goto("/lms/certified-participants");

		await expect(page.getByText("Certified Members").first()).toBeVisible({
			timeout: 20000,
		});
		await expect(page.getByText("Open to Work", { exact: true })).toHaveCount(0);
		await expect(page.getByText("Hiring", { exact: true })).toHaveCount(0);
	});
});
