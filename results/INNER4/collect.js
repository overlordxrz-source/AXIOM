export const meta = {
  name: 'collect-new-rules',
  description: 'Two collectors name rules shared by situations of different fields that are not on the used list',
  phases: [{ title: 'Collect' }],
}
const S = { type: 'object', required: ['rules', 'stopped_because'], properties: { stopped_because: { type: 'string' }, rules: { type: 'array', items: { type: 'object', required: ['rule', 'formula', 'widely_stated', 'who_states_it', 'situations'], properties: {
  rule: { type: 'string', description: 'at most 15 words, no names of things of any field' }, formula: { type: 'string' },
  widely_stated: { type: 'boolean', description: 'true only if you are sure that textbooks or papers state that at least two of these situations obey the same rule' }, who_states_it: { type: 'string' },
  situations: { type: 'array', minItems: 4, maxItems: 6, items: { type: 'object', required: ['field', 'name', 'this_is_that'], properties: { field: { type: 'string', enum: ['physics', 'chemistry', 'biology and medicine', 'brain and mind', 'ecology', 'earth and climate', 'engineering', 'economics and finance', 'social science', 'computing'] }, name: { type: 'string', description: 'at most 10 words, ordinary words of the field, a thing or question people study' }, this_is_that: { type: 'string', description: 'which quantity here plays which role in the formula' } } } } } } } } }
const T = side => `Collect rules that situations from different fields obey in exactly the same way.

First read this one file with the Read tool: /Users/overlord/Projects/AXIOM/results/INNER4/known_rules.txt. It lists 200 rules that are already used. Bring only rules that are NOT on it, also not in other words and not as a special case of one of them.

A rule says how quantities depend on each other, what stays the same, or what is largest or smallest. Give it in at most 15 words without names of things, and as a formula. For each rule give four to six situations, each from a different field, that obey it exactly (after renaming the quantities), not only roughly alike. Each situation must be something people study for its own sake, not just the mathematical model itself. The names of the situations of one rule should share no word.

Leave out:
- rules that only make sense as a change over time (growth, decay, oscillation, spreading in time);
- anything whose meaning belongs to: time and calendars, games, geometry, records, text and language, symmetry, clocks, linear algebra;
- pure mathematics or statistics as a situation.

Start from this side and then go wherever you find something: ${side}. Think of rules of many different kinds: balances, thresholds, trade-offs with a best middle, sharing and dividing, series and parallel arrangements, limits set by the weakest part, packing and covering, matching and pairing, averages that mislead, counting rules, ordering rules, conserved sums, scaling with size, signals and noise, choices under limits.

At least 12 of your rules must be links that are NOT widely stated: you know of no textbook or paper saying that any two of the situations obey the same rule (widely_stated false, who_states_it empty), and yet you can show by the formula that they do. Look for these on purpose.

Bring at least 30 rules; go on until 10 tries in a row bring nothing new, but stop at 45. Quality before number: leave out every rule where you doubt that all its situations obey it exactly. Work from memory. Use no web, no adviser tool, no other agent, no other file and no program. Return the result with the structured output tool.`
const sides = ['physics, chemistry, engineering, earth and climate', 'living things, medicine, brain, economics, society, computing']
return await parallel(sides.map((s, i) => () => agent(T(s), { label: `collector ${i + 1}`, phase: 'Collect', model: 'sonnet', schema: S })))