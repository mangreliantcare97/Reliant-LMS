<template>
	<FileUploader
		:fileTypes="['.pdf']"
		:private="true"
		@success="attach"
		@failure="onFailure"
	>
		<template #default="{ uploading, progress, openFileSelector }">
			<Button
				size="sm"
				variant="subtle"
				icon-left="lucide-upload"
				:loading="uploading"
				:label="buttonLabel(uploading, progress)"
				@click="openFileSelector"
			/>
		</template>
	</FileUploader>
</template>

<script setup lang="ts">
import { Button, FileUploader, createResource, toast } from 'frappe-ui'
import { resourceErrorMessage } from '@/utils/resource'
import { uploadErrorMessage } from '@/utils/uploadErrorMessage'

/**
 * Attaches a certificate PDF made outside the template to a learner's
 * certificate, issuing the certificate when they hold none. The backend checks
 * that the caller may issue it and that the learner passed; this control is only
 * shown in the staff views.
 */
const props = defineProps<{
	member: string
	course?: string | null
	batchName?: string | null
	/** The learner's certificate, when one was already issued. */
	certificate?: string | null
}>()

const emit = defineEmits<{ uploaded: [] }>()

const saving = createResource({ url: 'lms.lms.api.attach_custom_certificate' })

const buttonLabel = (uploading: boolean, progress: number): string => {
	if (uploading) return __('Uploading {0}%').format(String(progress))
	return props.certificate
		? __('Replace certificate PDF')
		: __('Upload certificate (PDF)')
}

const attach = (file: { file_url: string }): void => {
	saving
		.submit({
			member: props.member,
			file_url: file.file_url,
			course: props.course || undefined,
			batch_name: props.batchName || undefined,
			certificate: props.certificate || undefined,
		})
		.then(
			() => {
				toast.success(__('Certificate PDF saved'))
				emit('uploaded')
			},
			(error: unknown) =>
				toast.error(
					resourceErrorMessage(error, __('Could not save the certificate PDF'))
				)
		)
}

const onFailure = (error: unknown): void => {
	toast.error(uploadErrorMessage(error))
}
</script>
