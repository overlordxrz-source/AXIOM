export const meta = { name: 'study1', description: 'Haiku looks for the rule of fully open machines and writes it as a small runnable structure', phases: [{ title: 'Study' }] }
const SC = { type: 'object', properties: { found: { type: 'boolean' }, code: { type: 'string', description: 'complete Python source with look, slots, learn, move; empty if not found' }, rule: { type: 'string', description: 'the rule in words, at most 60 words' } }, required: ['found', 'code', 'rule'] }
const D = '/private/tmp/claude-501/s/723110316957/scratchpad/sx/'
const ask = id => `An apparatus has a dial with the numbers 0 to 4095. One stroke turns the number x into f(x), by a fixed hidden rule. All 4096 strokes are recorded: ${D}${id}/strokes.json is a list, entry x is f(x). Seen as plain numbers the rule looks messy, but there is a second numbering y of the same numbers in which it is simple. Find it.

Then write the rule as four pure Python functions (no imports, no printing):
- look(x): the second numbering y (0 to 4095, one-to-one) in which the stroke is simple.
- slots(y): a list of names of the fixed amounts or entries that the stroke uses when it starts at y.
- learn(y, y2): if a stroke led from y to y2 (both seen through look), a dict {slot name: value} for exactly those slots.
- move(y, mem): the y2 after a stroke from y, when mem is a dict with the values of the slots.
Other apparatuses of the same kind have different amounts. So do not write the amounts you find into the program; they must be learnable from a few strokes by learn. All slots together may be at most 64.

Toy example, for a rule "take five times the number (mod 4096), then flip a fixed secret set of its binary digits": look = lambda x: 5*x % 4096; slots = lambda y: ["secret"]; learn = lambda y, y2: {"secret": y ^ y2}; move = lambda y, mem: y ^ mem["secret"].

Test: look is one-to-one; over all 4096 strokes the same slot always gets the same value; and move with the learned values gives every stroke right. Say found only if this test passes completely. Think about what kinds of second numbering and what kinds of simple strokes there could be, and let the data decide: which numbers x behave alike? Use Bash only for python3 calculations with that file (python3 - <<'EOF' ... EOF; write no files); look at nothing else on this computer. Work alone: do not call an advisor, another agent or any tool besides Bash and the one for handing in the result; a call for help also makes the attempt void. At most about 40 commands; if nothing passes by then, say found = false.`
const jobs = args.ids.flatMap(id => [1, 2, 3].map(k => [id, k])); let i = 0; const done = {}
jobs.sort((a, b) => a[1] - b[1])
const work = async () => { const out = []; while (i < jobs.length) { const [id, k] = jobs[i++]; const r = await agent(ask(id) + (k > 1 ? `\n(Attempt ${k}.)` : ''), { label: `${id} ${k}`, phase: 'Study', model: 'haiku', agentType: 'Explore', schema: SC }); out.push({ id, k, r }) } return out }
return (await parallel([work, work, work, work].slice(0, args.lanes || 4))).flat()
