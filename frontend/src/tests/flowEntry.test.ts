import { describe, expect, it } from 'vitest'
import { canSeeFlowEntry } from '@/utils/flowEntry'

const canUseFlow = { can_use_flow: true }

describe('canSeeFlowEntry', () => {
	it('hides the entry from a learner, even when the site grants Flow', () => {
		// A site that gives LMS Student the Flow User role must not put an
		// assistant panel in a learner's sidebar.
		expect(canSeeFlowEntry({ ...canUseFlow })).toBe(false)
	})

	it('shows the entry to the staff roles that author and run courses', () => {
		expect(canSeeFlowEntry({ ...canUseFlow, is_instructor: true })).toBe(true)
		expect(canSeeFlowEntry({ ...canUseFlow, is_moderator: true })).toBe(true)
		expect(canSeeFlowEntry({ ...canUseFlow, is_evaluator: true })).toBe(true)
		expect(canSeeFlowEntry({ ...canUseFlow, is_system_manager: true })).toBe(
			true
		)
	})

	it('hides the entry when the site gives the user no Flow access', () => {
		expect(canSeeFlowEntry({ can_use_flow: false, is_moderator: true })).toBe(
			false
		)
		expect(canSeeFlowEntry({ is_system_manager: true })).toBe(false)
		expect(canSeeFlowEntry(null)).toBe(false)
		expect(canSeeFlowEntry(undefined)).toBe(false)
	})
})
