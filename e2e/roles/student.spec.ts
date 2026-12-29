import path from "node:path";
import { fileURLToPath } from "node:url";
import { test, expect } from "../fixtures";
import type { Api } from "./session";
import { accounts, apiAs, loginAs, removeQuietly, usernameOf } from "./session";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

// Build a small published course for this role suite instead of relying on
// optional demo content being installed on the site.
const suffix = Date.now();
const courseTitle = `E2E Student Course ${suffix}`;
const chapterTitle = `E2E Student Chapter ${suffix}`;
const assignmentTitle = "E2E All Files Assignment";
const oldAssignmentLessonTitle = "E2E assignment lesson";
const readingLessonTitle = `E2E Reading Lesson ${suffix}`;
const assignmentLessonTitle = `E2E Assignment Lesson ${suffix}`;
const middleLessonTitles = Array.from(
	{ length: 4 },
	(_, index) => `E2E Student Lesson ${suffix}-${index + 2}`
);

let admin: Api;
let student: { name: string; username: string } | undefined;
let course: string | undefined;
let chapter: string | undefined;
let assignment: string | undefined;
let readingLesson: string | undefined;
let lesson: string | undefined;
let enrollment: string | undefined;
let lessonNames: string[] = [];

const jsonContent = (text: string, assignmentName?: string) =>
	JSON.stringify({
		time: Date.now(),
		version: "2.28.2",
		blocks: [
			{ id: "e2e-p", type: "paragraph", data: { text } },
			...(assignmentName
				? [
						{
							id: "e2e-a",
							type: "assignment",
							data: { assignment: assignmentName },
						},
					]
				: []),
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
		for (const progress of await admin.list(
			"LMS Course Progress",
			{ member, course },
			["name"]
		)) {
			await removeQuietly(admin, "LMS Course Progress", progress.name as string);
		}
	}
	await removeQuietly(admin, "LMS Enrollment", enrollment);
	for (const lessonName of lessonNames) {
		await removeQuietly(admin, "Course Lesson", lessonName);
	}
	await removeQuietly(admin, "LMS Assignment", assignment);
	await removeQuietly(admin, "Course Chapter", chapter);
	await removeQuietly(admin, "LMS Course", course);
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

		// Clean up leftovers from the earlier fixture before creating unique docs.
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
		const [oldLesson] = await admin.list("Course Lesson", {
			title: oldAssignmentLessonTitle,
		});
		if (oldLesson) await removeQuietly(admin, "Course Lesson", oldLesson.name as string);

		if (!(await admin.list("LMS Category", { name: "Business" })).length) {
			await admin.insert({ doctype: "LMS Category", category: "Business" });
		}

		const courseName = await admin.insert({
			doctype: "LMS Course",
			title: courseTitle,
			short_introduction: "A course created by the student E2E suite.",
			description: "<p>Course content for the student E2E suite.</p>",
			category: "Business",
			published: 1,
		});
		course = courseName;
		const chapterName = await admin.insert({
			doctype: "Course Chapter",
			title: chapterTitle,
			course: courseName,
		});
		chapter = chapterName;
		await admin.setValue("LMS Course", courseName, {
			chapters: [{ chapter: chapterName }],
		});

		assignment = await admin.insert({
			doctype: "LMS Assignment",
			title: assignmentTitle,
			question: "<p>Upload any file type.</p>",
			type: "All Files",
			course: courseName,
			grade_assignment: 1,
		});

		const readingLessonName = await admin.insert({
			doctype: "Course Lesson",
			title: readingLessonTitle,
			chapter: chapterName,
			course: courseName,
			content: JSON.stringify({
				time: Date.now(),
				version: "2.28.2",
				blocks: [
					{
						id: "e2e-reading",
						type: "paragraph",
						data: { text: "Phishing is the most common way an attack begins." },
					},
				],
			}),
		});
		readingLesson = readingLessonName;
		lessonNames = [readingLessonName];
		for (const title of middleLessonTitles) {
			lessonNames.push(
				await admin.insert({
					doctype: "Course Lesson",
					title,
					chapter: chapterName,
					course: courseName,
					content: jsonContent("A lesson created for E2E."),
				})
			);
		}
		lesson = await admin.insert({
			doctype: "Course Lesson",
			title: assignmentLessonTitle,
			chapter: chapterName,
			course: courseName,
			body: "Upload any file below.",
			content: jsonContent("Upload any file below.", assignment),
		});
		lessonNames.push(lesson);
		await admin.setValue("Course Chapter", chapterName, {
			lessons: lessonNames.map((lesson) => ({ lesson })),
		});
		enrollment = await admin.insert({
			doctype: "LMS Enrollment",
			course: courseName,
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
		await expect(
			page.getByRole("heading", { name: courseTitle }).first()
		).toBeVisible({ timeout: 20000 });
		await expect(page.getByText(assignmentLessonTitle)).toBeVisible({
			timeout: 20000,
		});
	});

	test("opens a reading lesson and completes it", async ({ page }) => {
		await loginAs(page, accounts.student);
		await page.goto(`/lms/courses/${course}/learn/1-1`);

		await expect(
			page.getByText("Phishing is the most common way an attack", {
				exact: false,
			})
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
		await expect(page.getByRole("link", { name: /any-file.*\.txt/ })).toBeVisible({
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
