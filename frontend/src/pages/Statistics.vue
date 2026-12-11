<template>
	<div class="">
		<PageHeader :breadcrumbs="breadcrumbs" />
		<span class="sr-only" role="status">{{ loadingAnnouncement }}</span>
		<template v-if="showLearnerStatistics">
			<div class="p-5">
				<div
					class="statistics-cards grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4"
				>
					<Tooltip
						v-for="card in learnerCards"
						:key="card.key"
						:text="card.tooltip"
					>
						<NumberCard
							:title="card.title"
							:value="learnerStats.data?.[card.key] ?? 0"
							:loading="isPending(learnerStats)"
							:format="compactNumber"
						>
							<template #loading>
								<SkeletonText
									text="text-3xl-semibold"
									width="w-28"
									class="motion-safe:animate-pulse"
									aria-hidden="true"
								/>
							</template>
						</NumberCard>
					</Tooltip>
				</div>
				<div class="mt-8">
					<div class="mb-3 flex flex-wrap items-baseline justify-between gap-2">
						<h2 class="text-lg-semibold text-ink-gray-9">
							{{ __('Your courses') }}
						</h2>
						<span v-if="learnerStats.data" class="text-sm text-ink-gray-6">
							{{
								__('Average progress: {0}%').format(
									learnerStats.data.average_progress
								)
							}}
						</span>
					</div>
					<div
						v-if="learnerStats.data?.my_courses?.length"
						class="grid grid-cols-1 gap-4 @2xl:grid-cols-2"
					>
						<router-link
							v-for="course in learnerStats.data.my_courses"
							:key="course.name"
							:to="{
								name: 'CourseDetail',
								params: { courseName: course.name },
							}"
							class="rounded-6 border bg-surface-base p-4 hover:bg-surface-sidebar"
						>
							<div class="flex items-center justify-between gap-3">
								<span class="truncate font-medium text-ink-gray-9">
									{{ course.title }}
								</span>
								<span class="shrink-0 text-sm text-ink-gray-7">
									{{ Math.round(course.progress) }}%
								</span>
							</div>
							<ProgressBar
								:progress="course.progress"
								:label="__('Course progress')"
								class="mt-2"
							/>
						</router-link>
					</div>
					<p
						v-else-if="learnerStats.data"
						class="text-sm italic text-ink-gray-6"
					>
						{{
							__(
								'Enroll in a course to see your progress and certificates here.'
							)
						}}
					</p>
				</div>
			</div>
		</template>
		<div v-else-if="showGlobalStatistics" class="p-5">
			<!-- Window breakpoints, not the content area: Statistics keeps its full
			     layout and narrows when Flow docks, instead of dropping columns. -->
			<div
				class="statistics-cards grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4"
			>
				<Tooltip
					v-for="card in numberCards"
					:key="card.key"
					:text="card.tooltip"
				>
					<NumberCard
						:title="card.title"
						:value="chartDetails.data?.[card.key] ?? 0"
						:loading="isPending(chartDetails)"
						:format="compactNumber"
					>
						<!-- Only the number: these cards draw no delta row under it. -->
						<template #loading>
							<SkeletonText
								text="text-3xl-semibold"
								width="w-28"
								class="motion-safe:animate-pulse"
								aria-hidden="true"
							/>
						</template>
					</NumberCard>
				</Tooltip>
			</div>
			<div class="statistics-charts grid grid-cols-1 lg:grid-cols-2 gap-4 mt-4">
				<ChartCard class="h-72">
					<LineChart
						v-if="!signupsChart.data || hasPoints(signupsChart.data)"
						:data="signupsChart.data || []"
						:loading="isPending(signupsChart)"
						x="date"
						y="count"
						:title="__('Signups')"
						:subtitle="__('Signups per day')"
						:x-axis="{ type: 'time', timeGrain: 'day' }"
					/>
					<ChartEmptyState
						v-else-if="signupsChart.data"
						:title="__('Signups')"
						:subtitle="__('Signups per day')"
						:message="
							__(
								'New accounts on your site show up here, day by day, as people join.'
							)
						"
						icon="lucide-user-plus"
					/>
				</ChartCard>
				<ChartCard class="h-72">
					<LineChart
						v-if="!enrollmentChart.data || hasPoints(enrollmentChart.data)"
						:data="enrollmentChart.data || []"
						:loading="isPending(enrollmentChart)"
						x="date"
						y="count"
						:title="__('Enrollments')"
						:subtitle="__('Enrollments per day')"
						:x-axis="{ type: 'time', timeGrain: 'day' }"
					/>
					<ChartEmptyState
						v-else-if="enrollmentChart.data"
						:title="__('Enrollments')"
						:subtitle="__('Enrollments per day')"
						:message="
							__(
								'Each time a learner joins one of your courses, it shows up here.'
							)
						"
						icon="lucide-book-open"
					/>
				</ChartCard>
				<ChartCard class="h-72">
					<LineChart
						v-if="!certification.data || hasPoints(certification.data)"
						:data="certification.data || []"
						:loading="isPending(certification)"
						x="date"
						y="count"
						:title="__('Certifications')"
						:subtitle="__('Certifications per day')"
						:x-axis="{ type: 'time', timeGrain: 'day' }"
					/>
					<ChartEmptyState
						v-else-if="certification.data"
						:title="__('Certifications')"
						:subtitle="__('Certifications per day')"
						:message="
							__('Certificates your learners earn show up here, day by day.')
						"
						icon="lucide-badge-check"
					/>
				</ChartCard>
				<ChartCard class="h-72">
					<DonutChart
						v-if="!courseCompletion.data || hasCompletions"
						:data="completionSlices || []"
						:loading="isPending(courseCompletion)"
						category="label"
						value="value"
						:title="__('Completions')"
						:subtitle="__('Course Completion')"
						:center-label="__('Enrollments')"
					/>
					<ChartEmptyState
						v-else
						:title="__('Completions')"
						:subtitle="__('Course Completion')"
						:message="
							__(
								'When learners finish a course, you will see how many completed out of everyone enrolled.'
							)
						"
						icon="lucide-circle-check"
					/>
				</ChartCard>
			</div>
		</div>
		<div v-else class="p-5" aria-hidden="true">
			<div
				class="statistics-cards grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4"
			>
				<div
					v-for="i in 5"
					:key="i"
					class="h-24 rounded-6 bg-surface-gray-2 motion-safe:animate-pulse"
				/>
			</div>
		</div>
	</div>
