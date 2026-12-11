import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { mount, type VueWrapper } from '@vue/test-utils'

const { createDocumentResource, userResource } = vi.hoisted(() => ({
	createDocumentResource: vi.fn(() => ({ doc: { name: 'LMS Settings' } })),
	userResource: {
		data: { is_moderator: false, is_instructor: true },
	},
}))

vi.mock('frappe-ui', () => {
	const wrapper = {
		template: '<div><slot name="title" /><slot name="label" /><slot /></div>',
	}
	return {
		Button: { template: '<button><slot /></button>' },
		Dialog: { Close: wrapper },
		SettingsContent: wrapper,
		SettingsDialog: {
			props: ['open', 'tab'],
			emits: ['update:open', 'update:tab'],
			template: '<div><slot name="title" /><slot /></div>',
		},
		SettingsNavGroup: wrapper,
		SettingsNavItem: wrapper,
		SettingsPanel: wrapper,
		SettingsSidebar: wrapper,
		Tooltip: wrapper,
		createDocumentResource,
	}
})

vi.mock('@vueuse/core', async () => {
	const { ref } = await import('vue')
	return { useElementSize: () => ({ width: ref(0) }) }
})

vi.mock('vue-router', () => ({ useRouter: () => ({}) }))

vi.mock('@/stores/settings', () => ({
	useSettings: () => ({ isSettingsMounted: false }),
}))

vi.mock('@/stores/user', () => ({
	usersStore: () => ({ userResource }),
}))

vi.mock('@/composables/useDirtyGuard', () => ({
	confirmLeave: vi.fn(),
	installDirtyGuard: () => vi.fn(),
}))

vi.mock('@/composables/useSettingsHash', async () => {
	const { computed, ref } = await import('vue')
	return {
		useSettingsHash: (tabs: any) => {
			const items = computed(() =>
				tabs.value.flatMap((group: any) => group.items)
			)
			return {
				items,
				isOpen: ref(true),
				activeTab: computed(() => items.value[0] ?? null),
				activeRecord: ref(null),
				selectTab: vi.fn(),
				selectRecord: vi.fn(),
				replaceRecord: vi.fn(),
				close: vi.fn(),
			}
		},
	}
})

vi.mock('@/utils/composables', async () => {
	const { ref } = await import('vue')
	return { useScreenSize: () => ({ isMobile: ref(false) }) }
})

vi.mock('@/utils/textDirection', () => ({
	inlineEndSide: () => 'right',
}))

vi.mock('@/components/Settings/settings', () => ({
	isGroupVisible: () => true,
	settingsTree: [
		{
			label: 'System Configuration',
			items: [
				{
					label: 'Signup',
					slug: 'signup',
					icon: 'lucide-log-in',
					page: {
						kind: 'fields',
						source: { doc: 'LMS Settings' },
					},
				},
			],
		},
	],
}))

vi.mock('@/components/Layouts/settings/desktop/SettingsFieldsPanel.vue', () => ({
	default: {
		name: 'SettingsFieldsPanel',
		props: ['page', 'title', 'data'],
		template: '<div data-testid="settings-fields-panel" />',
	},
}))

vi.mock('@/components/Layouts/settings/desktop/SettingsListPanel.vue', () => ({
	default: { template: '<div />' },
}))

import Settings from '@/components/Settings/Settings.vue'

let wrapper: VueWrapper | undefined
const mountSettings = () =>
	mount(Settings, { global: { mocks: { __: (text: string) => text } } })

beforeEach(() => {
	createDocumentResource.mockClear()
	userResource.data = { is_moderator: false, is_instructor: true }
})

afterEach(() => {
	wrapper?.unmount()
	wrapper = undefined
})

describe('Settings dialog document access', () => {
	it('does not read LMS Settings for a Course Creator', () => {
		wrapper = mountSettings()

		expect(
			wrapper.findComponent({ name: 'SettingsFieldsPanel' }).props('data')
		).toBeNull()
		expect(createDocumentResource).not.toHaveBeenCalled()
	})

	it('still reads LMS Settings for a Moderator', () => {
		userResource.data = { is_moderator: true, is_instructor: false }
		wrapper = mountSettings()

		expect(createDocumentResource).toHaveBeenCalledWith({
			doctype: 'LMS Settings',
			name: 'LMS Settings',
			auto: true,
		})
	})
})
