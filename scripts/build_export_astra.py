"""Builds the self-contained ZIP for the outside reviewer Astra (owner's request of 25 December 2026). Stays on this machine: exports/ and ~/Downloads.  python3 scripts/build_export_astra.py
Built from a WHITELIST. Never in it: directives (private conversations), sealed material, LIVE2, trained networks, the downloaded data file, credentials. Home and temporary paths are replaced; every changed file is named in MANIFEST.txt."""
import os,re,sys,glob,shutil,hashlib,subprocess,datetime
NAME='AXIOM_FOR_ASTRA_2026-12-25_v4'; OUT='exports/'+NAME
one='''HANDOFF.md ROADMAP.md IDEAS-LEDGER.md HYPOTHESES.md AXIOM-FOUNDER-INTENT.md spannercg.json
research/preregistrations/PAIRS1.md research/reviews/REVIEW_PAIRS1.md research/assessments/2026-12-25_ASTRA_REVIEW_V2_ANSWER.md
research/assessments/hrlr/ASSESSMENT.md research/assessments/hrlr/LITERATURE.md research/assessments/hrlr/OWN_RECORD.md research/assessments/hrlr/MATERIAL.md
research/assessments/hrlr/SOURCES.md research/assessments/hrlr/sources/ABC.md research/assessments/hrlr/sources/DEF.md research/assessments/hrlr/sources/CHECK.md
research/assessments/2026-12-25_ASTRA_REVIEW_V3_ANSWER.md research/reviews/CHECK_ASTRA_25DEC_V3.md research/reviews/REVIEW_HRLR_TESTS_V3_LOGIC.md research/reviews/REVIEW_HRLR_TESTS_V3_SIZE.md research/reviews/REVIEW_HRLR_TESTS_V4.md
research/foundations/H1/ATTAINED_OPTIMUM.md research/reviews/REVIEW_ATTAINED_OPTIMUM.md
research/reviews/REVIEW_HRLR_CITATIONS.md research/reviews/REVIEW_VC_HRLR_TEXTS_AND_BLOCKS.md research/reviews/REVIEW_HRLR_TESTS.md
results/DING2/READING.md results/DING2/METHOD.md results/DING2/BLOCKS.md results/DING2/PICK.md results/DING2/ROUTE.md results/DING2/WAIT.md results/DING2/method1_read.txt results/DING2/block1_read.txt results/DING2/origin1_read.txt results/DING2/cross1_read.txt
results/STRAT/READING.md results/STRAT/STATE.md results/STRAT/run1_read.txt results/BORDERS/shape.txt
research/foundations/H3/CARRIED_OVER.md research/assessments/2026-12-23_WHEN_EXPERIENCE_CAN_PAY.md research/assessments/2026-12-24_DEPTH_QUESTIONS.md research/assessments/2026-12-24_STEERING_QUESTIONS.md research/assessments/2026-12-24_SMALLEST_SUFFICIENT_STRUCTURE.md
experiments/wipe_device.py experiments/wipe_flat.py experiments/laws_ways.py experiments/borders.py experiments/borders_exact.py experiments/stock_ode.py'''.split()
one.remove('spannercg.json')
pat='''research/preregistrations/{DEPTH1,METHOD1,BLOCK1,ORIGIN1,CROSS1,STRAT1,ROUTE1,ARRANGE1,WIPE1,WIPE2,FORMS1}.md
research/reviews/REVIEW_{DEPTH1,HIST,METHOD1,BLOCK1,PICK,WIPE,ORIGIN1,CROSS1,STRAT1,BORDERS_LAWS,ROUTE1,ARRANGE1,WIPE1,WIPE2,FORMS1,CARRIED_OVER,25DEC,SAME_MAP_STOCKS_LIFT}.md
research/reviews/CHECK_ASTRA_25DEC.md research/reviews/CHECK_ASTRA_25DEC_V2.md research/reviews/CHECK_PAIRS1_{PROGRAM,RULE}.md research/reviews/CHECK2_PAIRS1_{PROGRAM,RULE}.md research/reviews/CHECK3_PAIRS1.md research/assessments/2026-12-25_ASTRA_REVIEW_ANSWER.md research/external/astra_2026-12-25/* experiments/astra_25dec/*
research/prior_art/{DEPTH_AND_HISTORIES,JUMP_TIMING,LEARNED_SEARCH_STRATEGIES,WIPE_LIFT_ROUTE,LATENT_REASONING}.md
research/designs/{WIPE,BORDERS,FIND_ARRANGEMENT,PICK,CONSTRUCTING_KINDS,WIPE1,ROUTE,ARRANGE,FORMS,LIFT,SAME_MAP,STOCKS}.md
results/DING2/pick*.txt experiments/ding2/*.py experiments/ding2/*.sh experiments/ding2/ding.cpp experiments/strat/*.cpp experiments/strat/*.py experiments/strat/*.sh experiments/lift/* experiments/forms/* experiments/wipe1/*'''.split()
trees='''results/PAIRS1 results/PAIRS1_review results/HRLR_MATERIAL results/ASTRA_25DEC2 research/external/astra_2026-12-25_v2 research/external/astra_2026-12-25_v3 results/ATTAINED_OPTIMUM_review experiments/pairs
results/DING2/depth results/DING2/method1 results/DING2/method1_review results/DING2/joins results/DING2/block results/DING2/block1 results/DING2/block1_review results/DING2/carry results/DING2/pick_review results/DING2/origin1 results/DING2/hist
results/DING2/route1 results/DING2/route1_review results/DING2/route results/WIPE results/BORDERS results/ARRANGE results/ARRANGE_review results/LIFT results/STOCKS results/SAME_MAP_review results/ASTRA_25DEC results/ASTRA_25DEC_own results/FORMS results/WIPE1 results/STRAT/run1'''.split()
BAN=re.compile(r'SEAL|REVIEW_LOOP_DESIGN|LIVE2|directives|full_entries|\.pt$|\.pyc$|__pycache__|\.DS_Store|\.npz$|\.env|packages_on_this_mac|count_a/places\.py|code_table\.json|OEIS_LOOK|OEIS1|experiments/oeis')   # OEIS1 is held back: whoever judges the open cards must not know limits or partial counts
def brace(p):
    m=re.search(r'\{([^}]*)\}',p); return [p] if not m else [p[:m.start()]+x+p[m.end():] for x in m[1].split(',')]
