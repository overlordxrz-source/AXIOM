export const meta = { name: 'far1-solver', description: 'Claude Haiku looks for a short sequence of presses in complete tables, in its head, without hurry', phases: [{ title: 'Try' }] }
const SC = { type: 'object', properties: {
  presses: { type: 'string', description: 'the sequence, letters only, for example ABBAC; empty if you found none' },
  statement: { type: 'string', description: 'a general statement about the tables which you checked on several entries, written with a, b and the buttons, and whether it held; empty if you checked none' },
  how: { type: 'string', description: 'in at most 50 words: how you found the sequence, or where the search stopped' } }, required: ['presses', 'statement', 'how'] }
const ask = id => `Solve one puzzle. Its text is in ${args.dir}/${id}.txt: read it with one cat command. That is the only command you may run. After that use no tool, no program, no file and no adviser: work in your head, from the tables; anything else makes the attempt void. There is no hurry: think for as long as it takes, and do not stop at the first idea that fails. If in the end you find no sequence, hand in an empty one.`
let i = 0; const ids = args.ids
const work = async () => { const out = []; while (i < ids.length) { const id = ids[i++]; const r = await agent(ask(id), { label: id, phase: 'Try', model: 'haiku', effort: args.effort || 'medium', agentType: args.type || 'Plan', schema: SC }); out.push({ id, r }) } return out }
return (await parallel([work, work, work, work].slice(0, args.lanes || 4))).flat()
