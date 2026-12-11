/** The part of `get_user_info` that decides whether Flow's entry is shown. */
export interface FlowEntryUser {
	can_use_flow?: boolean
	is_instructor?: boolean
	is_moderator?: boolean
	is_evaluator?: boolean
	is_system_manager?: boolean
}

/**
 * Flow's chat is a staff tool here: instructors, moderators, evaluators and
 * admins get the entry, learners do not. `can_use_flow` alone is not enough —
 * a site that grants the Flow User role to everyone would otherwise put an
 * assistant panel in every learner's sidebar, where nothing in it is theirs.
 */
export function canSeeFlowEntry(user?: FlowEntryUser | null): boolean {
	if (!user?.can_use_flow) return false
	return Boolean(
		user.is_instructor ||
			user.is_moderator ||
			user.is_evaluator ||
			user.is_system_manager
	)
}
