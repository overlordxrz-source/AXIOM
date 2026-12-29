"""Exact rational terminal vectors in, jump matrix and resistor certificate out.
Labels 0..n-1. Keys (a,b), a<b, values h with a fixed at 1 and b at 0.
The corruption budget applies only to panels with the proved distance guarantee.
"""
from itertools import combinations
import sympy as sp

def _fit(n, rows):
    p=sp.zeros(n)
    for i in range(n):
        js=[j for j in range(n) if j!=i]
        interior=[h for e,h in rows if i not in e]
        equations=[[1]*n]+[[h[j] for j in js]+[h[i]] for h in interior]
        matrix,pivots=sp.Matrix(equations).rref()
        if n-1 in pivots:
            return None
        if len(pivots)!=n-1:
            raise ValueError('insufficient independent equations')
        for k,j in enumerate(js):
            p[i,j]=matrix[k,-1]
            if p[i,j]<0:
                return None
    if len(p.strongly_connected_components())!=1:
        return None
    return p

def _certificate(p):
    # Recover unique normalized stationary weights and compare directed fluxes.
    w=(p.T-sp.eye(p.rows)).nullspace()[0]
    w=w/sum(w)
    flux=sp.diag(*w)*p
    for i,j in combinations(range(p.rows),2):
        if flux[i,j]!=flux[j,i]:
            return {'mismatch':(i,j,flux[i,j],flux[j,i])}
    return {'conductances':flux}

def recover(n, answers, t=0):
    """Requires a fixed panel of distance >= 2t+1 and <=t wrong rational vectors."""
    if n<3 or not 0<=t<len(answers):
        raise ValueError('invalid dimensions or error budget')
    rows=[]
    for (a,b),values in answers.items():
        h=tuple(values)
        if not (0<=a<b<n and len(h)==n and all(isinstance(v,(int,sp.Rational)) for v in h)):
            raise ValueError('expected labelled pairs and exact rational vectors')
        rows.append(((a,b),h))
    if t:
        import networkx as nx
        panel=nx.Graph()
        panel.add_nodes_from(range(n))
        panel.add_edges_from(answers)
        for i in range(n):
            residual=panel.copy()
            residual.remove_node(i)
            if nx.edge_connectivity(residual)<2*t+1:
                raise ValueError('panel lacks the required error distance')
    for skipped in combinations(answers,t):
        kept=[(e,h) for e,h in rows if e not in skipped]
        if any(h[a]!=1 or h[b]!=0 or any(x<0 or x>1 for x in h) for (a,b),h in kept):
            continue
        p=_fit(n,kept)
        if p is None:
            continue
        bad=[]
        for e,h in rows:
            v=sp.Matrix(h)
            if h[e[0]]!=1 or h[e[1]]!=0 or any(x!=0 for i,x in enumerate(p*v-v) if i not in e):
                bad.append(e)
        return {'jump':p,'wrong_pairs':bad,**_certificate(p)}
    raise ValueError('inconsistent answers')
