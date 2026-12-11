<template>
	<!-- A learner's Courses tab is what they are taking; everyone who builds courses
	     keeps the catalogue, with its drafts and the courses they made. -->
	<MyCourses v-if="isLearner" />
	<CourseCatalog v-else :breadcrumbs="breadcrumbs" />
	<router-view />
</template>
<script setup>
import { computed, inject } from 'vue'
import { usePageMeta } from 'frappe-ui'
import { sessionStore } from '@/stores/session'
import CourseCatalog from '@/components/Courses/CourseCatalog.vue'
import MyCourses from '@/pages/Courses/MyCourses.vue'

const user = inject('$user')
const { brand } = sessionStore()

const isLearner = computed(
	() =>
		Boolean(user.data) &&
		!user.data?.is_moderator &&
		!user.data?.is_instructor &&
		!user.data?.is_evaluator
)

const breadcrumbs = computed(() => [
	{
		label: __('Courses'),
		route: { name: 'Courses' },
	},
])

usePageMeta(() => {
	return {
		title: __('Courses'),
		icon: brand.favicon,
	}
})
</script>
