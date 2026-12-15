"""D005. Translate a query into a DAG using table-local identities."""
from .rewrite7 import PAIRS, TERMS, cache_all, mine, parse, probes


def rules(table, arm):
    base = tuple(table[p] for p in PAIRS)
    vectors = [base]
    if arm == 'B':
        return {}, 0, vectors
    if arm == 'H':
        plans, reads = probes(table)
    elif arm == 'M':
        plans, reads, _ = mine(table)
    elif arm == 'C':
        cache, reads = cache_all(table)
        plans = {}
        for t in TERMS:
            v = tuple(cache[t][p] for p in PAIRS)
            for i in range(2):
                if all(v[j] == p[i] for j, p in enumerate(PAIRS)):
                    plans[t] = i
                    break
            else:
                if v not in vectors:
                    vectors.append(v)
                plans[t] = (vectors.index(v), 0, 1)
        return plans, reads, vectors
    else:
        raise ValueError(arm)
    return {t: u if isinstance(u, int) else (0, *u)
            for t, u in plans.items() if t != u}, reads, vectors


def optimize(tree, plans):
    attempts = 0

    def visit(node):
        nonlocal attempts
        if isinstance(node, int):
            return node
        a, b = map(visit, node)
        while plans:
            for side, child in enumerate((a, b)):
                if isinstance(child, int) or child[0] != 0:
                    continue
                attempts += 1
                atoms = (a, *child[1:]) if side else (*child[1:], b)
                labels = tuple(dict.fromkeys(atoms))
                if len(labels) > 2:
                    continue
                x, y, z = map(labels.index, atoms)
                key = (x, (y, z)) if side else ((x, y), z)
                if key not in plans:
                    continue
                if len(labels) == 1:  # dummy second argument to a unary cached function
                    labels = labels * 2
                rhs = plans[key]
                if isinstance(rhs, int):
                    return labels[rhs]
                op, i, j = rhs
                a, b = labels[i], labels[j]
                if op:
                    return op, a, b
                break
            else:
                break
        return 0, a, b
    root = visit(tree)
    return root, attempts


def compile_tree(blind, tree, arm):
    plans, reads, vectors = rules(parse(blind), arm)
    root, attempts = optimize(tree, plans)
    seen, code, tables = {}, [], []

    def emit(node):
        if isinstance(node, int):
            return node
        if node not in seen:
            op, a, b = node
            i, j = emit(a), emit(b)
            v = vectors[op]
            if v not in tables:
                tables.append(v)
            seen[node] = 12 + len(code)
            code.append((tables.index(v), i, j))
        return seen[node]
    output = emit(root)
    return (code, tables, output), reads, attempts


def execute(program, assignments):
    code, tables, output = program
    results = []
    for inputs in assignments:
        values = list(inputs)
        for op, a, b in code:
            values.append(tables[op][7*values[a]+values[b]])
        results.append(values[output])
    return results