</template>
<script setup>
import { createResource, Tooltip, usePageMeta } from 'frappe-ui'
import { ChartCard, DonutChart, LineChart, NumberCard } from 'frappe-ui/charts'
import { computed, watch } from 'vue'
import PageHeader from '@/components/Layouts/pages/PageHeader.vue'
import ChartEmptyState from '@/components/ChartEmptyState.vue'
import SkeletonText from '@/components/Skeletons/SkeletonText.vue'
import ProgressBar from '@/components/ProgressBar.vue'
import { compactNumber } from '@/utils/numberCardFormat'
import { sessionStore } from '../stores/session'
import { usersStore } from '../stores/user'
import { useLoadingAnnouncement } from '@/utils/a11y'

const session = sessionStore()
const { brand } = session
const { userResource } = usersStore()

const isStaff = computed(() =>
	Boolean(
		userResource.data?.is_instructor ||
			userResource.data?.is_moderator ||
			userResource.data?.is_evaluator
	)
)

// A learner sees their own numbers; the site-wide totals belong to staff (and
// to guests, for whom Statistics is the public activity page it has always been).
const showLearnerStatistics = computed(
	() => session.isLoggedIn && Boolean(userResource.data) && !isStaff.value
)
const showGlobalStatistics = computed(
	() => !session.isLoggedIn || (Boolean(userResource.data) && isStaff.value)
)

