# fixed before looking at any output: ten real messages of the owner that name a topic, and the card(s) that must come IN FULL (all of a group joined by +; | = either will do)
import re,sys,importlib.util
R='/private/tmp/claude-501/s/723110316957/scratchpad/oldmem/'; s=importlib.util.spec_from_file_location('m',R+'scripts/recall.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
m.ROOT='/Users/overlord/Projects/AXIOM'; m.CARDS=R+'research/CARDS.md'; m.cards.__defaults__=(R+'research/CARDS.md',)
W={'2026-12-24_LANGUAGE_EXPANSION.md':'Learning to discover|Reusing what was learned','2026-12-23_FOUR_CAPABILITIES.md':'Wipe test|Small machines','2026-12-24_LEARNING_WHAT_TO_ASK.md':'Learning what to ask','2026-12-24_ORDER_BLIND_AND_DEPTH.md':'Chains of symbols','2026-12-24_THREE_FORMS_OF_COMPLEMENTARITY.md':'Failures that complete each other','2026-12-24_OWNER_AFTER_EXTEND1.md':'Search from both ends','2026-12-25_ASTRA_REVIEW_OF_V2.md':'Practice order+Same map','2026-12-24_TAKEOVER_AND_STEERING.md':'Practice order|Before the Ding','2026-12-20_X16_X17.md':'Different surfaces+Links on physics formulas','2026-12-20_I2_I3_extension.md':'Failures that complete each other+Several readings at once'}
hit=0
for f,w in W.items():
    t=open(m.ROOT+'/research/directives/'+f).read(); t=re.sub(r'<!--.*?-->','',t,flags=re.S); t='\n'.join(l for l in t.split('\n') if not l.startswith('# '))
    o=m.for_message(t); full=re.findall(r'^## (.+)$',o,re.M); point=[x[:-24] if x.endswith(': see research/CARDS.md') else '' for x in full]; got=[x for x in full if ': see' not in x]
    ok=all(p in got for p in w.split('+')) if '+' in w else any(p in got for p in w.split('|')); hit+=ok; print('yes' if ok else 'NO ',f[11:-3],'| wanted',w,'| in full',got,'| only named',[x for x in point if x])
print(hit,'of',len(W))
x=m.for_message('tldr eli5 what we ve been doing the past few days, also whats with F010, VC and HRLR'); print('HRLR words:','latent space but for topics' in x)
