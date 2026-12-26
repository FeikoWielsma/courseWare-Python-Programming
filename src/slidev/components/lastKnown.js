// The value now, in the nearest earlier state that has one, or in the first later one.
export function lastKnownIn(states, step, pick) {
  const candidates = [...states.slice(0, step + 1).reverse(), ...states.slice(step + 1)]
  return candidates.map(pick).find(value => value !== undefined)
}