const numberCards = [
	{ key: 'courses', title: __('Courses'), tooltip: __('Published Courses') },
	{ key: 'users', title: __('Signups'), tooltip: __('Active Members') },
	{
		key: 'enrollments',
		title: __('Enrollments'),
		tooltip: __('Course Enrollments'),
	},
	{
		key: 'completions',
		title: __('Completions'),
		tooltip: __('Course Completions'),
	},
	{
		key: 'certifications',
		title: __('Certifications'),
		tooltip: __('Certified Members'),
	},
]

const learnerCards = computed(() => [
	{
		key: 'courses',
		title: __('Courses'),
		tooltip: __('Courses you are enrolled in'),
	},
	{
		key: 'in_progress',
		title: __('In Progress'),
		tooltip: __('Courses you have started but not finished'),
	},
	{
		key: 'completed',
		title: __('Completed'),
		tooltip: __('Courses you have completed'),
	},
	{
		key: 'lessons_completed',
		title: __('Lessons Completed'),
		tooltip: __('Lessons you have finished'),
	},
	{
		key: 'certifications',
		title: __('Certificates'),
		tooltip: __('Certificates you have earned'),
	},
])

const breadcrumbs = computed(() => {
	return [
		{
			label: __('Statistics'),
			route: {
				name: 'Statistics',
			},
		},
	]
})

const chartDetails = createResource({
	url: 'lms.lms.api.get_chart_details',
	cache: ['statistics'],
	auto: false,
})

const signupsChart = createResource({
	url: 'lms.lms.utils.get_chart_data',
	params: {
		chart_name: 'New Signups',
	},
	auto: false,
})

const enrollmentChart = createResource({
	url: 'lms.lms.utils.get_chart_data',
	cache: ['enrollments'],
	params: {
		chart_name: 'Course Enrollments',
	},
	auto: false,
})

const certification = createResource({
	url: 'lms.lms.utils.get_chart_data',
	cache: ['certifications'],
	params: {
		chart_name: 'Certification',
	},
	auto: false,
})

const courseCompletion = createResource({
	url: 'lms.lms.utils.get_course_completion_data',
	auto: false,
	cache: ['courseCompletion'],
})

const learnerStats = createResource({
	url: 'lms.lms.api.get_learner_statistics',
	auto: false,
})

const globalResources = [
	chartDetails,
	signupsChart,
	enrollmentChart,
	certification,
	courseCompletion,
]

// Each view fetches only what it shows: a learner never loads the site's
// numbers, and a staff member never loads a learner's own.
watch(
	() => showGlobalStatistics.value,
	(show) => {
		if (!show) return
		for (const resource of globalResources) {
			if (!resource.data && !resource.loading) resource.fetch()
		}
	},
	{ immediate: true }
)

watch(
	() => showLearnerStatistics.value,
	(show) => {
		if (show && !learnerStats.data && !learnerStats.loading)
			learnerStats.fetch()
	},
	{ immediate: true }
)

// A flat line at zero says nothing on a new site, so it gives way to a
// sentence about what will show up there.
const hasPoints = (data) => Boolean(data?.some((point) => point.count > 0))

// A donut with zero completions conveys nothing, so it shows a sentence until
// at least one learner has completed a course.
const hasCompletions = computed(() => {
	const completed = courseCompletion.data?.find((d) => d.label === 'Completed')
	return (completed?.value || 0) > 0
})

// The server labels each slice in English.
const completionSlices = computed(() =>
	courseCompletion.data?.map((slice) => ({ ...slice, label: __(slice.label) }))
)

// Not yet answered and not failed: a refetch keeps its data and its chart.
const isPending = (resource) => !resource.data && !resource.error

const loadingAnnouncement = useLoadingAnnouncement(
	() => {
		if (showLearnerStatistics.value) return isPending(learnerStats)
		if (showGlobalStatistics.value) return globalResources.some(isPending)
		return true
	},
	() => __('Statistics loaded')
)

usePageMeta(() => {
	return {
		title: __('Statistics'),
		icon: brand.favicon,
	}
})
</script>

<style scoped>
[data-theme='dark'] .statistics-charts {
	--chart-sequential-1: var(--dark-cyan-200);
}
</style>
