<template>
	<section v-if="entries.length || editable || isPending">
		<div class="mb-4 flex items-baseline justify-between gap-4">
			<div class="flex items-center gap-1.5">
				<h2 class="text-3xl-semibold text-ink-gray-9">{{ __('Schedule') }}</h2>
				<InfoTip
					v-if="editable && !isPending && !entries.length"
					:label="__('About the schedule')"
					:text="__('Shown to enrolled learners once you add timetable entries or classes')"
				/>
			</div>
			<SkeletonText
				v-if="isPending"
				text="text-p-base"
				width="w-24"
				class="w-24 motion-safe:animate-pulse"
				aria-hidden="true"
			/>
			<span v-else-if="entries.length" class="text-p-base text-ink-gray-6">
				{{ countLabel }}
			</span>
		</div>
		<ListSkeleton
			v-if="isPending"
			:rows="1"
			:columns="2"
			bordered
		/>
		<OverviewEmptyTile
			v-else-if="!entries.length"
			icon="lucide-calendar-plus"
			:title="emptyState.title"
			:description="emptyState.description"
		>
			<Button
				v-if="batchName && needsProvider"
				variant="subtle"
				:label="__('Open Settings')"
				@click="router.push({ ...route, hash: '#settings' })"
			/>
			<Button
				v-else-if="batchName"
				data-testid="schedule-add-class"
				variant="subtle"
				@click="openBatchForm(router, 'NewLiveClass', batchName, route.hash)"
			>
				<template #prefix>
					<span class="lucide-plus size-4" />
				</template>
				{{ __('Schedule a class') }}
			</Button>
		</OverviewEmptyTile>
		<ul
			v-else
			class="divide-y divide-outline-gray-1 overflow-hidden rounded-5 border border-outline-gray-2"
		>
			<li
				v-for="entry in entries"
				:key="entry.name"
				class="flex items-center gap-4 px-4 py-2.5 text-p-base"
			>
				<span class="w-24 shrink-0 text-p-sm text-ink-gray-6">
					{{ entry.date ? dayjs(entry.date).format('ddd, D MMM') : '' }}
				</span>
				<a
					v-if="safeUrl(entry.url)"
					:href="safeUrl(entry.url)"
					class="min-w-0 flex-1 truncate text-ink-gray-8 hover:underline"
				>
					{{ entry.title || entry.reference_docname }}
				</a>
				<span v-else class="min-w-0 flex-1 truncate text-ink-gray-8">
					{{ entry.title || entry.reference_docname }}
				</span>
			</li>
		</ul>
	</section>
</template>

<script setup lang="ts">
import { computed, watch } from 'vue'
import { Button, createResource } from 'frappe-ui'
import InfoTip from '@/components/InfoTip.vue'
import { useRoute, useRouter } from 'vue-router'
import dayjs from '@/utils/dayjs'
import { safeUrl } from '@/utils/safeUrl'
import { openBatchForm } from '@/composables/useBatchForms'
import { injectBatchForm } from '@/pages/Batches/composables/useBatchForm'
import OverviewEmptyTile from '@/pages/Batches/components/overview/OverviewEmptyTile.vue'
import ListSkeleton from '@/components/Skeletons/ListSkeleton.vue'
import SkeletonText from '@/components/Skeletons/SkeletonText.vue'

interface TimetableEntry {
	name: string
	title?: string
	date?: string
	start_time?: string
	end_time?: string
	reference_doctype?: string
	reference_docname?: string
	url?: string
	completed?: boolean
}

const route = useRoute()
const router = useRouter()
const form = injectBatchForm()

/** The batch's timetable entries, including live classes when the batch shows them. */
const props = defineProps<{
	/** Unset for a batch not saved yet, which has no schedule. */
	batchName?: string
	/** Editors see the empty schedule; learners see nothing until entries exist. */
	editable?: boolean
}>()

const timetable = createResource({
	url: 'lms.lms.doctype.lms_batch.lms_batch.get_batch_timetable',
	makeParams: () => ({ batch: props.batchName }),
	auto: false,
	onError() {},
})

watch(
	() => props.batchName,
	(name) => {
		if (!name) return
		timetable.abort()
		timetable.reload()
	},
	{ immediate: true }
)

const entries = computed<TimetableEntry[]>(
	() => (timetable.data as TimetableEntry[] | null) || []
)

const isPending = computed<boolean>(
	() =>
		Boolean(props.batchName) && timetable.loading && !timetable.data
)

// The same check as the Classes tab: a class needs a Zoom or Google Meet account.
const needsProvider = computed<boolean>(() => {
	const doc = form?.doc.value
	if (doc?.conferencing_provider === 'Zoom') return !doc.zoom_account
	if (doc?.conferencing_provider === 'Google Meet')
		return !doc.google_meet_account
	return true
})

const emptyState = computed(() =>
	props.batchName && needsProvider.value
		? {
				title: __('Set up live classes'),
				description: __(
					'Pick Zoom or Google Meet for this batch in Settings, then schedule classes your students join from here.'
				),
		  }
		: {
				title: __('No schedule yet'),
				description: __(
					'Timetable entries and live classes will appear here.'
				),
		  }
)

const countLabel = computed<string>(() =>
	entries.value.length === 1
		? __('1 scheduled item')
		: __('{0} scheduled items').format(entries.value.length)
)
</script>
