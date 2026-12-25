"""Read-only. Parses installed packages as text (ast), never imports them.
Table: every documented function of a field package -> the general method routines it calls directly.
Rules fixed in MATERIAL.md section 1. Output: code_table.json, code_table.txt"""
import ast, os, re, sys, json, collections
HERE=os.path.dirname(os.path.abspath(__file__))
loc={k:v[1] for k,v in json.load(open(os.environ['PLACES'])).items()}   # written by places.py, kept outside the repository
FIELD={'Bio':'biology','rdkit':'chemistry','propka':'chemistry','pdb2pqr':'chemistry','meeko':'chemistry','astropy':'astronomy','brian2':'neuroscience','neo':'neuroscience',
 'desc':'plasma','simsopt':'plasma','librosa':'sound','pyloudnorm':'sound','skimage':'images','statsmodels':'economics','sklearn':'learning','networkx':'networks','mujoco':'mechanics',
 'scipy.signal':'signals','scipy.stats':'probability','sympy.physics':'physics','sympy.ntheory':'number theory'}
SKIP=re.compile(r'(^|\.)(tsa|tests?|testing|conftest|benchmarks|examples|sandbox|externals|_externals|extern|vendored|wcs|coordinates|time|timeseries|geometry|geo|text|_hash|symmetry|spatial|linalg|_linalg|transform|games|chess|Geometry|Lattices|lattice|isomorphism)(\.|$)|(^|\.)test_|_test$')
NOTLINK=re.compile(r'(^|\.)(linalg|_linalg|spatial|sparse\.linalg)(\.|$)')
NP={'convolve','correlate','interp','trapz','trapezoid','polyfit','roots','gradient'}
HELP=re.compile(r'^(sklearn\.(utils|base|_config|exceptions|_loss|datasets|metrics\.(check_scoring|_base))|networkx\.(utils|classes|convert|drawing|readwrite|exception|generators|relabel)|scipy\.optimize\.(OptimizeResult|Bounds|show_options|OptimizeWarning)|scipy\.fft\.(next_fast_len|fftshift|ifftshift|fftfreq|rfftfreq|get_workers|set_workers)|numpy\.fft\.(fftshift|ifftshift|fftfreq|rfftfreq)|scipy\.stats\.(_|rv_continuous|rv_discrete)|networkx\.(Graph|DiGraph|MultiGraph|MultiDiGraph|NetworkX\w*|all_neighbors|neighbors|nodes|edges|is_directed|is_weighted|is_negatively_weighted|number_of_\w+|degree|density|freeze|get_\w+|set_\w+|create_empty_copy|subgraph|induced_subgraph|to_\w+|from_\w+|path_graph|complete_graph|empty_graph|cycle_graph|star_graph|non_neighbors|non_edges|add_\w+|is_path|path_weight|NodeNotFound|_dispatchable|draw\w*|selfloop_edges|nodes_with_selfloops|config|is_empty|info|adjacency_\w+|write_\w+|read_\w+))')
def method(n):
    """full dotted name -> (kind, routine) or None"""
    n=re.sub(r'^jax\.numpy','numpy',n); n=re.sub(r'^jax\.scipy','scipy',n); n=re.sub(r'^scipy\.fftpack','scipy.fft',n); n=re.sub(r'^numpy\.fft','scipy.fft',n)
    if NOTLINK.search(n) or HELP.match(n): return None
    p=n.split('.')
    if n.startswith('numpy.'): return ('method','numpy.'+p[-1]) if len(p)==2 and p[1] in NP else None
    if p[0]=='scipy' and len(p)>=3:
        if p[1]=='special': return ('special','scipy.special.'+p[2])
        if p[1] in ('optimize','integrate','interpolate','signal','fft','ndimage','stats','cluster'):
            r=p[2] if p[1]!='cluster' or len(p)<4 else p[3]
            if p[1]=='stats' and len(p)>=4 and p[3][:1].islower() and p[2] not in('mstats','distributions','qmc'): r=p[2]
            if p[2] in('distributions','mstats','windows','qmc') and len(p)>=4: r=p[3]
            return ('method','scipy.%s.%s'%(p[1],r)) if HELP.match('scipy.%s.%s'%(p[1],r)) is None else None
        if p[1]=='sparse' and p[2]=='csgraph' and len(p)>=4: return ('method','scipy.csgraph.'+p[3])
        return None
    if p[0]=='networkx' and len(p)>=2: return ('method','networkx.'+p[-1])
    if p[0]=='sklearn' and len(p)>=3 and p[1] not in('utils',): return ('method','sklearn.'+p[-1]) if p[-1][:1].isalpha() else None
    if p[0] in('heapq','bisect') and len(p)==2: return ('method',p[0])
    return None
