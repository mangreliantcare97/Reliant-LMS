<template>
	<div
		v-if="isHomeLoading"
		class="flex flex-1 items-center justify-center py-20"
	>
		<LoadingIndicator class="size-5 text-ink-gray-5" />
	</div>
	<AdminHome v-else-if="isAdmin" :evals="adminEvals" />
	<CourseCatalog v-else :breadcrumbs="breadcrumbs">
		<template #heading>
			<div class="flex flex-wrap items-center justify-between gap-3 px-5 pt-5">
				<div>
					<h1 class="text-2xl-semibold text-ink-gray-9">{{ greeting }}</h1>
					<p class="mt-1.5 text-base text-ink-gray-6">{{ streakLine }}</p>
				</div>
				<button
					type="button"
					class="flex items-center gap-1.5 rounded-4 bg-surface-amber-2 px-2 py-1 text-base text-ink-gray-9"
					:aria-label="__('View learning streak: {0} days').format(streak)"
					@click="showStreakModal = true"
				>
					<span
						class="lucide-flame size-4 text-ink-amber-7"
						aria-hidden="true"
					/>
					{{ streak }}
				</button>
			</div>
		</template>
		<template v-if="evalCount" #after>
			<aside class="px-5 pb-5">
				<UpcomingEvaluations :forHome="true" stacked />
			</aside>
		</template>
	</CourseCatalog>
	<Streak v-model="showStreakModal" :streakInfo="streakInfo" />
</template>
<script setup lang="ts">
import { computed, inject, onMounted, ref } from 'vue'
import { call, createResource, LoadingIndicator, usePageMeta } from 'frappe-ui'
import { sessionStore } from '@/stores/session'
import AdminHome from '@/pages/Home/AdminHome.vue'
import CourseCatalog from '@/components/Courses/CourseCatalog.vue'
import Streak from '@/pages/Home/Streak.vue'
import UpcomingEvaluations from '@/components/UpcomingEvaluations.vue'
import { greeting as greet } from '@/pages/Home/greeting'

const user = inject<any>('$user')
const { brand } = sessionStore()
const evalCount = ref(0)
const showStreakModal = ref(false)

const fetchEvalCount = () => {
	call('frappe.client.get_count', {
		doctype: 'LMS Certificate Request',
		filters: {
			member: user?.data?.name,
			status: 'Upcoming',
			date: ['>=', inject<any>('$dayjs')().format('YYYY-MM-DD')],
		},
	}).then((data: any) => {
		evalCount.value = data
	})
}

// The same people the server counts as running Learning (LEARNING_ADMIN_ROLES), plus
// instructors and evaluators, who get the instructor view of home.
const isAdmin = computed(() => {
	return (
		user.data?.is_system_manager ||
		user.data?.is_moderator ||
		user.data?.is_instructor ||
		user.data?.is_evaluator
	)
})

const isHomeLoading = computed(() => {
	return Boolean(isAdmin.value && adminEvals.loading && !adminEvals.data)
})

onMounted(() => {
	if (!isAdmin.value) fetchEvalCount()
})

const adminEvals = createResource({
	url: 'lms.lms.api.get_admin_evals',
	auto: isAdmin.value ? true : false,
})

const streakInfo = createResource({
	url: 'lms.lms.api.get_streak_info',
	auto: true,
})

const streak = computed(() => streakInfo.data?.current_streak || 0)

const greeting = computed(() => greet(user.data?.full_name))

const streakLine = computed(() =>
	streak.value
		? __('Ten minutes today keeps your {0} day streak going.').format(
				streak.value
		  )
		: __('Ten minutes today starts a new streak.')
)

const breadcrumbs = computed(() => [
	{
		label: __('Home'),
	},
])

usePageMeta(() => {
	return {
		title: __('Home'),
		icon: brand.favicon,
	}
})
</script>
