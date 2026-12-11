import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { flushPromises, mount, RouterLinkStub } from '@vue/test-utils'
import { reactive } from 'vue'

// The home page: one greeting for learners and instructors, a card that picks
// up where you left off, and a first-time page when there is nothing yet.

const seeds = vi.hoisted(() => ({}) as Record<string, unknown>)
const pushMock = vi.hoisted(() => vi.fn())

vi.mock('frappe-ui', async (importOriginal) => {
	const vue = await import('vue')
	const resource = (config: any) =>
		vue.reactive({
			data: seeds[config?.url] ?? null,
			fetched: seeds[config?.url] !== undefined,
			loading: false,
			submit: vi.fn(),
			reload: vi.fn(),
		})
	return {
		...(await importOriginal<Record<string, unknown>>()),
		createResource: resource,
		call: vi.fn(() => Promise.resolve('new-course')),
		toast: { success: vi.fn(), error: vi.fn() },
	}
})

vi.mock('vue-router', async (importOriginal) => ({
	...(await importOriginal<Record<string, unknown>>()),
	useRoute: () => ({ params: {}, query: {} }),
	useRouter: () => ({ push: pushMock }),
}))

const captured = vi.hoisted(() => [] as [string, Record<string, unknown>][])
vi.mock('@framework/ui/telemetry/index', () => ({
	useTelemetry: () => ({
		capture: (event: string, properties: Record<string, unknown>) =>
			captured.push([event, properties]),
	}),
}))

vi.mock('@/utils', () => ({ formatTime: (time: string) => time }))
vi.mock('@/utils/timezone', () => ({ formatTimezone: (zone: string) => zone }))
vi.mock('@/utils/routes', () => ({ profileRoute: () => ({ name: 'Profile' }) }))

import { greeting, welcome } from '@/pages/Home/greeting'
import ResumeCard from '@/pages/Home/ResumeCard.vue'
import AdminHome from '@/pages/Home/AdminHome.vue'
import AdminWelcome from '@/pages/Home/AdminWelcome.vue'
import AiConnect from '@/components/AI/AiConnect.vue'

const user = reactive({ data: { full_name: 'Meera Rao', username: 'meera' } })
const dayjs = (await import('dayjs')).default

const stubs = {
	RouterLink: RouterLinkStub,
	AdminWelcome: {
		name: 'AdminWelcome',
		template: '<div data-test="admin-welcome" />',
	},
	UpcomingEvaluations: { template: '<div />' },
}

const mountWith = (component: any, props: Record<string, unknown> = {}) =>
	mount(component, {
		props,
		global: {
			stubs,
			provide: { $user: user, $dayjs: dayjs },
			mocks: { __: (globalThis as any).__ },
		},
	})

beforeEach(() => {
	captured.length = 0
	for (const key of Object.keys(seeds)) delete seeds[key]
	vi.useFakeTimers({ toFake: ['Date'] })
})

afterEach(() => vi.useRealTimers())

describe('greeting', () => {
	it('greets by the time of day and first name', () => {
		vi.setSystemTime(new Date(2026, 10, 12, 9))
		expect(greeting('Meera Rao')).toBe('Good morning, Meera')
		vi.setSystemTime(new Date(2026, 10, 12, 14))
		expect(greeting('Meera Rao')).toBe('Good afternoon, Meera')
		vi.setSystemTime(new Date(2026, 10, 12, 19))
		expect(greeting('')).toBe('Good evening')
		expect(welcome('Asha K')).toBe('Welcome, Asha')
	})
})

describe('ResumeCard', () => {
	const props = {
		title: 'Fire Safety',
		meta: '2 of 5 lessons',
		action: 'Continue',
		route: { name: 'Lesson', params: { courseName: 'fire-safety' } },
	}

	it('makes the whole card one link through its button', () => {
		const wrapper = mountWith(ResumeCard, props)
		const links = wrapper.findAllComponents(RouterLinkStub)
		expect(links).toHaveLength(1)
		expect(links[0].props('to')).toEqual(props.route)
		// The link stretches over the card instead of a second link wrapping it.
		expect(links[0].classes()).toContain('after:inset-0')
	})

	it('says what the card is for and leaves out progress it does not have', () => {
		const wrapper = mountWith(ResumeCard, {
			...props,
			label: 'Finish your draft',
		})
		expect(wrapper.text()).toContain('Finish your draft')
		expect(wrapper.find('[role="progressbar"]').exists()).toBe(false)
	})
})

