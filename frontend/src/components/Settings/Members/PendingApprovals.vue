<template>
	<SettingsLayout
		:title="__('Pending approvals')"
		:description="
			__(
				'Sign-ups waiting for someone to activate them. Anyone but a learner can let them in.'
			)
		"
	>
		<p v-if="pending.loading && !pending.data" class="text-p-sm text-ink-gray-6">
			{{ __('Loading…') }}
		</p>
		<div
			v-else-if="!pending.data?.length"
			class="flex flex-col gap-1 rounded-6 bg-surface-gray-2 px-6 py-10 text-center"
		>
			<p class="text-base text-ink-gray-8">{{ __('Nothing to approve') }}</p>
			<p class="text-p-sm text-ink-gray-6">
				{{ __('A new sign-up shows up here until someone activates it.') }}
			</p>
		</div>
		<ul v-else class="flex flex-col gap-1.5">
			<li
				v-for="row in pending.data"
				:key="row.name"
				class="flex items-center gap-3 rounded-6 bg-surface-gray-2 px-3 py-2"
			>
				<Avatar :image="row.user_image" :label="row.full_name" size="sm" />
				<div class="min-w-0 flex-1">
					<p class="truncate text-base text-ink-gray-8">{{ row.full_name }}</p>
					<p class="truncate text-p-sm text-ink-gray-6">{{ row.email }}</p>
					<p
						v-if="row.password_set"
						class="truncate text-p-sm text-ink-gray-6"
					>
						{{ __('Password set — activate to sign in') }}
					</p>
				</div>
				<div class="flex shrink-0 items-center gap-1">
					<Button
						variant="ghost"
						theme="red"
						:label="__('Reject')"
						:loading="rejecting === row.name"
						@click="confirmReject(row)"
					/>
					<Button
						variant="subtle"
						:label="__('Activate')"
						:loading="approving === row.name"
						@click="approve(row)"
					/>
				</div>
			</li>
		</ul>
	</SettingsLayout>
</template>

<script setup lang="ts">
import { Avatar, Button, call, createResource, toast } from 'frappe-ui'
import type { FrappeResourceError } from 'frappe-ui'
import { ref } from 'vue'
// @ts-expect-error utils/dialogs.js is still plain JS, so it has no declarations
import { createDialog } from '@/utils/dialogs'
import SettingsLayout from '@/components/Layouts/settings/desktop/SettingsLayout.vue'
import { memberError } from '@/components/Settings/Members/members'

// Settings > Members: every sign-up nobody has activated yet, for whoever on
// staff gets to it first. The approval itself has lived in User > Activate
// account since sign-ups were gated; this is the same list, without needing
// Settings > Users, which only a Moderator can open.

interface PendingSignup {
	name: string
	email: string
	full_name: string
	user_image?: string
	// Set at sign-up, so nothing has to be mailed once the account is active.
	password_set?: boolean
}

defineProps<{ label?: string }>()

const pending = createResource({
	url: 'lms.lms.user.get_pending_signups',
	auto: true,
})

const approving = ref('')
const rejecting = ref('')

const approve = (row: PendingSignup) => {
	approving.value = row.name
	call('lms.lms.user.approve_signup', { user: row.name })
		.then(() => {
			toast.success(__('{0} can now sign in.').format(row.full_name))
			pending.reload()
		})
		.catch((error) =>
			toast.error(
				memberError(
					error as FrappeResourceError,
					__('Unable to activate the account')
				)
			)
		)
		.finally(() => {
			approving.value = ''
		})
}

// A sign-up nobody wants has no reason to keep the row, so rejecting deletes
// the account instead of only marking it. The address may sign up again.
const reject = (row: PendingSignup, close: () => void) => {
	rejecting.value = row.name
	call('lms.lms.user.reject_signup', { user: row.name })
		.then(() => {
			close()
			toast.success(__('{0} was rejected.').format(row.full_name))
			pending.reload()
		})
		.catch((error) =>
			toast.error(
				memberError(
					error as FrappeResourceError,
					__('Unable to reject the sign-up')
				)
			)
		)
		.finally(() => {
			rejecting.value = ''
		})
}

const confirmReject = (row: PendingSignup) => {
	createDialog({
		title: __('Reject {0}?').format(row.full_name),
		message: __(
			'The account this sign-up made is deleted, and the address can sign up again later.'
		),
		size: 'sm',
		actions: [
			{
				label: __('Reject'),
				theme: 'red',
				variant: 'solid',
				onClick: ({ close }: { close: () => void }) => reject(row, close),
			},
		],
	})
}
</script>
