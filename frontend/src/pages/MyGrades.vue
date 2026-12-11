<template>
	<ListPage
		:layout="'list'"
		:breadcrumbs="breadcrumbs"
		:title="__('My grades')"
		:columns="columns"
		:rows="rows"
		:loading="grades.loading"
		row-key="name"
		:empty-name="__('Grades')"
		empty-icon="lucide-clipboard-check"
		:empty-title="__('No grades yet')"
		:empty-description="
			__(
				'Take a quiz or submit an assignment and its result shows up here.'
			)
		"
	>
		<template #cell="{ column, row }">
			<router-link
				v-if="column.key === 'activity'"
				:to="gradeOf(row).url"
				class="truncate font-medium text-ink-gray-9 underline underline-offset-2"
			>
				{{ gradeOf(row).title }}
			</router-link>
			<span v-else-if="column.key === 'activity_type'">
				{{ typeLabel(row) }}
			</span>
			<span v-else-if="column.key === 'result'" :class="resultTone(row)">
				{{ resultLabel(row) }}
			</span>
			<span v-else-if="column.key === 'score'" class="tabular-nums">
				{{ scoreLabel(row) }}
			</span>
			<span v-else class="truncate">{{ row[column.key] }}</span>
		</template>
	</ListPage>
</template>

<script setup lang="ts">
import { createResource, usePageMeta } from 'frappe-ui'
import { computed, inject } from 'vue'
import { sessionStore } from '@/stores/session'
import ListPage from '@/components/Layouts/pages/ListPage.vue'
import type { Breadcrumb, ListColumn, ListRow } from '@/types'

/** One activity the learner has attempted, as `lms.lms.api.get_my_grades` sends it. */
interface Grade {
	name: string
	activity_type: 'quiz' | 'assignment'
	activity: string
	title: string
	course: string
	course_title: string
	score: number | null
	score_out_of: number | null
	percentage: number | null
	passed: boolean | null
	attempts: number
	submitted_on: string
	url: string
	/** Padding, so a row passes as the ListPage's Record. */
	[key: string]: unknown
}

const { brand } = sessionStore()
const dayjs = inject('$dayjs') as (date: string) => {
	format: (fmt: string) => string
}

const grades = createResource<Grade[]>({
	url: 'lms.lms.api.get_my_grades',
	auto: true,
	transform(data: Grade[]) {
		return data.map((grade) => ({
			...grade,
			submitted_on: dayjs(grade.submitted_on).format('DD MMM YYYY'),
		}))
	},
})

const rows = computed(() => grades.data || [])

const gradeOf = (row: ListRow): Grade => row as unknown as Grade

const columns = computed<ListColumn[]>(() => [
	{ label: __('Course'), key: 'course_title', width: '24%' },
	{ label: __('Activity'), key: 'activity', width: '30%' },
	{
		label: __('Type'),
		key: 'activity_type',
		width: '12%',
		hideOnMobile: true,
	},
	{ label: __('Score'), key: 'score', width: '14%' },
	{ label: __('Result'), key: 'result', width: '14%' },
	{
		label: __('Submitted'),
		key: 'submitted_on',
		width: '14%',
		hideOnMobile: true,
	},
])

const typeLabel = (row: ListRow): string =>
	gradeOf(row).activity_type === 'quiz' ? __('Quiz') : __('Assignment')

/** The percentage for a quiz; an assignment is graded by a person, not scored. */
const scoreLabel = (row: ListRow): string => {
	const grade = gradeOf(row)
	return grade.percentage == null
		? '—'
		: __('{0}%').format(Math.round(grade.percentage))
}

const resultLabel = (row: ListRow): string => {
	const grade = gradeOf(row)
	if (grade.passed === true) return __('Passed')
	if (grade.passed === false) return __('Not passed')
	return __('Awaiting grade')
}

const resultTone = (row: ListRow): string => {
	const grade = gradeOf(row)
	if (grade.passed === true) return 'text-ink-green-7'
	if (grade.passed === false) return 'text-ink-red-6'
	return 'text-ink-gray-6'
}

const breadcrumbs = computed<Breadcrumb[]>(() => [
	{
		label: __('My grades'),
		route: { name: 'MyGrades' },
	},
])

usePageMeta(() => {
	return {
		title: __('My grades'),
		icon: brand.favicon,
	}
})
</script>
