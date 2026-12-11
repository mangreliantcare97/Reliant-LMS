<template>
	<div class="flex items-center gap-x-4 mt-2">
		<a
			v-if="linkedin"
			:href="safeUrl(linkedin)"
			v-external
			:aria-label="__('LinkedIn')"
		>
			<Linkedin class="size-4 text-ink-gray-5 cursor-pointer" />
		</a>
	</div>
</template>
<script setup lang="ts">
import { Linkedin } from 'lucide-vue-next'
import { safeUrl } from '@/utils/safeUrl'

defineProps<{
	linkedin?: string | null
}>()
</script>
