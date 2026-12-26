export const meta = { name: 'chain-notes', description: 'Haiku writes each trade note as a chain of runnable steps', phases: [{ title: 'Translate' }] }
const SC = { type: 'object', properties: { code: { type: 'string', description: 'the complete Python source that defines STEPS' }, strokes_foretold: { type: 'string', description: 'how many recorded strokes your chain is consistent with, of 16' } }, required: ['code', 'strokes_foretold'] }
const D = '/private/tmp/claude-501/s/723110316957/scratchpad/nx/'
const ask = id => `Turn a workshop note into a small Python program. The note is in ${D}${id}/note.txt (read it with cat). It describes how a number x from 0 to 4095 becomes another number from 0 to 4095, and ends with 16 strokes recorded in that workshop.

Write what happens to the number as steps, one after the other, from the old number to the new one. Define a Python list STEPS, in order. Every step takes a number from 0 to 4095 and gives a number from 0 to 4095, one-to-one. There are two kinds:
- a fixed step, the same in every workshop of this kind: ("fixed", function), where function(y) gives the next number;
- an open step, which uses amounts or entries that are unknown and different from workshop to workshop: ("open", slots, learn, move), where slots(y) is a list of names of the unknown entries the step uses when it starts at y; learn(y, y2) is a dict {slot name: value} for exactly those slots, given that this step led from y to y2; move(y, mem) is the number after the step, when mem holds the values of the slots.
Use exactly one open step, as many fixed steps before and after it as the note needs, and do not melt two different things into one step. The last step must end at the new number itself. Do not write the recorded amounts into the program. Standard Python, no imports needed, no printing; a fixed step may use a table that your program computes.

Toy example, for a note that would say "take five times the number (mod 4096), then flip a fixed secret set of its binary digits": STEPS = [("fixed", lambda x: 5*x % 4096), ("open", lambda y: ["secret"], lambda y, y2: {"secret": y ^ y2}, lambda y, mem: y ^ mem["secret"])]

Check your program with python3 on the 16 recorded strokes: every fixed step must be one-to-one on 0..4095; for every stroke x->z, carry x forward through the fixed steps before the open one, carry z backwards through the fixed steps after it, learn from that pair, and see that the same slot always gets the same value and that the whole chain gives z. If something disagrees, read the note again. Use Bash only for reading that file and for python3 calculations (python3 - <<'EOF' ... EOF; write no files); look at nothing else on this computer. Work alone: no advisor, no other agent, no other tool. Give back the source.`
let i = 0; const ids = args.ids
const work = async () => { const out = []; while (i < ids.length) { const id = ids[i++]; const r = await agent(ask(id), { label: id, phase: 'Translate', model: 'haiku', agentType: 'Explore', schema: SC }); out.push({ id, r }) } return out }
return (await parallel([work, work, work, work].slice(0, args.lanes || 4))).flat()
