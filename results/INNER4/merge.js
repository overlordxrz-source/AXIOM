export const meta = {
  name: 'merge-new-rules',
  description: 'Two mergers, each alone, clean and join a list of rules shared by different fields',
  phases: [{ title: 'Merge' }],
}
const S = { type: 'object', required: ['laws', 'thrown_out'], properties: {
  laws: { type: 'array', items: { type: 'object', required: ['entries', 'rule', 'situations', 'near_known'], properties: {
    entries: { type: 'array', items: { type: 'string' }, description: 'numbers of all entries that state this same rule, e.g. ["R4","R31"]' }, rule: { type: 'string' },
    situations: { type: 'array', items: { type: 'string' }, description: 'every situation kept, as entry.number, e.g. "R4.2"; from joined entries keep each situation once' },
    near_known: { type: 'array', items: { type: 'integer' }, description: 'numbers of known rules that are close relatives; empty if none' } } } },
  thrown_out: { type: 'array', items: { type: 'object', required: ['entry', 'reason', 'why'], properties: { entry: { type: 'string' }, reason: { type: 'string', enum: ['known', 'inexact', 'change over time', 'left-out field', 'too few situations', 'other'] }, known_number: { type: 'integer' }, why: { type: 'string' } } } } } }
const T = `Clean a list of rules that situations from different fields are said to obey in the same way.

Read exactly two files with the Read tool:
1. /Users/overlord/Projects/AXIOM/results/INNER4/mixed.txt : the list, entries R1, R2, ... each with a rule, a formula and numbered situations.
2. /Users/overlord/Projects/AXIOM/results/INNER4/known_rules.txt : 200 known rules, numbered.

Do this, by thinking, without any program:
- Throw out an entry whose rule is one of the known rules in other words, or a special case of one (reason "known", with its number).
- Throw out an entry whose rule is not exact, only a tendency or a loose likeness (reason "inexact").
- Throw out an entry that only makes sense as a change over time, or whose meaning belongs to time and calendars, games, geometry, records, text and language, symmetry, clocks or linear algebra.
- Join entries that state the same rule after renaming; in doubt, join. A rule and its mirror image (largest and smallest) are the same rule.
- Check every situation of the entries you keep: does it obey the rule exactly under the usual assumptions of its field? Is it a thing people study, not just the mathematical model? If not, drop that situation. If two situations of one law are nearly the same thing, keep one. A law needs situations from at least three different fields; otherwise throw it out ("too few situations").
- For every law you keep, name all known rules (numbers) that are close relatives: the same formula in part, a special case, a dual form, or a rule whose situations could easily be taken for situations of this one.
Every entry R1 to the last must appear exactly once: inside a law or among the thrown out.
Work alone, from your own knowledge. No web, no adviser tool, no other agent, no other file. Return the result with the structured output tool.`
return await parallel([1, 2].map(i => () => agent(T, { label: `merger ${i}`, phase: 'Merge', schema: S })))