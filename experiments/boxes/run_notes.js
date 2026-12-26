export const meta = { name: 'boxes-notes', description: 'Haiku turns each trade note into a small runnable structure', phases: [{ title: 'Translate' }] }
const SC = { type: 'object', properties: { code: { type: 'string', description: 'the complete Python source with the four functions look, slots, learn, move' }, strokes_foretold: { type: 'string', description: 'how many recorded strokes your structure is consistent with, of 16' } }, required: ['code', 'strokes_foretold'] }
const D = '/private/tmp/claude-501/s/723110316957/scratchpad/nx/'
const ask = id => `Turn a workshop note into a small Python program. The note is in ${D}${id}/note.txt (read it with cat). It describes how a number x from 0 to 4095 becomes another number from 0 to 4095, and ends with 16 strokes recorded in that workshop.

Split what the note says into a way of LOOKING at the number and a way of MOVING, and write four pure functions (standard Python, no imports needed, no printing):
- look(x): the other number y (0 to 4095, one-to-one) that belongs to x according to the note.
- slots(y): a list of names of the fixed but unknown amounts or entries that the stroke uses when it starts at y.
- learn(y, y2): if a stroke led from y to y2 (both already seen through look), a dict {slot name: value} for exactly those slots.
- move(y, mem): the y2 after a stroke from y, when mem is a dict with the values of the slots.
The amounts themselves are different in every workshop, so do not write the recorded amounts into the program: other people will use the same four functions with amounts learned from their own strokes.

Toy example, for a note that would say "take five times the number (mod 4096), then flip a fixed secret set of its binary digits": look = lambda x: 5*x % 4096; slots = lambda y: ["secret"]; learn = lambda y, y2: {"secret": y ^ y2}; move = lambda y, mem: y ^ mem["secret"].

Check your program with python3 on the 16 recorded strokes: look must be one-to-one; for every stroke x->z, move(look(x), learn(look(x), look(z))) must equal look(z); and whenever two strokes use the same slot, they must give it the same value. If something disagrees, read the note again. Use Bash only for reading that file and for python3 calculations (python3 - <<'EOF' ... EOF; write no files); look at nothing else on this computer. Give back the source.`
let i = 0; const ids = args.ids
const work = async () => { const out = []; while (i < ids.length) { const id = ids[i++]; const r = await agent(ask(id), { label: id, phase: 'Translate', model: 'haiku', agentType: 'Explore', schema: SC }); out.push({ id, r }) } return out }
return (await parallel([work, work, work, work].slice(0, args.lanes || 4))).flat()
