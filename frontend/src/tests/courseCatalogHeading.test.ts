import { describe, expect, it, vi } from 'vitest'
import { mount } from '@vue/test-utils'
import { reactive } from 'vue'

// /lms used to carry two <h1>s: the greeting Home passes in the #heading slot, and
// the list title CourseCatalog gave ListPage. WCAG 2.2 AA wants one. The list title
// stays the h1 only when the caller supplies no heading of its own.

vi.mock('frappe-ui', async (importOriginal) => {
	const vue = await import('vue')
	const blank = () => vue.reactive({ data: null, loading: false })
	return {
		...(await importOriginal<Record<string, unknown>>()),
		call: vi.fn(() => Promise.resolve(null)),
		createResource: () =>
			vue.reactive({
				...blank(),
				submit: vi.fn(),
				reload: vi.fn(() => Promise.resolve()),
				abort: vi.fn(),
			}),
		createListResource: () =>
			vue.reactive({
				data: [],
				loading: false,
				pageLength: 24,
				start: 0,
				hasNextPage: false,
				list: { loading: false, abort: vi.fn() },
				update: vi.fn(),
				reload: vi.fn(() => Promise.resolve()),
				next: vi.fn(),
			}),
	}
})

vi.mock('vue-router', async (importOriginal) => ({
	...(await importOriginal<Record<string, unknown>>()),
	useRouter: () => ({ replace: vi.fn(), push: vi.fn() }),
}))

vi.mock('@/composables/useTabCategories', () => ({
	useTabCategories: () => ({
		categories: reactive([]),
		categoryOptions: reactive([]),
		loadCategories: vi.fn(),
	}),
}))

vi.mock('@/composables/useFlowChanges', () => ({ useFlowChanges: vi.fn() }))
vi.mock('@framework/ui/telemetry', () => ({
	useTelemetry: () => ({ capture: vi.fn() }),
}))
vi.mock('@/utils', async (importOriginal) => ({
	...(await importOriginal<Record<string, unknown>>()),
	canCreateCourse: () => false,
}))
vi.mock('@/utils/dataImport', () => ({ canImportData: () => false }))

import CourseCatalog from '@/components/Courses/CourseCatalog.vue'

// The real ListPage draws its <h1> from `title`; this stands in for it so the test
// reads the prop the catalogue passes rather than frappe-ui's internals.
const ListPageStub = {
	props: { title: { type: String, default: '' } },
	template: `
		<div>
			<h1 v-if="title" data-testid="list-title">{{ title }}</h1>
			<slot name="toolbar" />
		</div>
	`,
}

const mountCatalog = (slots: Record<string, string> = {}) =>
	mount(CourseCatalog, {
		props: { breadcrumbs: [{ label: 'Courses' }] },
		slots,
		global: {
			provide: {
				$user: reactive({ data: { name: 'meera' } }),
				$dayjs: () => ({ format: () => '' }),
			},
			mocks: { __: (text: string) => text },
			stubs: {
				ListPage: ListPageStub,
				ListToolbar: true,
				CategoryChips: true,
				FilterSelect: true,
				EmptyStateActions: true,
				CourseCard: true,
				CardSkeleton: true,
				SkeletonText: true,
			},
		},
	})

describe('CourseCatalog: page heading', () => {
	it('gives the page its h1 as the list title when the caller passes no heading', () => {
		const wrapper = mountCatalog()
		const headings = wrapper.findAll('h1')
		expect(headings.map((heading) => heading.text())).toEqual(['Courses'])
	})

	it('leaves the h1 to a caller that passes its own heading', () => {
		const wrapper = mountCatalog({
			heading: '<h1 data-testid="own-heading">Good morning</h1>',
		})
		expect(wrapper.find('[data-testid="list-title"]').exists()).toBe(false)
		expect(wrapper.findAll('h1').map((heading) => heading.text())).toEqual([
			'Good morning',
		])
	})
})
