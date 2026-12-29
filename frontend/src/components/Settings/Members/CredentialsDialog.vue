<template>
	<Dialog
		:open="open"
		:title="__('Login credentials')"
		size="sm"
		:actions="[
			{
				label: __('Done'),
				variant: 'solid',
				onClick: () => emit('update:open', false),
			},
		]"
		@update:open="(value) => emit('update:open', value)"
	>
		<div class="space-y-4">
			<p class="text-p-base text-ink-gray-6">
				{{
					__(
						'Send these to the user. The password is shown only once and cannot be recovered.'
					)
				}}
			</p>
			<div
				class="space-y-1 rounded border border-outline-gray-2 p-3 font-mono text-p-base text-ink-gray-8"
			>
				<div>{{ credentials?.email }}</div>
				<div>{{ credentials?.password }}</div>
			</div>
			<Button @click="copyCredentials">
				{{ copied ? __('Copied') : __('Copy credentials') }}
			</Button>
		</div>
	</Dialog>
</template>

<script setup lang="ts">
import { Button, Dialog, toast } from 'frappe-ui'
import { ref, watch } from 'vue'
import type { LoginCredentials } from '@/components/Settings/Members/members'

// The one place a generated password is shown: after creating a member, and
// after resetting one. The server keeps only its hash, so this is the admin's
// only chance to copy it.
const props = defineProps<{
	open: boolean
	credentials: LoginCredentials | null
}>()

const emit = defineEmits<{ 'update:open': [open: boolean] }>()

const copied = ref(false)

watch(
	() => props.open,
	(open) => {
		if (open) copied.value = false
	}
)

const copyCredentials = async () => {
	if (!props.credentials) return
	const text = `${props.credentials.email}\n${props.credentials.password}`
	try {
		await navigator.clipboard.writeText(text)
		copied.value = true
	} catch {
		toast.error(__('Could not copy the credentials.'))
	}
}
</script>
