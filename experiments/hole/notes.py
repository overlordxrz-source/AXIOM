"""Cards for the 38 told notes of the shelf: the same unknown place as in a question, with one version of its rule told, but another trade, other sizes and one other rule changed.
python3 notes.py cards | keep TASKOUT"""
import json, os, random, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import hole1 as h
TR = {"row": ["seats on a long bench in a station hall", "young trees planted along a dike", "stalls along a market street"], "queue": ["a barber's shop", "a village doctor's waiting room", "a car wash"], "cut": ["a rope on a sailing ship", "a strip of leather at a saddler's", "a plank in a sawmill"], "merge": ["drops of fat on a soup", "small parishes joining into larger ones", "children forming teams at a summer camp"],
 "news": ["a joke going round a boarding school", "sailors passing on a tale in a fleet", "an alarm call in a colony of birds"], "stock": ["medicine in a hospital store", "cut flowers at a stall", "milk at a dairy counter"], "order": ["coal at a smithy", "screws in a small factory", "hay at a riding stable"], "land": ["posters pasted along a fence", "rugs thrown down along a corridor", "boats pulled up along a river bank", "sheets of paper falling on a long table"],
 "walk": ["a token on a long board game", "a lift moving between floors", "a monkey on a long rope ladder"], "fund": ["a card player with chips", "a captain trading cargoes", "a gardener with seed grain", "a band risking its earnings on concerts"], "tank": ["a reservoir behind a dam", "a grain silo at a mill", "the coal bunker of a power station"], "offers": ["choosing somebody for a job after interviews, each with a mark", "a driver choosing a camp site along a road, each with a quality", "a ship owner looking for a cargo, each with a price"]}
HEAD = """Write short descriptions in plain English. Each describes exactly how something runs in a certain trade. You get cards. A card gives a PATTERN (a process), one PLACE in it, the RULE that holds at that place, and the TRADE in which your description is set. Do not use any tool, program or file; just write.

For each card:
- Set the description in the TRADE, with its own people, goods and figures. Do not use the figures of the pattern.
- Keep the place and its rule: the situation named under PLACE has to come up in your description, and the RULE has to be told there exactly, in the words of the trade. Where the rule contains a length of time, a sum or an amount, keep its proportion to the other figures.
- Change exactly one OTHER rule of the pattern (not the place, not only a figure), so that the process is not the same one retold. Say in `changed` in a few words what you changed.
- 70 to 130 words. Tell everything needed to rebuild the process. Do not say that there is a pattern, a place or a rule; do not compare with anything; do not ask a question and do not give any result.

"""
def cards():
    r = random.Random("hole1 notes"); P = []; key = []
    for k in h.F:
        for t, v in zip(r.sample(TR[k], len(TR[k])), h.V[k]): key.append(dict(kind=k, version=v, trade=t))
    r.shuffle(key); P = []
    for g in range(4):
        q = key[g::4]; t = HEAD
        for i, x in enumerate(q, 1): f = h.F[x["kind"]]; x["card"] = [g, i]; t += f"CARD {i}\nPATTERN: {f['known']} The condition that is left open there: {f['cond'].format('...')}\nPLACE: {f['hole'].replace('It is not known ', '')}\nRULE at this place (S stands for {f['S']} {f['unit']} in the pattern): {next(y['rule'] for y in h.HO[x['kind']]['versions'] if y['name'] == x['version'])}\nTRADE: {x['trade']}\n\n"
        P.append((f"notes_{g}", t))
    s = dict(type="string"); json.dump(key, open(h.R + "notes_key.json", "w"), indent=0); open(h.S + "notes.js", "w").write(h.ask("write-short-descriptions", "Writers describe how things run in certain trades", P, "sonnet", dict(type="object", required=["descriptions"], properties=dict(descriptions=dict(type="array", items=dict(type="object", required=["card", "text", "changed"], properties=dict(card=dict(type="integer"), text=s, changed=s))))))); print(len(key), "cards; words", [len(p.split()) for _, p in P]); print(P[0][1][len(HEAD):][:1500])
def keep(f):
    z = json.load(open(f)); z = z["result"] if isinstance(z, dict) else z; A = {(int(x["id"][-1]), d["card"]): d for x in z for d in x["answer"]["descriptions"]}; K = json.load(open(h.R + "notes_key.json"))
    for x in K: d = A[tuple(x["card"])]; x.update(text=d["text"], changed=d["changed"])
    json.dump(K, open(h.R + "notes.json", "w"), indent=1, ensure_ascii=False); print(len(K), "notes; words", sorted(len(x["text"].split()) for x in K))
FAR = """Write short descriptions in plain English of how something runs. You get cards. A card gives a PATTERN (a process), one PLACE in it and the RULE that holds at that place. Do not use any tool, program or file; just write.

For each card:
- Take only the IDEA of the rule: what is done at such a place, not the process around it. Think of something from a quite different part of life or science (nature, the body, cooking, law, music, sport, machines, language, history ...) in which the same idea holds, and which is NOT a process of the pattern: other things happen, for another purpose, and hardly any noun or verb of the card is needed to tell it. No two of your descriptions may come from the same field.
- Tell in 60 to 100 words how that thing runs, with the idea told plainly as part of it. It has to be true or at least usual in that field. Name the field in `field`.
- Somebody who knows only your text should be able to say in general words what is done at that place, and it should be what the rule says.
- Do not mention the card, a pattern or a rule; do not compare with anything.

"""
def far():
    r = random.Random("hole1 far"); key = [dict(kind=k, version=v) for k in h.F for v in h.V[k]]; r.shuffle(key); P = []
    for g in range(4):
        q = key[g::4]; t = FAR
        for i, x in enumerate(q, 1): f = h.F[x["kind"]]; x["card"] = [g, i]; t += f"CARD {i}\nPATTERN: {f['known']}\nPLACE: {f['hole'].replace('It is not known ', '')}\nRULE at this place (S stands for {f['S']} {f['unit']}): {next(y['rule'] for y in h.HO[x['kind']]['versions'] if y['name'] == x['version'])}\n\n"
        P.append((f"far_{g}", t))
    s = dict(type="string"); json.dump(key, open(h.R + "far_key.json", "w"), indent=0); open(h.S + "far.js", "w").write(h.ask("write-far-descriptions", "Writers describe things from quite different fields", P, "sonnet", dict(type="object", required=["descriptions"], properties=dict(descriptions=dict(type="array", items=dict(type="object", required=["card", "field", "text"], properties=dict(card=dict(type="integer"), field=s, text=s))))))); print(len(key), "cards")
def keepfar(f):
    z = json.load(open(f)); z = z["result"] if isinstance(z, dict) else z; A = {(int(x["id"][-1]), d["card"]): d for x in z for d in x["answer"]["descriptions"]}; K = json.load(open(h.R + "far_key.json"))
    for x in K: d = A[tuple(x["card"])]; x.update(text=d["text"], field=d["field"])
    json.dump(K, open(h.R + "far.json", "w"), indent=1, ensure_ascii=False); print(len(K), "far notes; words", sorted(len(x["text"].split()) for x in K))
if __name__ == "__main__": dict(cards=cards, keep=keep, far=far, keepfar=keepfar)[sys.argv[1]](*sys.argv[2:])
