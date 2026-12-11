// The learner's Courses tab lists only what they are enrolled in, and the two
// tabs split that list by progress. The split is a server filter: the page must
// never fetch every course and sift it in the browser.
import { beforeEach, describe, expect, it, vi } from 'vitest'
import { reactive } from 'vue'
import { flushPromises, mount } from '@vue/test-utils'

const { sent } = vi.hoisted(() => ({
	sent: { filters: [] as Record<string, unknown>[] },
}))

vi.mock('frappe-ui', () => {
	const resource = (config: { url?: string }) => {
		const created = reactive({
			data: config?.url?.includes('get_course_count') ? 0 : null,
			hasNextPage: false,
			pageLength: 24,
			list: { loading: false, abort: () => {} },
			update: (options: { filters?: Record<string, unknown> }) => {
				if (options.filters) sent.filters.push(options.filters)
			},
			reload: () => Promise.resolve(),
			submit: () => {},
			abort: () => {},
		})
		return created
	}
	return {
		usePageMeta: () => {},
		createListResource: resource,
		createResource: resource,
		Button: { template: '<button />' },
		TabButtons: {
			props: ['options', 'modelValue'],
			emits: ['update:modelValue'],
			template: `<div>
				<button
					v-for="option in options"
					:key="option.value"
					:data-tab="option.value"
					@click="$emit('update:modelValue', option.value)"
				/>
			</div>`,
		},
	}
})

vi.mock('@/components/Layouts/pages/ListPage.vue', () => ({
	default: {
		template: '<div><slot name="toolbar" /></div>',
	},
}))
vi.mock('@/components/CourseCard.vue', () => ({
	default: { template: '<article />' },
}))

vi.stubGlobal('__', (s: string) => s)

// @ts-expect-error a JS SFC has no generated types (TS7016)
import MyCourses from '@/pages/Courses/MyCourses.vue'

const mountPage = () =>
	mount(MyCourses, {
		global: {
			provide: { $user: { data: { name: 'learner@example.com' } } },
			mocks: { __: (globalThis as any).__ },
		},
	})

beforeEach(() => {
	sent.filters.length = 0
})

describe('MyCourses', () => {
	it('asks only for the caller’s own courses, in progress first', async () => {
		mountPage()
		await flushPromises()

		expect(sent.filters[0]).toEqual({ enrolled: 1, progress: 'in_progress' })
	})

	it('switches to the completed half when that tab is picked', async () => {
		const wrapper = mountPage()
		await flushPromises()

		await wrapper.find('[data-tab="completed"]').trigger('click')
		await flushPromises()

		expect(sent.filters.at(-1)).toEqual({ enrolled: 1, progress: 'completed' })
	})
})
