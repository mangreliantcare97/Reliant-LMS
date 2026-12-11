import type { APIRequestContext, Page } from "@playwright/test";
import { expect, request as playwrightRequest } from "@playwright/test";
import { apiBaseURL, benchHeaders } from "../config";
import { csrfToken } from "../helpers";

// The QA accounts the role suite signs in as. Secrets live in the environment;
// the defaults match the local dev bench so `yarn playwright test e2e/roles`
// works out of the box there.
export type Account = { email: string; password: string };

export const accounts = {
	admin: {
		email: process.env.E2E_ADMIN_USER || "Administrator",
		password: process.env.E2E_ADMIN_PASSWORD || "admin",
	},
	moderator: {
		email: process.env.E2E_MODERATOR_USER || "e2e.moderator@example.com",
		password: process.env.E2E_MODERATOR_PASSWORD || "Moderator@123",
	},
	creator: {
		email: process.env.E2E_CREATOR_USER || "e2e.creator@example.com",
		password: process.env.E2E_CREATOR_PASSWORD || "Creator@123",
	},
	evaluator: {
		email: process.env.E2E_EVALUATOR_USER || "e2e.user.evaluator@example.com",
		password: process.env.E2E_EVALUATOR_PASSWORD || "Evaluator@123",
	},
	student: {
		email: process.env.E2E_STUDENT_USER || "e2e.student@example.com",
		password: process.env.E2E_STUDENT_PASSWORD || "Student@123",
	},
} satisfies Record<string, Account>;

/** Sign in through the real /login form and land in the SPA. */
export async function loginAs(page: Page, account: Account) {
	// The e2e project opens every test with the staff storage state; drop it so
	// the login page renders instead of redirecting an existing session home.
	await page.context().clearCookies();
	// Without the hint Frappe sends a System User (Administrator) to /desk
	// after signing in, which is not the surface under test.
	await page.goto("/login?redirect-to=%2Flms");
	await page.locator("#login_email").fill(account.email);
	await page.locator("#login_password").fill(account.password);
	await page.getByRole("button", { name: "Continue", exact: true }).click();
	// The redirect target carries `/lms` in its query, so wait on the path.
	await page
		.waitForURL((url) => !url.pathname.startsWith("/login"), {
			timeout: 30000,
		})
		.catch(() => undefined);
	if (new URL(page.url()).pathname.startsWith("/login")) {
		throw new Error(
			`Login as ${account.email} did not leave /login: ${(
				await page.locator("body").innerText()
			).slice(0, 400)}`
		);
	}
	if (!new URL(page.url()).pathname.startsWith("/lms")) {
		await page.goto("/lms");
	}
	// The SPA boots after the redirect; wait for its main landmark.
	await expect(page.getByRole("main")).toBeVisible({ timeout: 30000 });
}

/** Drop this browser context's Frappe session. */
export async function logout(page: Page) {
	await page.context().clearCookies();
	await page.goto("/lms");
}

export type Api = {
	ctx: APIRequestContext;
	post: (method: string, form?: Record<string, string>) => Promise<unknown>;
	get: (method: string, params?: Record<string, string>) => Promise<unknown>;
	insert: (doc: Record<string, unknown>) => Promise<string>;
	setValue: (
		doctype: string,
		name: string,
		values: Record<string, unknown>
	) => Promise<unknown>;
	remove: (doctype: string, name: string) => Promise<unknown>;
	list: (
		doctype: string,
		filters?: Record<string, unknown>,
		fields?: string[]
	) => Promise<Record<string, unknown>[]>;
	dispose: () => Promise<void>;
};

/**
 * An API context signed in as `account`, with the CSRF token Frappe requires
 * for POSTs. Used for fixtures and cleanup the UI does not offer.
 */
export async function apiAs(account: Account): Promise<Api> {
	const ctx = await playwrightRequest.newContext({
		baseURL: apiBaseURL,
		extraHTTPHeaders: benchHeaders,
	});
	const login = await ctx.post("/api/method/login", {
		form: { usr: account.email, pwd: account.password },
	});
	if (!login.ok()) {
		throw new Error(
			`API login as ${account.email} failed: ${login.status()} ${await login.text()}`
		);
	}
	const headers = { "X-Frappe-CSRF-Token": await csrfToken(ctx) };

	const call = async (method: string, form: Record<string, string>) => {
		const response = await ctx.post(`/api/method/${method}`, {
			headers,
			form,
		});
		const body = await response.json().catch(() => ({}));
		if (!response.ok()) {
			throw new Error(
				`${method} failed: ${response.status()} ${JSON.stringify(body).slice(0, 400)}`
			);
		}
		return (body as { message?: unknown }).message;
	};

	const api: Api = {
		ctx,
		post: call,
		async get(method, params = {}) {
			const response = await ctx.get(`/api/method/${method}`, { params });
			const body = await response.json().catch(() => ({}));
			if (!response.ok()) {
				throw new Error(
					`${method} failed: ${response.status()} ${JSON.stringify(body).slice(0, 400)}`
				);
			}
			return (body as { message?: unknown }).message;
		},
		async insert(doc) {
			const message = (await call("frappe.client.insert", {
				doc: JSON.stringify(doc),
			})) as { name: string };
			return message.name;
		},
		async setValue(doctype, name, values) {
			return call("frappe.client.set_value", {
				doctype,
				name,
				fieldname: JSON.stringify(values),
			});
		},
		async remove(doctype, name) {
			return call("frappe.client.delete", { doctype, name });
		},
		async list(doctype, filters = {}, fields = ["name"]) {
			const response = await ctx.get("/api/method/frappe.client.get_list", {
				params: {
					doctype,
					filters: JSON.stringify(filters),
					fields: JSON.stringify(fields),
					limit_page_length: "0",
				},
			});
			const body = (await response.json()) as {
				message?: Record<string, unknown>[];
			};
			return body.message ?? [];
		},
		dispose: () => ctx.dispose(),
	};
	return api;
}

/** Removes a document if it exists, ignoring a already-gone row. */
export async function removeQuietly(api: Api, doctype: string, name?: string) {
	if (!name) return;
	await api.remove(doctype, name).catch(() => undefined);
}

export async function usernameOf(api: Api, email: string) {
	const [user] = await api.list("User", { email }, ["name", "username"]);
	return user as { name: string; username: string } | undefined;
}
