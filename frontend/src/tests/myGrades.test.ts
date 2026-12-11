import { describe, expect, it, vi } from 'vitest'
import { mount } from '@vue/test-utils'

import MyGrades from '@/pages/MyGrades.vue'

vi.stubGlobal('__', (text: string) => text)

// `String.format` is supplied by Frappe in the browser runtime.
String.prototype.format = function (...args: unknown[]) {
	return this.replace(/\{(\d+)\}/g, (_match: string, index: number) =>
		String(args[index])
	)
}

vi.mock('frappe-ui', () => ({
	createResource: (options: any) => ({
		data: options.transform(GRADES),
		loading: false,
	}),
	usePageMeta: () => {},
}))

vi.mock('@/stores/session', () => ({
	sessionStore: () => ({ brand: { favicon: '/favicon.ico' } }),
}))

// The real list draws a desk table and a phone card from the same columns; this
// keeps the assertions on what the page puts in them.
vi.mock('@/components/Layouts/pages/ListPage.vue', () => ({
	default: {
		props: ['rows', 'columns', 'title', 'emptyTitle'],
		template: `
			<div>
				<h1>{{ title }}</h1>
				<ul data-testid="columns">
					<li v-for="column in columns" :key="column.key">{{ column.label }}</li>
				</ul>
				<div v-for="row in rows" :key="row.name" data-testid="row">
					<slot name="cell" :column="{ key: 'activity' }" :row="row" />
					<slot name="cell" :column="{ key: 'score' }" :row="row" />
					<slot name="cell" :column="{ key: 'result' }" :row="row" />
				</div>
			</div>
		`,
	},
}))

const GRADES = [
	{
		name: 'quiz:passing-adults',
		activity_type: 'quiz',
		activity: 'passing-adults',
		title: 'Safeguarding check',
		course: 'safeguarding',
		course_title: 'Safeguarding adults',
		score: 4,
		score_out_of: 5,
		percentage: 80,
		passed: true,
		attempts: 2,
		submitted_on: '2026-02-03 10:00:00',
		url: '/quiz-submission/SUB-1',
	},
	{
		name: 'assignment:incident-report',
		activity_type: 'assignment',
		activity: 'incident-report',
		title: 'Incident report',
		course: 'safeguarding',
		course_title: 'Safeguarding adults',
		score: null,
		score_out_of: null,
		percentage: null,
		passed: null,
		attempts: 1,
		submitted_on: '2026-02-04 09:00:00',
		url: '/assignment-submission/incident-report/ASG-1',
	},
]

const mountPage = () =>
	mount(MyGrades, {
		global: {
			provide: { $dayjs: () => ({ format: () => '03 Feb 2026' }) },
			mocks: { __: (text: string) => text },
			stubs: {
				RouterLink: {
					props: ['to'],
					template: '<a :href="String(to)"><slot /></a>',
				},
			},
		},
	})

// A learner had nowhere to read the marks behind their completed lessons: the
// quiz card shows one attempt and an assignment only its own submission. Added
// with the My grades page for the QA defect.
describe('My grades', () => {
	it('lists each attempted activity with its score and result', () => {
		const wrapper = mountPage()
		const text = wrapper.text()

		expect(text).toContain('My grades')
		expect(text).toContain('Safeguarding check')
		expect(text).toContain('80%')
		expect(text).toContain('Passed')
	})

	it('names an assignment as awaiting a grade rather than scoring it', () => {
		const wrapper = mountPage()
		const text = wrapper.text()

		expect(text).toContain('Incident report')
		expect(text).toContain('Awaiting grade')
		expect(text).toContain('—')
	})

	it('links each activity to the submission behind it', () => {
		const links = mountPage()
			.findAll('a')
			.map((link) => link.attributes('href'))

		expect(links).toEqual([
			'/quiz-submission/SUB-1',
			'/assignment-submission/incident-report/ASG-1',
		])
	})

	it('heads the list with the columns it fills', () => {
		const labels = mountPage()
			.findAll('[data-testid="columns"] li')
			.map((label) => label.text())

		expect(labels).toEqual([
			'Course',
			'Activity',
			'Type',
			'Score',
			'Result',
			'Submitted',
		])
	})
})