F=set(one)
for p in pat:
    for q in brace(p): F|={f for f in glob.glob(q) if os.path.isfile(f)}
for t in trees:
    for d,_,fs in os.walk(t): F|={os.path.join(d,x) for x in fs}
F=sorted(f for f in F if not BAN.search(f) and os.path.getsize(f)<3_000_000); missing=[f for f in F if not os.path.exists(f)]; assert not missing,missing
if os.path.exists(OUT): shutil.rmtree(OUT)   # only ever this script's own folder
SUB=[(re.compile(r'/private/tmp/claude-\d+/s/\d+/scratchpad'),'<temporary folder>'),(re.compile(r'/private/tmp/claude-\d+\S*?/scratchpad'),'<temporary folder>'),(re.compile(r'/private/tmp/[\w.-]+'),'<temporary folder>'),(re.compile(r'/Users/overlord'),'~')]
changed=[]; copies=[]
def put(src,dst):
    os.makedirs(os.path.dirname(f'{OUT}/{dst}') or OUT,exist_ok=True)
    try: s=open(src,encoding='utf8').read()
    except UnicodeDecodeError: print('binary left out:',src); return
    t=s
    if src.endswith('hrlr/MATERIAL.md'): t=re.sub(r'(?s)## 7\. Ready models on this Mac.*?(?=## 8\.)','## 7. (left out here: which programs and models are installed on the owner\'s machine)\n\n',t)
    if src.endswith('hrlr/MATERIAL.md'): t,k=re.subn(r'SimFlow and the OpenFOAM folder hold no solver sources for other fields\. ','',t); assert k==1
    if src=='HANDOFF.md': t,k=re.subn(r'(?m)^\|\*\*OEIS1\*\*\|.*$','|**OEIS1**|paused, no verdict; rule, numbers and cards are held back here until the open cards are judged, so that the judging stays blind|the owner decides who judges them|',t); assert k==1
    for a,b in SUB: t=a.sub(b,t)
    if t!=s: changed.append(dst)
    open(f'{OUT}/{dst}','w',encoding='utf8').write(t); copies.append(dst)
for f in F: put(f,f)
put('research/exports/ASTRA_START_HERE.md','START_HERE.md')
bad=[]; dead={}
for p in copies:
    s=open(f'{OUT}/{p}',encoding='utf8').read()
    bad+=[(p,m[0]) for m in re.finditer(r'(?i)[\w.+-]+@(?!v\d)[\w-]+\.(?:com|org|net|dev|io|de|bg)\b|/Users/\w+|private/tmp|sk-[A-Za-z0-9]{12,}|ghp_\w{12,}|AKIA[0-9A-Z]{12,}|BEGIN [A-Z ]*PRIVATE KEY|(?i:password|api[_ -]?key)\s*[:=]',s)]
    if p.endswith('.md'):
        for l in re.findall(r'\]\(([^)#\s]+)',s):
            if not l.startswith('http') and not os.path.exists(os.path.normpath(os.path.join(OUT,os.path.dirname(p),l))): dead.setdefault(os.path.normpath(os.path.join(os.path.dirname(p),l)),set()).add(p)
leak=[(p,m[0]) for p in copies for m in re.finditer(r'6 of 38|38 drawn|first_half|planted (?:true|wrong|same|cards)|wrong sentence accepted|at least 240 \*after|cards_[12]\.txt',open(f'{OUT}/{p}',encoding='utf8').read())]; bad+=leak; print('OEIS numbers that would spoil the blind judging:',leak)
print('suspicious strings:',bad); print('dead links in START_HERE:',[k for k,v in dead.items() if 'START_HERE.md' in v])
head=subprocess.run(['git','rev-parse','HEAD'],capture_output=True,text=True).stdout.strip()
with open(f'{OUT}/NOT_INCLUDED.txt','w') as h: h.write('The documents are copies from the project, so some links lead to files that are not in this folder (private conversations, sealed test material and older lines are left out on purpose).\n\n'+'\n'.join(f'{k}   (linked from {", ".join(sorted(v))})' for k,v in sorted(dead.items()))+'\n')
with open(f'{OUT}/MANIFEST.txt','w') as h:
    h.write(f'Built {datetime.datetime.now():%Y-%m-%d %H:%M} from commit {head}\nLeft out: directives, sealed material, trained networks, the public data file full_entries.json (teorth/equational_theories, data/full_entries.json, SHA-256 e1d6129e25269715dcc2646dd51d31b35ce8931b225277c63bb26984666106af).\nIn the files marked * paths of this computer were replaced; everything else is an exact copy.\n\n')
    for p in sorted(copies): h.write(f'{hashlib.sha256(open(f"{OUT}/{p}","rb").read()).hexdigest()}  {"*" if p in changed else " "} {p}\n')
z=shutil.make_archive(OUT,'zip','exports',NAME); d=os.path.expanduser('~/Downloads/'+NAME+'.zip'); shutil.copy2(z,d); print(d,os.path.getsize(d)//1024,'KB,',len(copies)+2,'files,',len(changed),'with replaced paths,',len(dead),'links to files not included')
if bad: sys.exit('STOP: look at the suspicious strings')
