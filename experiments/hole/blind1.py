"""BLIND1: notes written by a model that sees no story, no rule and no purpose.   python3 blind1.py pilot > script for the Workflow tool"""
import sys, os, json, random; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "shelf3")]; import shelf3 as s
FIELDS = """List 120 very different fields of human activity, nature and technique: trades, crafts, sports, kinds of cooking, medicine, farming, law, animals, plants, machines, music, transport, customs, money, building and so on, as mixed as possible. Two to five words each, no explanation, one a line, no numbers, nothing else. Do not use any tool; think for yourself."""
WRITE = """Below are 40 fields. For each write one short note of 50 to 80 words that tells ONE exact rule by which something in that field really runs: what is done, or what happens, in which case. Tell it so exactly that somebody could act on it without deciding anything himself. Take rules that are really in use, and choose freely; the 40 rules should differ as much as possible in what is done. Plain words, no headline, no names of persons. Do not use any tool; think for yourself.

FIELDS
%s

Answer with one line for each field and nothing else, in this form: number | note
"""
BAN = "time|clock|calendar|game|chess|puzzle|geometr|record|archiv|text|symmetr|matri|algebra"
def rules(): L, S0 = s.rules(); return "\n".join(f"{i+1}. (Place in the story: {S0[k]['unknown']}) Rule: {S0[k]['rules'][v]}" for i, (k, v) in enumerate(L)), L
def pilot():
    RU, L = rules(); N = json.load(open(s.O + "far.json")); r = random.Random("blind1 pilot"); C = r.sample(N, 12); json.dump([[c["kind"], c["version"]] for c in C], open(os.path.join(H, "..", "..", "results", "BLIND1", "pilot_controls.json"), "w"))
    print("export const meta = { name: 'short-notes-pilot', description: 'One writer, one reader: how often do freely chosen notes tell one of a list of rules', phases: [{ title: 'Fields' }, { title: 'Write' }, { title: 'Read' }] }")
    print("const F =", json.dumps(FIELDS), "\nconst W =", json.dumps(WRITE), "\nconst A =", json.dumps(s.ASK.replace("{rules}", RU), ensure_ascii=False), "\nconst C =", json.dumps([c["text"] for c in C], ensure_ascii=False), f"\nconst BAN = /{BAN}/i" + """
const f = await agent(F, { label: 'fields', phase: 'Fields', model: 'haiku', agentType: 'Explore' })
const all = f.split('\\n').map(x => x.replace(/^[-*\\d.\\s]+/, '').trim()).filter(x => x && x.length < 60 && !BAN.test(x))
const pick = Array.from({ length: 40 }, (_, i) => all[Math.floor(i * all.length / 40)])
const w = await agent(W.replace('%s', () => pick.map((x, i) => `${i + 1}. ${x}`).join('\\n')), { label: 'write', phase: 'Write', model: 'sonnet', agentType: 'Explore' })
const notes = []; for (const l of w.split('\\n')) { const m = l.match(/^\\W*(\\d+)\\W*\\|\\s*(.+)$/); if (m) notes.push({ n: +m[1], text: m[2] }) }
const items = notes.map(x => ({ sort: 'blind', n: x.n, text: x.text })).concat(C.map((t, i) => ({ sort: 'control', n: i, text: t }))), order = items.map((_, i) => i).sort((a, b) => (a * 31 + 11) % 53 - (b * 31 + 11) % 53)
const j = await agent(A.replace('{items}', () => order.map((q, i) => `[${i}] ${items[q].text}`).join('\\n')), { label: 'read', phase: 'Read', model: 'sonnet', agentType: 'Explore' })
return { fields: all.length, pick, items: order.map(q => items[q]), judged: j }""")
if __name__ == "__main__": dict(pilot=pilot)[sys.argv[1]]()
