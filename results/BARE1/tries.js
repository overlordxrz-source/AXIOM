export const meta = {
  name: 'bare1-tries',
  description: 'Ten separate small-model agents each try one problem without tools',
  phases: [{ title: 'Tries' }],
}
const Q = "A signal processor has two memory banks. Each of the twelve data arrays A to L must be stored whole in one of the two banks; any number of arrays fits into a bank. Only certain pairs of arrays matter. Some pairs are read in the same instruction: if the two arrays lie in different banks, this happens at once and cycles are saved; if they lie in the same bank, nothing is saved. Other pairs are read through one shared address counter: if the two arrays lie in different banks, the counter must be reloaded and cycles are lost; if they lie in the same bank, nothing is lost.\nCycles saved if in different banks: A-G 8, A-H 10, B-I 7, B-K 13, C-K 8, C-L 9, D-F 9, D-G 7, F-I 3, H-L 14.\nCycles lost if in different banks: A-J 7, B-D 11, C-D 6, E-F 5, E-G 12, E-J 4.\nWhat is the largest net saving (all savings minus all losses) that a placement can reach? Give one whole number."
const P = Q + '\n\nWork this out by thinking alone. Do not use any tool: no code, no files, no search. Show the main steps briefly. The last line of your reply must be exactly "ANSWER: " followed by your number.'
phase('Tries')
const out = []
for (const group of [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10]]) {
  const r = await parallel(group.map(i => () => agent(P, { label: 'try ' + i, phase: 'Tries', model: 'haiku' })))
  r.forEach((t, k) => out.push({ n: group[k], text: t }))
}
return out
