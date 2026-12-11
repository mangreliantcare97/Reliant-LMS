<template>
	<div
		class="flex items-center justify-end gap-2 rounded-4"
		:class="missingRing(missing)"
	>
		<FormControl
			:modelValue="amount || ''"
			type="number"
			min="0"
			variant="outline"
			:placeholder="__('Amount')"
			:aria-label="__('Amount')"
			class="w-32 shrink-0"
			@update:modelValue="
				(value: string) => emit('update:amount', Number(value) || 0)
			"
		>
			<template v-if="symbol" #prefix>
				<span
					class="inline-flex min-w-4 justify-center text-p-base text-ink-gray-6"
					aria-hidden="true"
				>
					{{ symbol }}
				</span>
			</template>
		</FormControl>
		<!-- One currency platform-wide, so this shows it rather than offering a choice. -->
		<span class="shrink-0 text-p-base text-ink-gray-6">{{ CURRENCY }}</span>
	</div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { FormControl } from 'frappe-ui'
import { missingRing } from '@/components/InlineEdit/fieldClasses'

/** The platform bills in GBP only, so a price is an amount in pounds. */
const CURRENCY = 'GBP'

const props = defineProps<{
	currency?: string | null
	amount?: number | null
	missing?: boolean
}>()

const emit = defineEmits<{
	'update:currency': [value: string]
	'update:amount': [value: number]
}>()

const symbol = computed<string>(() => {
	try {
		return (
			new Intl.NumberFormat(undefined, {
				style: 'currency',
				currencyDisplay: 'narrowSymbol',
				currency: props.currency || CURRENCY,
			})
				.formatToParts(0)
				.find((part) => part.type === 'currency')?.value || ''
		)
	} catch {
		return ''
	}
})
</script>
