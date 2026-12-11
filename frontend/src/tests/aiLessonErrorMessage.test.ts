/**
 * An AI lesson step that fails must tell the learner why. frappe-ui's `call`
 * puts the endpoint path in `error.message` ("/api/method/… ValidationError")
 * and the server's own text in `error.messages`, so reading `.message` showed
 * the learner an endpoint name instead of "AI is not connected yet…".
 */
import { describe, expect, it, vi } from 'vitest'
import { flushPromises, mount } from '@vue/test-utils'

const toastError = vi.hoisted(() => vi.fn())

vi.mock('frappe-ui', () => ({
	toast: { error: toastError },
	Button: {
		props: ['disabled', 'loading'],
		emits: ['click'],
		template:
			'<button :disabled="disabled" @click="$emit(\'click\')"><slot /></button>',
	},
}))

const submitScenario = vi.hoisted(() => vi.fn())
vi.mock('@/utils/lessonApi', () => ({
	lessonApi: { submitScenario },
}))

import ScenarioStep from '@/components/AI/steps/ScenarioStep.vue'

const scenario = {
	content: {
		situation: 'An invoice from your manager arrives with a new bank account.',
		choices: [{ text: 'Pay it' }, { text: 'Call them on a known number' }],
	},
}

const mountStep = () =>
	mount(ScenarioStep, {
		props: { activity: scenario, lesson: 'L3' },
		global: { mocks: { __: (globalThis as any).__ } },
	})

const answer = async (check: 'Check' = 'Check') => {
	const wrapper = mountStep()
	await wrapper.get('[role="radio"]').trigger('click')
	await wrapper
		.findAll('button')
		.find((b) => b.text() === check)!
		.trigger('click')
	await flushPromises()
	return wrapper
}

// What frappe-ui's call() throws for a failed whitelisted method.
const requestError = (messages: string[]) =>
	Object.assign(
		new Error('/api/method/lms.lms.ai.api.submit_scenario ValidationError'),
		{ messages }
	)

describe('a failed AI lesson step', () => {
	it('tells the learner what the server said, not the endpoint name', async () => {
		submitScenario.mockRejectedValueOnce(
			requestError([
				'AI is not connected yet. Open Home and connect an AI provider.',
			])
		)
		await answer()
		expect(toastError).toHaveBeenCalledWith(
			'AI is not connected yet. Open Home and connect an AI provider.'
		)
		expect(toastError.mock.calls[0][0]).not.toContain('/api/method/')
	})

	it('falls back to a plain sentence when the server said nothing useful', async () => {
		submitScenario.mockRejectedValueOnce(
			requestError(['Internal Server Error'])
		)
		await answer()
		expect(toastError).toHaveBeenCalledWith('Could not check your answer.')
	})
})
