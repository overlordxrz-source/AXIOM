"""Reviewer: are strings put in quotation marks as the owner's really in the owner's text? Mechanical check. usage: python3 -B quotes.py"""
import re
R='/Users/overlord/Projects/AXIOM/'
D=R+'research/directives/'
norm=lambda s:re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"').replace('\\*','*').replace('**','')).strip().lower()
r=open(D+'2026-12-25_VC_AND_HRLR_RESTATED.md').read()
b=r.split('<pasted_content id="1244">')          # 1 = Astra, 2 = owner, 3 = Astra
own=norm(b[2].split('</pasted_content')[0]); astra=norm(b[1].split('</pasted_content')[0]+' '+b[3].split('</pasted_content')[0])
other=norm(open(D+'2026-12-25_WHAT_HRLR_IS.md').read().split('verbatim:**')[1]); early=norm(open(D+'2026-12-14_to_18_OWNER_MESSAGES.md').read()); brief=norm(open(D+'2026-12-14_FOUNDING_BRIEF.md').read())
Q=[('HYPOTHESES H1','VC is the idea that any problem or question you might have in the universe has an optimal N number, the most optimal and efficient ways to find an answer. Any problem, any question.'),
('HYPOTHESES H1','the other things like HRLR, FO 10 is just different manifestations or representations of it in different systems'),
('HYPOTHESES H1','one or more optimal trajectories'),('HYPOTHESES H1','governing optimal transformations'),
('HYPOTHESES H3','hrlr is like a latent space but for topics'),('HYPOTHESES H3','it connects topics so data and structure'),
('HYPOTHESES H3','a higher dimensional latent space where like you connect different topics. You have access to all topics and you have all the details and how they function between each other. So you see the best relation and the best way to solve or come to an answer to a problem.'),
('IDEAS-LEDGER VC','is kind of what HRLR is trying to do but for LLMs or for just anything'),('IDEAS-LEDGER VC','a very rough estimate and not really what I mean'),
('ASSESSMENT head ("Asked by the owner")','a relational latent space connecting structurally related concepts across genuinely different domains, including comparisons against ordinary learned representations'),
('ASSESSMENT s6 ("founding demand")','even if the explicit correspondence between those domains was never taught'),
('ASSESSMENT s11','Preserve the field as a benchmark for structural reuse'),('ASSESSMENT s11','cross-domain relational architecture remains largely untested'),
('ROADMAP l.8: half (2)','share structure'),('control, must be nowhere','the best way is the shortest way')]
for w,q in Q:
    n=norm(q); print('%-42s %-8s%-8s%-8s%-8s%-8s| %s'%(w,*[t if n in x else '-' for t,x in(('OWNER25',own),('0710',other),('EARLY',early),('BRIEF',brief),('ASTRA25',astra))],q[:70]))
print('words in the owner\'s block of 12:43:',{w:len(re.findall(w,own)) for w in('structur','shar','domain','field','invariant','decid','relation','connect','represent')})
