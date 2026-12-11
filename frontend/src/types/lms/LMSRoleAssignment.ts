export type PeopleRole = 'Editor' | 'Grader'

export interface LMSRoleAssignment {
	name?: string
	parent?: string
	parentfield?: string
	parenttype?: string
	idx?: number
	/**	Member : Link - User	*/
	member: string
	/**	Role : Select	*/
	role: PeopleRole
}
