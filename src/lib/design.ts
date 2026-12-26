/**
 * The two sides of an interface for AI. Every card and page kicker uses the
 * same words; `people` direct and check an agent; for `agents`, the agent is the user.
 */
export const SURFACES = [
  { key: 'people', label: 'Interface for people' },
  { key: 'agents', label: 'Interface for agents' },
] as const;

export type Surface = (typeof SURFACES)[number]['key'];

export function surfaceLabel(key: Surface): string {
  return SURFACES.find((s) => s.key === key)?.label ?? '';
}
