<template>
	<ListPage
		:breadcrumbs="breadcrumbs"
		:title="__('My courses')"
		:rows="courses.data || []"
		:loading="courses.list.loading || reloading"
		:total-count="courseCount"
		:has-next-page="courses.hasNextPage"
		v-model:page-length="pageLength"
		:empty-name="__('Courses')"
		empty-icon="lucide-book-open"
		:empty-title="
			tab === 'completed'
				? __('No completed courses yet')
				: __('No courses in progress')
		"
		:empty-description="emptyDescription"
		@load-more="courses.next()"
	>
		<template #empty-actions>
			<Button
				variant="subtle"
				:label="__('Browse courses')"
				:route="{ name: 'Home' }"
			/>
		</template>

		<template #toolbar>
			<div class="flex flex-wrap items-center gap-2 px-5 pb-4">
				<TabButtons v-model="tab" :options="tabs" />
			</div>
		</template>

		<template #card-skeleton>
			<CardSkeleton image :lines="4" footer />
		</template>

		<template #card="{ row }">
			<CourseCard
				:course="row"
				:to="{ name: 'CourseDetail', params: { courseName: row.name } }"
			/>
		</template>
	</ListPage>
</template>
<script setup>
import {
	Button,
	createListResource,
	createResource,
	TabButtons,
} from 'frappe-ui'
import ListPage from '@/components/Layouts/pages/ListPage.vue'
import CourseCard from '@/components/CourseCard.vue'
import CardSkeleton from '@/components/Skeletons/CardSkeleton.vue'
import { computed, inject, onMounted, ref, watch } from 'vue'
import { useFlowChanges } from '@/composables/useFlowChanges'

/** The Courses tab for a learner: only what they are enrolled in. */
const user = inject('$user')

const tabs = [
	{ label: __('In progress'), value: 'in_progress' },
	{ label: __('Completed'), value: 'completed' },
]
const tab = ref('in_progress')

const breadcrumbs = computed(() => [
	{
		label: __('Courses'),
		route: { name: 'Courses' },
	},
])

const emptyDescription = computed(() =>
	tab.value === 'completed'
		? __('Finish a course and it moves here.')
		: __(
				'Courses you are enrolled in show up here. Find one in the catalogue on Home.'
		  )
)

const filters = computed(() => ({
	enrolled: 1,
	progress: tab.value,
}))

const courses = createListResource({
	doctype: 'LMS Course',
	url: 'lms.lms.utils.get_courses',
	cache: ['myCourses', user?.data?.name],
	pageLength: 24,
	start: 0,
})

const courseCountResource = createResource({
	url: 'lms.lms.utils.get_course_count',
	makeParams: () => ({ filters: filters.value }),
})

const courseCount = computed(() => courseCountResource.data ?? null)

const reloading = ref(false)

const reloadCourses = async () => {
	reloading.value = true
	try {
		await courses.reload()
	} finally {
		reloading.value = false
	}
}

const load = () => {
	courses.list.abort()
	courses.update({ filters: filters.value, start: 0 })
	reloadCourses()
	courseCountResource.abort()
	courseCountResource.submit()
}

onMounted(load)
watch(tab, load)

useFlowChanges({
	doctypes: ['LMS Enrollment', 'LMS Course Progress'],
	reload: load,
})

const pageLength = computed({
	get: () => courses.pageLength,
	set: (value) => {
		courses.update({ pageLength: value, start: 0 })
		reloadCourses()
	},
})
</script>
