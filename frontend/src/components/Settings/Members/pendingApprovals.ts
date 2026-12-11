import { markRaw } from 'vue'
import PendingApprovals from '@/components/Settings/Members/PendingApprovals.vue'
import { usersStore } from '@/stores/user'
import type { CustomPage } from '@/types/settingsSchema'

/**
 * Settings > Members: the sign-ups waiting to be let in. Any staff member may
 * open it, which is why its group carries an audience instead of taking the
 * Moderator default every other group has.
 */
export const canApproveSignups = (): boolean => {
	const user = usersStore().userResource.data
	return Boolean(
		user?.is_instructor ||
			user?.is_moderator ||
			user?.is_evaluator ||
			user?.is_system_manager
	)
}

export const pendingApprovalsSettingsPage: CustomPage = {
	kind: 'custom',
	get component() {
		return markRaw(PendingApprovals)
	},
}