describe('AdminHome', () => {
	const made = (overrides: Record<string, unknown>) => ({
		type: 'Course',
		name: 'c1',
		title: 'A course',
		meta: '4 enrolled',
		published: true,
		route: { name: 'CourseDetail', params: { courseName: 'c1' } },
		...overrides,
	})

	it('shows the first-time page when the instructor has made nothing', async () => {
		seeds['lms.lms.home.admin_home'] = { items: [], resume: null }
		const wrapper = mountWith(AdminHome, {
			evals: { data: [] },
		})
		await flushPromises()
		expect(wrapper.find('[data-test="admin-welcome"]').exists()).toBe(true)
	})

	it('counts drafts when nothing is coming up', async () => {
		seeds['lms.lms.home.admin_home'] = {
			items: [
				made({ name: 'd1', published: false }),
				made({ name: 'd2', published: false }),
			],
			resume: made({ name: 'd1', published: false }),
		}
		const wrapper = mountWith(AdminHome, {
			evals: { data: [] },
		})
		await flushPromises()
		expect(wrapper.find('header p').text()).toBe(
			'2 drafts are waiting for you to publish.',
		)
		// No side column, so the list runs full width.
		expect(wrapper.find('aside').exists()).toBe(false)
	})

	it('reports which home it showed and which card was opened, as counts and kinds', async () => {
		seeds['lms.lms.home.admin_home'] = {
			items: [
				made({ name: 'd1', published: false, card: { title: 'A course' } }),
				made({ name: 'ex', example: true, card: { title: 'Example' } }),
			],
			resume: made({ name: 'd1', published: false }),
		}
		seeds['lms.lms.ai.api.ai_status'] = { ready: true }
		const wrapper = mount(AdminHome, {
			props: { evals: { data: [] } },
			global: {
				stubs: {
					...stubs,
					CourseCard: { template: '<article />' },
					BatchCard: { template: '<article />' },
				},
				provide: { $user: user, $dayjs: dayjs },
				mocks: { __: (globalThis as any).__ },
			},
		})
		await flushPromises()
		expect(captured).toContainEqual([
			'home_viewed',
			{
				role: 'admin',
				state: 'own_work',
				own_courses: 1,
				own_batches: 0,
				drafts: 1,
				has_resume: true,
				ai_ready: true,
			},
		])
		await wrapper.find('.contents').trigger('click')
		expect(captured.at(-1)).toEqual([
			'home_card_opened',
			{ kind: 'course', example: false, draft: true, position: 1 },
		])
	})
})

describe('AdminWelcome', () => {
	const mountWelcome = (example: unknown) =>
		mount(AdminWelcome, {
			props: { example },
			global: {
				stubs: { ...stubs, CharacterAvatar: { template: '<span />' } },
				provide: { $user: user },
				mocks: { __: (globalThis as any).__ },
			},
		})

	const ready = { chat_model: 'gemini', embedding_model: 'embed', ready: true }

	it('offers the demo course as a real example to open', () => {
		seeds['lms.lms.ai.api.ai_status'] = ready
		const wrapper = mountWelcome({
			name: 'demo',
			title: 'A guide to Frappe Learning',
			lessons: ['What is Frappe Learning?'],
			certificate: false,
			route: { name: 'CourseDetail', params: { courseName: 'demo' } },
		})
		expect(wrapper.text()).toContain('See an example course')
		expect(wrapper.text()).toContain('What do you want to teach?')
	})

	it('has no example link on a site without the demo course', () => {
		seeds['lms.lms.ai.api.ai_status'] = ready
		const wrapper = mountWelcome(null)
		expect(wrapper.text()).not.toContain('See an example course')
		expect(wrapper.text()).toContain('A topic that needs depth')
	})

	it('makes the course first when material is added, then opens it', async () => {
		seeds['lms.lms.ai.api.ai_status'] = ready
		const { call } = await import('frappe-ui')
		vi.mocked(call).mockClear()
		pushMock.mockClear()
		const wrapper = mountWelcome(null)
		await wrapper.find('textarea').setValue('Calm an angry customer')
		const material = wrapper
			.findAll('button')
			.find((b) => b.text().includes('Add a PDF, slides or documentation'))!
		await material.trigger('click')
		await flushPromises()

		expect(call).toHaveBeenCalledWith('lms.lms.ai.api.create_ai_course', {
			goal: 'Calm an angry customer',
		})
		expect(call).not.toHaveBeenCalledWith(
			'lms.lms.ai.api.draft_plan',
			expect.anything()
		)
		expect(pushMock).toHaveBeenCalledWith({
			name: 'NewCourse',
			query: { ai: 'new-course' },
		})
	})

	it('builds only once there is a goal, and drafts it at once', async () => {
		seeds['lms.lms.ai.api.ai_status'] = ready
		const { call } = await import('frappe-ui')
		vi.mocked(call).mockClear()
		pushMock.mockClear()
		const wrapper = mountWelcome(null)
		const build = wrapper
			.findAll('button')
			.find((b) => b.text().includes('Build it with Lumi'))!
		expect(build.attributes('disabled')).toBeDefined()

		await wrapper.find('textarea').setValue('Calm an angry customer')
		expect(build.attributes('disabled')).toBeUndefined()
		await build.trigger('click')
		await flushPromises()

		expect(call).toHaveBeenCalledWith('lms.lms.ai.api.create_ai_course', {
			goal: 'Calm an angry customer',
		})
		expect(call).toHaveBeenCalledWith('lms.lms.ai.api.draft_plan', {
			course: 'new-course',
		})
		expect(pushMock).toHaveBeenCalledWith({
			name: 'CourseDetail',
			params: { courseName: 'new-course' },
			hash: '#plan',
		})
	})

	it('puts connecting a model first when the site has none', () => {
		seeds['lms.lms.ai.api.ai_status'] = {
			chat_model: null,
			embedding_model: null,
			ready: false,
		}
		user.data = { ...user.data, is_moderator: true }
		const wrapper = mountWelcome(null)
		user.data = { full_name: 'Meera Rao', username: 'meera' }
		expect(wrapper.text()).toContain('Connect an AI provider')
		expect(wrapper.text()).not.toContain('What do you want to teach?')
		// The card sits last, after the two ways to teach.
		const sections = wrapper.findAll('section').map((s) => s.attributes('id'))
		expect(sections.at(-1)).toBe('connect-ai')
	})

	it('tells a course creator who cannot connect AI to ask their admin', () => {
		seeds['lms.lms.ai.api.ai_status'] = { chat_model: null, ready: false }
		const wrapper = mountWelcome(null)
		expect(wrapper.findComponent(AiConnect).exists()).toBe(false)
		expect(wrapper.text()).toContain(
			'AI is not connected yet. Ask your admin to connect an AI provider.',
		)
	})
})