def owner(r): return {'networkx':'networkx','sklearn':'sklearn'}.get(r.split('.')[0]) or ('scipy.'+r.split('.')[1] if r.startswith('scipy.') else None)
def run(pkgs=None):
    rows=[]; stat=collections.Counter(); bad=0
    for pk,field in FIELD.items():
        if pkgs and pk not in pkgs: continue
        top=pk.split('.')[0]
        root=loc.get(top)
        if not root: print('absent',pk); continue
        base=os.path.dirname(root); start=os.path.join(base,*pk.split('.'))
        for d,ds,fs in os.walk(start):
            ds[:]=[x for x in sorted(ds) if x!='__pycache__']
            for f in sorted(fs):
                if not f.endswith('.py'): continue
                path=os.path.join(d,f); mod=os.path.relpath(path,base)[:-3].replace(os.sep,'.')
                pkgmod=mod[:-9] if mod.endswith('.__init__') else mod
                if SKIP.search(pkgmod[len(pk):]): stat['skipped files']+=1; continue
                try: tree=ast.parse(open(path,encoding='utf8',errors='replace').read())
                except (SyntaxError,ValueError): bad+=1; continue
                stat['files']+=1
                names={}
                parts=mod.split('.')
                for n in ast.walk(tree):
                    if isinstance(n,ast.Import):
                        for a in n.names:
                            if a.asname: names[a.asname]=a.name
                            else: names[a.name.split('.')[0]]=a.name.split('.')[0]
                    elif isinstance(n,ast.ImportFrom):
                        m=n.module or ''
                        if n.level:
                            b=parts[:-n.level]; m='.'.join(b+([m] if m else []))
                        for a in n.names: names[a.asname or a.name]=m+'.'+a.name
                for k,v in list(names.items()):
                    if v.endswith('desc.backend.jnp') : names[k]='jax.numpy'
                    if v.endswith('desc.backend.np') : names[k]='numpy'
                def dotted(e):
                    s=[]
                    while isinstance(e,ast.Attribute): s.append(e.attr); e=e.value
                    if isinstance(e,ast.Name) and e.id in names: return '.'.join([names[e.id]]+s[::-1])
                def visit(node,pre):
                    for c in ast.iter_child_nodes(node):
                        if isinstance(c,ast.ClassDef): visit(c,pre+[c.name]); clsdoc[tuple(pre+[c.name])]=ast.get_docstring(c) or ''
                        elif isinstance(c,(ast.FunctionDef,ast.AsyncFunctionDef)):
                            doc=ast.get_docstring(c) or ''
                            if len(doc.split())<8 and pre: doc=(doc+' '+(ast.get_docstring(node) or '') if isinstance(node,ast.ClassDef) else doc).strip()
                            stat['functions']+=1
                            if len(re.findall(r'[A-Za-z]{2,}',doc))<8: stat['too short a description']+=1; continue
                            stat['documented']+=1
                            calls=collections.Counter()
                            for x in ast.walk(c):
                                tgt=[]
                                if isinstance(x,ast.Call): tgt=[x.func]+list(x.args)+[k.value for k in x.keywords]
                                for t in tgt:
                                    dn=dotted(t) if isinstance(t,(ast.Attribute,ast.Name)) else None
                                    r=method(dn) if dn else None
                                    if r and owner(r[1]) not in (pk,top): calls[r]+=1
                            rows.append(dict(field=field,pkg=pk,name='.'.join([pkgmod]+pre+[c.name]),file=os.path.relpath(path,base),line=c.lineno,doc=doc,calls=[list(k) for k in calls]))
                        elif isinstance(c,(ast.If,ast.Try,ast.With)): visit(c,pre)
                clsdoc={}; visit(tree,[])
    return rows,stat,bad
if __name__=='__main__':
    rows,stat,bad=run(sys.argv[1:])   # arguments: only these packages
    json.dump(rows,open(os.environ['TABLE'],'w'))   # 34 MB, kept outside the repository
    print('files that could not be parsed:',bad); print(dict(stat))
    by=collections.defaultdict(lambda:[0,0])
    for r in rows: by[r['field']][0]+=1; by[r['field']][1]+=any(k=='method' for k,_ in r['calls'])
    print('field: documented functions, of these with a call to a general method routine')
    for f,(a,b) in sorted(by.items()): print(f'{f:14} {a:6} {b:6}')
    use=collections.defaultdict(lambda:collections.defaultdict(set))
    for r in rows:
        for k,m in r['calls']: use[(k,m)][r['field']].add(r['name'])
    for kind in('method','special'):
        s=[(m,v) for (k,m),v in use.items() if k==kind]
        two=[(m,v) for m,v in s if len(v)>=2]
        print(f'\n{kind}: routines called at all {len(s)}, called from at least 2 fields {len(two)}, at least 3 fields {sum(len(v)>2 for _,v in two)}')
        for m,v in sorted(two,key=lambda x:(-len(x[1]),x[0])): print(f'  {m:45} {len(v)} fields', ' '.join(f'{f}:{len(n)}' for f,n in sorted(v.items())))
